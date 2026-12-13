# utility functions that are not generic to a specific model


from __future__ import division
import sys
import ssl
import json
import re
import ast
import os
import traceback

import yaml
import zmes_hook_helpers.common_params as g


def _deep_merge(base, override):
    """Recursively merge *override* into *base* (both dicts).

    - Dict values are merged recursively.
    - All other types in *override* replace the corresponding key in *base*.
    Returns a new dict; neither input is mutated.
    """
    merged = dict(base)
    for k, v in override.items():
        if k in merged and isinstance(merged[k], dict) and isinstance(v, dict):
            merged[k] = _deep_merge(merged[k], v)
        else:
            merged[k] = v
    return merged


def format_detection_output(matched_data, config=None):
    """Format detection results into PREFIX detected:labels--SPLIT--JSON.

    Returns: formatted string, or "" if no detections.
    """
    if config is None:
        config = getattr(g, 'config', {})

    obj_json = {
        'labels': matched_data['labels'],
        'boxes': matched_data['boxes'],
        'frame_id': matched_data['frame_id'],
        'confidences': matched_data['confidences'],
        'image_dimensions': matched_data['image_dimensions']
    }

    detections = []
    seen = {}
    pred = ''
    prefix = ''
    show_prefix = config.get('show_frame_match_type', 'yes')

    if show_prefix != 'no':
        if matched_data['frame_id'] == 'snapshot':
            prefix = '[s] '
        elif matched_data['frame_id'] == 'alarm':
            prefix = '[a] '
        else:
            prefix = '[x] '

    for idx, l in enumerate(matched_data['labels']):
        if l not in seen:
            label_txt = ''
            if config.get('show_percent') == 'no':
                label_txt = l + ','
            else:
                label_txt = l + ':{:.0%}'.format(matched_data['confidences'][idx]) + ' '
            if config.get('show_models') == 'yes':
                model_txt = '({}) '.format(matched_data['model_names'][idx])
            else:
                model_txt = ''
            pred = pred + model_txt + label_txt
            seen[l] = 1

    if pred != '':
        pred = pred.rstrip(',')
        pred = prefix + 'detected:' + pred
        jos = json.dumps(obj_json)
        return pred + '--SPLIT--' + jos

    return ''


# converts a string of coordinates 'x1,y1 x2,y2 ...' to a tuple set. We use this
# to parse the polygon parameters in the config file


def str2tuple(str):
    m = [tuple(map(float, x.strip().split(','))) for x in str.split(' ')]
    if len(m) < 3:
        raise ValueError ('{} formed an invalid polygon. Needs to have at least 3 points'.format(m))
    else:
        return m


def str_split(my_str):
    return [x.strip() for x in my_str.split(',')]



# credit: https://stackoverflow.com/a/5320179
# w is literal text (a ZM zone name). (?<!\w)/(?!\w) equal \b next to a word
# character, and still match when the name starts or ends with punctuation.
def findWholeWord(w):
    return re.compile(r'(?<!\w)({0})(?!\w)'.format(re.escape(w)), flags=re.IGNORECASE).search


def normalize_zone_name(name):
    """Normalize a zone name so config zones and ZM zones join on it.

    ZoneMinder allows spaces and mixed case in zone names; config keys are
    written by hand. Both sides go through here before being compared.
    """
    return str(name).strip().replace(' ', '_').lower()


