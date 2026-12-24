"""Contract test between ES and the REAL pyzm library.

Every other hook unit test runs against the fake ``pyzm`` stub that
``tests/conftest.py`` injects into ``sys.modules``. That stub is whatever we
hand-typed -- nothing ties it to the real pyzm at ~/fiddle/pyzmNg. So a real
pyzm change (a renamed ``DetectionResult`` key, a changed ``detect_event``
signature) is invisible to the unit suite and blows up only in production.

This test strips the stub, imports the REAL pyzm, and asserts the exact shape
ES consumes. It runs whenever real pyzm is importable (the gate sets
``PYTHONPATH`` to the pyzm checkout). When pyzm cannot be imported it skips by
default and FAILS under ``ZM_E2E_REQUIRE=1`` (the release gate), so drift can
never merge silently.

Keys/signatures asserted here are derived from the real ES call sites:
  - hook/zmes_hook_helpers/utils.py + hook/zm_detect.py read these dict keys.
  - hook/zm_detect.py calls detect_event(zm, id, zones=, stream_config=) and
    detect(input, zones=).
"""

from __future__ import annotations

import inspect
import os
import sys

import pytest

# Keys ES reads by name from DetectionResult.to_dict() / matched_data.
# A missing key here is a production KeyError in format_detection_output.
ES_CONSUMED_KEYS = {
    "boxes",
    "confidences",
    "labels",
    "model_names",
    "frame_id",
    "image",
    "image_dimensions",
    "polygons",
}


def _import_real_pyzm():
    """Import real pyzm with the unit-test stub stripped. Returns the module
    or None if the genuine package is not importable."""
    import importlib

    saved = {k: v for k, v in list(sys.modules.items())
             if k == "pyzm" or k.startswith("pyzm.")}
    for k in saved:
        del sys.modules[k]
    try:
        return importlib.import_module("pyzm")
    except Exception:
        return None
    finally:
        for k in [k for k in sys.modules if k == "pyzm" or k.startswith("pyzm.")]:
            del sys.modules[k]
        sys.modules.update(saved)


def _real_pyzm_or_skip():
    mod = _import_real_pyzm()
    if mod is not None:
        return
    msg = ("real pyzm not importable (set PYTHONPATH to the pyzm checkout, "
           "e.g. make gate)")
    if os.environ.get("ZM_E2E_REQUIRE") == "1":
        pytest.fail(msg, pytrace=False)
    pytest.skip(msg)


def test_detectionresult_to_dict_has_keys_es_consumes():
    """Real DetectionResult.to_dict() must contain every key ES reads."""
    _real_pyzm_or_skip()
    import importlib

    saved = {k: v for k, v in list(sys.modules.items())
             if k == "pyzm" or k.startswith("pyzm.")}
    for k in saved:
        del sys.modules[k]
    try:
        det_mod = importlib.import_module("pyzm.models.detection")
        BBox, Detection, DetectionResult = det_mod.BBox, det_mod.Detection, det_mod.DetectionResult
        result = DetectionResult(
            detections=[Detection("person", 0.9, BBox(0, 0, 10, 10), model_name="yolov4")],
            frame_id="snapshot",
        )
        keys = set(result.to_dict().keys())
    finally:
        for k in [k for k in sys.modules if k == "pyzm" or k.startswith("pyzm.")]:
            del sys.modules[k]
        sys.modules.update(saved)

    missing = ES_CONSUMED_KEYS - keys
    assert not missing, (
        f"pyzm DetectionResult.to_dict() no longer emits keys ES consumes: "
        f"{missing}. ES format_detection_output would KeyError in production."
    )


def test_detect_event_signature_matches_es_call():
    """Real Detector.detect_event must accept the args zm_detect.py passes:
    detect_event(zm, event_id, zones=..., stream_config=...)."""
    _real_pyzm_or_skip()
    import importlib

    saved = {k: v for k, v in list(sys.modules.items())
             if k == "pyzm" or k.startswith("pyzm.")}
    for k in saved:
        del sys.modules[k]
    try:
        detector_mod = importlib.import_module("pyzm.ml.detector")
        params = inspect.signature(detector_mod.Detector.detect_event).parameters
    finally:
        for k in [k for k in sys.modules if k == "pyzm" or k.startswith("pyzm.")]:
            del sys.modules[k]
        sys.modules.update(saved)

    for needed in ("zones", "stream_config"):
        assert needed in params, (
            f"pyzm Detector.detect_event lost the '{needed}' parameter that "
            f"zm_detect.py passes by keyword."
        )