# Imports zone definitions from ZM via pyzm client, joining any patterns the
# config declared for a zone of the same name onto ZM's geometry.
def import_zm_zones(mid, reason, zm_client):
    from pyzm.models.zm import HOLE_ZONE_TYPES

    match_reason = False
    if reason:
        match_reason = True if g.config['only_triggered_zm_zones']=='yes' else False
    g.logger.Debug(2,'import_zm_zones: match_reason={} and reason={}'.format(match_reason, reason))

    monitor = zm_client.monitor(int(mid))
    zones = monitor.get_zones()

    # zones the config already pinned geometry for -- those win over ZM's
    config_coords = set(p['name'] for p in g.polygons)
    joined = set()

    for z in zones:
        raw = z.raw().get('Zone', {})
        zone_type = raw.get('Type', '')

        # Inactive and Privacy zones never appear in the alarm cause, but pyzm
        # still needs them to cut their area out of the other zones.
        if match_reason and zone_type not in HOLE_ZONE_TYPES:
            if not findWholeWord(z.name)(reason):
                g.logger.Debug(1,'dropping {} as zones in alarm cause is {}'.format(z.name, reason))
                continue

        name = normalize_zone_name(z.name)
        zone_cfg = g.zone_patterns.get(name)
        if zone_cfg is not None:
            joined.add(name)

        if name in config_coords:
            g.logger.Debug(1, 'not importing zoneminder zone {} as the config pins its coords'.format(name))
            continue

        zone_cfg = zone_cfg or {}
        pattern = zone_cfg.get('pattern') or z.pattern
        ignore_pattern = zone_cfg.get('ignore_pattern') or z.ignore_pattern
        g.logger.Debug(2,'importing zoneminder polygon: {} [{}] type={} pattern={} ignore_pattern={}'.format(
            name, z.points, zone_type, pattern, ignore_pattern))
        g.polygons.append({
            'name': name,
            'value': z.points,
            'pattern': pattern,
            'ignore_pattern': ignore_pattern,
            'type': zone_type,
        })

    # A pattern-only zone that matched nothing silently does nothing. Say so.
    # Under only_triggered_zm_zones a non-triggered zone is legitimately absent.
    if g.config['only_triggered_zm_zones'] != 'yes':
        for name, zone_cfg in g.zone_patterns.items():
            if name in joined or name in config_coords:
                continue
            if zone_cfg.get('pattern') or zone_cfg.get('ignore_pattern'):
                g.logger.Error(
                    'zone "{}" declares a pattern but has no coords and no active ZoneMinder '
                    'zone of that name was imported, so it has no effect'.format(name))


def get_pyzm_config(args):
    g.config['pyzm_overrides'] = {}
    with open(args.get('config')) as f:
        yml = yaml.safe_load(f)
    if yml and 'general' in yml:
        pyzm_overrides = yml['general'].get('pyzm_overrides')
        if pyzm_overrides and isinstance(pyzm_overrides, dict):
            g.config['pyzm_overrides'] = pyzm_overrides
        elif pyzm_overrides and isinstance(pyzm_overrides, str):
            g.config['pyzm_overrides'] = ast.literal_eval(pyzm_overrides) if pyzm_overrides else {}


def _coerce_value(val):
    """Coerce a CLI override string to the appropriate Python type."""
    if val.lower() in ('yes', 'no'):
        return val
    try:
        return int(val)
    except ValueError:
        pass
    try:
        return float(val)
    except ValueError:
        pass
    return val


def _parse_path_segments(path):
    """Parse a dot-notation path with bracket indexing into segments.

    'ml_sequence.object.sequence[0].object_min_confidence'
    -> ['ml_sequence', 'object', 'sequence', 0, 'object_min_confidence']

    'ml_sequence.object.sequence[YOLOv11 ONNX].enabled'
    -> ['ml_sequence', 'object', 'sequence', 'YOLOv11 ONNX', 'enabled']

    Non-numeric bracket content is kept as a string for name-based lookup.
    """
    segments = []
    for part in path.split('.'):
        # handle bracket indexing like sequence[0] or sequence[Name]
        bracket_pos = part.find('[')
        if bracket_pos != -1:
            segments.append(part[:bracket_pos])
            rest = part[bracket_pos:]
            while rest:
                if rest.startswith('['):
                    end = rest.index(']')
                    token = rest[1:end]
                    try:
                        segments.append(int(token))
                    except ValueError:
                        segments.append(token)  # name-based lookup
                    rest = rest[end + 1:]
                else:
                    break
        else:
            segments.append(part)
    return segments


def _find_by_name(lst, name):
    """Find a dict in *lst* whose 'name' value matches *name* (case-insensitive)."""
    for item in lst:
        if isinstance(item, dict) and item.get('name', '').lower() == name.lower():
            return item
    return None


def _resolve_segment(obj, seg, path_str):
    """Resolve a single path segment against a dict or list."""
    if isinstance(seg, int):
        return obj[seg]
    if isinstance(obj, list):
        # name-based lookup on a list of dicts
        target = _find_by_name(obj, seg)
        if target is None:
            raise KeyError('no entry with name "{}"'.format(seg))
        return target
    return obj[seg]


def apply_cli_overrides(overrides):
    """Apply --override/-O CLI values to g.config.

    Each override is a string like 'dotted.path[0].key=value'.
    """
    for item in overrides:
        eq_pos = item.find('=')
        if eq_pos == -1:
            g.logger.Warning('Ignoring malformed override (no =): {}'.format(item))
            continue

        path_str = item[:eq_pos].strip()
        raw_value = item[eq_pos + 1:]
        segments = _parse_path_segments(path_str)
        value = _coerce_value(raw_value)

        # Walk to the parent of the target key
        obj = g.config
        try:
            for seg in segments[:-1]:
                obj = _resolve_segment(obj, seg, path_str)
            last = segments[-1]
            if isinstance(last, int):
                if last >= len(obj):
                    g.logger.Warning('Override index out of range: {}'.format(path_str))
                    continue
                obj[last] = value
            elif isinstance(obj, list):
                # A name as the FINAL segment on a list would overwrite the
                # entire matched entry with a scalar, which is never meaningful
                # (the caller almost certainly meant '...[name].some_key=value').
                # Refuse and warn rather than silently clobbering the entry.
                g.logger.Warning(
                    'Override targets named list entry "{}" without a trailing '
                    'key; refusing to overwrite the entry: {}'.format(last, path_str))
                continue
            else:
                if last not in obj:
                    g.logger.Warning('Override key not found in config: {}'.format(path_str))
                    continue
                obj[last] = value
            g.logger.Debug(1, 'CLI override applied: {} = {}'.format(path_str, value))
        except (KeyError, IndexError, TypeError) as e:
            g.logger.Warning('Override path invalid ({}): {}'.format(e, path_str))