def test_zone_match_strategy_reaches_pyzm_from_ml_sequence():
    """ES documents ml_sequence.general.zone_match_strategy (see hooks.rst) but
    never reads it -- the key rides through untouched and only pyzm gives it
    meaning. If pyzm renames or drops it, the docs and objectconfig example
    become a silent no-op: the key is simply ignored and the default stands."""
    _real_pyzm_or_skip()
    import importlib

    saved = {k: v for k, v in list(sys.modules.items())
             if k == "pyzm" or k.startswith("pyzm.")}
    for k in saved:
        del sys.modules[k]
    try:
        config_mod = importlib.import_module("pyzm.models.config")
        cfg = config_mod.DetectorConfig.from_dict({
            "general": {
                "model_sequence": "object",
                "zone_match_strategy": "largest_overlap",
            },
            "object": {
                "general": {},
                "sequence": [{"name": "test_model", "object_weights": "/tmp/w.weights"}],
            },
        })
        strategy = cfg.zone_match_strategy
    finally:
        for k in [k for k in sys.modules if k == "pyzm" or k.startswith("pyzm.")]:
            del sys.modules[k]
        sys.modules.update(saved)

    assert getattr(strategy, "value", strategy) == "largest_overlap", (
        "pyzm no longer honours ml_sequence.general.zone_match_strategy; the "
        "value ES documents is being ignored."
    )


def test_zone_carries_zm_type_into_the_filter_dict():
    """zm_detect.py builds Zone(..., type=) from the ZM zone type so pyzm can
    cut Inactive and Privacy zones out of the others. If pyzm drops the field
    or stops passing it on, those zones silently go back to keeping detections."""
    _real_pyzm_or_skip()
    import importlib

    saved = {k: v for k, v in list(sys.modules.items())
             if k == "pyzm" or k.startswith("pyzm.")}
    for k in saved:
        del sys.modules[k]
    try:
        zm_mod = importlib.import_module("pyzm.models.zm")
        zone = zm_mod.Zone(name="tree", points=[(0, 0), (1, 0), (1, 1)], type="Inactive")
        as_dict = zone.as_dict()
        hole_types = zm_mod.HOLE_ZONE_TYPES
        real_params = set(inspect.signature(zm_mod.Zone).parameters)
    finally:
        for k in [k for k in sys.modules if k == "pyzm" or k.startswith("pyzm.")]:
            del sys.modules[k]
        sys.modules.update(saved)

    assert as_dict["type"] == "Inactive"
    assert {"Inactive", "Privacy"} <= set(hole_types)

    # The conftest stub stands in for Zone in every other hook test; it must
    # take the same arguments and know the same hole types as the real one.
    stub = saved["pyzm.models.zm"]
    assert set(inspect.signature(stub.Zone).parameters) == real_params
    assert set(stub.HOLE_ZONE_TYPES) == set(hole_types)


def test_zmclientconfig_derives_portal_only_from_none():
    """zm_detect.py passes portal_url=None when ``portal`` is empty so pyzm
    derives it from api_url. pyzm only derives when portal_url is None."""
    _real_pyzm_or_skip()
    import importlib

    saved = {k: v for k, v in list(sys.modules.items())
             if k == "pyzm" or k.startswith("pyzm.")}
    for k in saved:
        del sys.modules[k]
    try:
        config_mod = importlib.import_module("pyzm.models.config")
        derived = config_mod.ZMClientConfig(
            api_url="https://zm.example/zm/api", portal_url=None).portal_url
    finally:
        for k in [k for k in sys.modules if k == "pyzm" or k.startswith("pyzm.")]:
            del sys.modules[k]
        sys.modules.update(saved)

    assert derived == "https://zm.example/zm"


def test_shipped_object_defaults_know_the_onnx_label_names():
    """The ONNX models name classes the Ultralytics way ('motorcycle', 'potted
    plant'); the YOLOv4 coco.names says 'motorbike' and 'pottedplant'. The
    shipped defaults must work with both, and pyzm matches the pattern with
    re.match, so without a '$' 'car' also accepts 'carrot'."""
    _real_pyzm_or_skip()
    import importlib

    import yaml

    example = os.path.join(os.path.dirname(__file__), "..", "objectconfig.example.yml")
    with open(example) as f:
        ml_sequence = yaml.safe_load(f)["ml"]["ml_sequence"]
    labels = ["car", "motorcycle", "motorbike", "carrot"]

    saved = {k: v for k, v in list(sys.modules.items())
             if k == "pyzm" or k.startswith("pyzm.")}
    for k in saved:
        del sys.modules[k]
    try:
        cfg = importlib.import_module("pyzm.models.config").DetectorConfig.from_dict(ml_sequence)
        det_mod = importlib.import_module("pyzm.models.detection")
        filters = importlib.import_module("pyzm.ml.filters")
        box = det_mod.BBox(0, 0, 10, 10)
        alpr = [m for m in cfg.models if m.type.value == "alpr"]
        kept = {m.name: [d.label for d in filters.filter_by_pattern(
                    [det_mod.Detection(name, 0.9, box) for name in labels], m.pattern)]
                for m in cfg.models if m.type.value == "object"}
    finally:
        for k in [k for k in sys.modules if k == "pyzm" or k.startswith("pyzm.")]:
            del sys.modules[k]
        sys.modules.update(saved)

    assert kept
    for name, kept_labels in kept.items():
        assert kept_labels == ["car", "motorcycle", "motorbike"], name
    assert alpr
    for model in alpr:
        assert {"motorcycle", "motorbike"} <= set(model.pre_existing_labels), model.name
    assert any({"pottedplant", "potted plant"} <= set(group) for group in cfg.aliases)