def process_config(args, ctx):
    # parse YAML config file into a dictionary with defaults

    has_secrets = False
    secrets_file = None

    def _correct_type(val, t):
        if val is None:
            return None
        if t == 'int':
            return int(val)
        elif t == 'eval':
            if isinstance(val, (dict, list, tuple)):
                return val
            return ast.literal_eval(val) if val else None
        elif t == 'dict':
            if isinstance(val, dict):
                return val
            if isinstance(val, str):
                return ast.literal_eval(val) if val else None
            return val
        elif t == 'str_split':
            if isinstance(val, list):
                return val
            return str_split(val) if val else None
        elif t == 'string':
            # YAML reads unquoted yes/no as booleans; the flags compare against 'yes'/'no'
            if isinstance(val, bool):
                return 'yes' if val else 'no'
            return str(val) if val is not None else val
        elif t == 'float':
            return float(val)
        else:
            g.logger.Error(
                'Unknown conversion type {} for config key'.format(t))
            return val

    def _resolve_secret(val):
        """Recursively resolve !TOKEN secret references in strings, dicts, and lists."""
        if isinstance(val, str):
            if not val or val[0] != '!':
                return val
            g.logger.Debug(2, 'Secret token found in config: {}'.format(val))
            if not has_secrets:
                raise ValueError('Secret token found, but no secret file specified')
            token = val[1:]
            secrets_dict = secrets_file.get('secrets', {})
            # Case-insensitive lookup: try exact match first, then lowercase
            if token in secrets_dict:
                return secrets_dict[token]
            token_lower = token.lower()
            for k, v in secrets_dict.items():
                if k.lower() == token_lower:
                    return v
            raise ValueError('secret token {} not found in secrets file'.format(val))
        elif isinstance(val, dict):
            return {k: _resolve_secret(v) for k, v in val.items()}
        elif isinstance(val, list):
            return [_resolve_secret(item) for item in val]
        return val

    try:
        g.logger.Info('Reading config from: {}'.format(args.get('config')))
        with open(args.get('config')) as f:
            yml = yaml.safe_load(f)

        if not yml:
            raise ValueError('Config file is empty or invalid YAML')

        # Handle secrets file (YAML format)
        secrets_filename = None
        if yml.get('general', {}).get('secrets'):
            secrets_filename = yml['general']['secrets']
            if not os.path.isfile(secrets_filename):
                raise FileNotFoundError('Secrets file not found: {}'.format(secrets_filename))
            g.logger.Info('Reading secrets from: {}'.format(secrets_filename))
            has_secrets = True
            g.config['secrets'] = secrets_filename
            with open(secrets_filename) as f:
                secrets_file = yaml.safe_load(f)
            if not secrets_file:
                raise ValueError('Secrets file is empty or invalid YAML')
        else:
            g.logger.Debug(1, 'No secrets file configured')

        # First, fill in config with default values from config_vals
        for k, v in g.config_vals.items():
            val = v.get('default', None)
            g.config[k] = _correct_type(val, v['type'])

        # Flatten YAML sections into g.config
        flat_sections = ['general', 'remote']
        for section in flat_sections:
            if section not in yml:
                continue
            for k, v in yml[section].items():
                # Resolve secret tokens for string values
                v = _resolve_secret(v)
                if k in g.config_vals:
                    g.config[k] = _correct_type(v, g.config_vals[k]['type'])
                else:
                    g.logger.Info('Config key "{}" in [{}] is not recognized — ignoring'.format(k, section))

        # Handle [ml] section
        if 'ml' in yml:
            ml_section = yml['ml']
            for k, v in ml_section.items():
                if k in ('ml_sequence', 'stream_sequence'):
                    # These are native dicts from YAML - resolve secrets recursively
                    g.config[k] = _resolve_secret(v)
                else:
                    g.logger.Info('Config key "{}" in [ml] is not recognized — ignoring'.format(k))

        # Handle [push] section as nested dict
        # An empty `push:` loads as None, and unquoted yes/no as booleans; the
        # push code reads it with .get() and compares flags against 'yes'.
        push = _resolve_secret(yml.get('push') or {})
        g.config['push'] = {
            k: ('yes' if v else 'no') if isinstance(v, bool) else v
            for k, v in push.items()
        } if isinstance(push, dict) else {}

        # SSL settings
        if g.config['allow_self_signed'] == 'yes':
            ctx.check_hostname = False
            ctx.verify_mode = ssl.CERT_NONE
            g.logger.Debug(1, 'allowing self-signed certs to work...')
        else:
            g.logger.Debug(1, 'strict SSL cert checking is on...')

        g.polygons = []
        g.zone_patterns = {}

        # Check if we have custom overrides for this monitor
        g.logger.Debug(2, 'Now checking for monitor overrides')
        if 'monitorid' in args and args.get('monitorid'):
            mid = args.get('monitorid')
            monitors = yml.get('monitors', {})

            # Try both int and string keys
            monitor_cfg = monitors.get(int(mid)) if mid.isdigit() else None
            if monitor_cfg is None:
                monitor_cfg = monitors.get(mid)
            if monitor_cfg is None:
                monitor_cfg = monitors.get(str(mid))

            if monitor_cfg:
                # Apply config overrides from monitor section (deep-merge dicts).
                # This runs before the zone loop below so a per-monitor
                # import_zm_zones/only_triggered_zm_zones is already in effect there.
                for k, v in monitor_cfg.items():
                    if k in ('zones',):
                        continue
                    v = _resolve_secret(v)
                    if isinstance(v, dict) and isinstance(g.config.get(k), dict):
                        g.config[k] = _deep_merge(g.config[k], v)
                        g.logger.Debug(3, '[monitor-{}] deep-merged key:{} result:{}'.format(mid, k, g.config[k]))
                    elif k in g.config_vals:
                        g.logger.Debug(3, '[monitor-{}] overrides key:{} with value:{}'.format(mid, k, v))
                        g.config[k] = _correct_type(v, g.config_vals[k]['type'])
                    else:
                        g.logger.Debug(3, '[monitor-{}] overrides key:{} with value:{}'.format(mid, k, v))
                        g.config[k] = v

            # Zone import (if needed) is now handled by zm_detect.py
            # after ZMClient creation, via import_zm_zones(mid, reason, zm_client).
            if g.config['only_triggered_zm_zones'] == 'yes':
                g.config['import_zm_zones'] = 'yes'

            if monitor_cfg:
                # Process zone definitions. coords are optional: a zone may name
                # patterns only and let import_zm_zones() supply ZM's geometry.
                zones = monitor_cfg.get('zones', {})
                for zone_name, zone_data in zones.items():
                    name = normalize_zone_name(zone_name)
                    pattern = zone_data.get('detection_pattern', None)
                    ignore_pattern = zone_data.get('ignore_pattern', None)
                    g.zone_patterns[name] = {
                        'pattern': pattern,
                        'ignore_pattern': ignore_pattern,
                    }
                    coords_str = zone_data.get('coords', '')
                    if not coords_str:
                        if g.config['import_zm_zones'] == 'yes':
                            g.logger.Debug(2, 'zone {} has no coords, taking geometry from ZoneMinder'.format(name))
                        else:
                            g.logger.Error(
                                'zone "{}" has no coords and import_zm_zones is not yes, '
                                'so it has no effect'.format(zone_name))
                        continue
                    if g.config['only_triggered_zm_zones'] == 'yes':
                        g.logger.Debug(2, 'ignoring polygon: {} as only_triggered_zm_zones is true'.format(name))
                        continue
                    p = str2tuple(coords_str)
                    g.polygons.append({
                        'name': name,
                        'value': p,
                        'pattern': pattern,
                        'ignore_pattern': ignore_pattern,
                    })
                    g.logger.Debug(2, 'adding polygon: {} [{}] pattern={} ignore_pattern={}'.format(
                        name, coords_str, pattern, ignore_pattern))
        else:
            g.logger.Info(
                'Ignoring monitor specific settings, as you did not provide a monitor id'
            )
    except Exception as e:
        g.logger.Error('Error parsing config:{}'.format(args.get('config')))
        g.logger.Error('Error was:{}'.format(e))
        g.logger.Fatal('error: Traceback:{}'.format(traceback.format_exc()))
        sys.exit(1)

    # Path substitution: replace ${base_data_path} (and legacy {{base_data_path}})
    # in all string values throughout the config, including nested ml_sequence.
    g.logger.Debug(3, 'Doing path substitution for base_data_path')
    base_data_path = str(g.config.get('base_data_path', '/var/lib/zmeventnotification'))

    def _substitute_paths(obj):
        """Recursively replace ${base_data_path} and legacy {{base_data_path}} in strings."""
        if isinstance(obj, str):
            obj = obj.replace('${base_data_path}', base_data_path)
            obj = obj.replace('{{base_data_path}}', base_data_path)
            return obj
        elif isinstance(obj, dict):
            return {k: _substitute_paths(v) for k, v in obj.items()}
        elif isinstance(obj, list):
            return [_substitute_paths(item) for item in obj]
        return obj

    # Substitute flat string config values
    for gk, gv in g.config.items():
        if isinstance(gv, str):
            g.config[gk] = _substitute_paths(gv)

    # Substitute nested structures (ml_sequence, stream_sequence)
    for gk in ('ml_sequence', 'stream_sequence'):
        if gk in g.config and isinstance(g.config[gk], dict):
            g.config[gk] = _substitute_paths(g.config[gk])

    # Now munge config if testing args provide
    if args.get('file'):
        g.config['write_image_to_zm'] = 'no'
        g.logger.Debug(1, '--file mode: disabled write_image_to_zm')

    if args.get('output_path'):
        g.logger.Debug(1, 'Output path modified to {}'.format(args.get('output_path')))
        g.config['image_path'] = args.get('output_path')
        g.config['write_debug_image'] = 'yes'
        try:
            os.makedirs(g.config['image_path'], exist_ok=True)
        except OSError as e:
            g.logger.Error('Could not create output path {}: {}'.format(g.config['image_path'], e))

    # Apply CLI overrides last — highest priority
    if args.get('override'):
        apply_cli_overrides(args['override'])


def face_train_options(config):
    """Return the dlib entry of ml_sequence.face.sequence, which holds
    known_images_path and the training knobs, or None if there is no dlib
    entry with a known_images_path."""
    seq = config.get('ml_sequence', {}).get('face', {}).get('sequence', [])
    return next((s for s in seq if s.get('face_detection_framework') == 'dlib'
                 and s.get('known_images_path')), None)
