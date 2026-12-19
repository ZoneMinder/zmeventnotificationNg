# Changelog

All notable changes to this project will be documented in this file.


## [7.0.42] - 2026-12-19

### Miscellaneous

- bump version to v7.0.42 ([340a654](https://github.com/ZoneMinder/zmeventnotificationNg/commit/340a654fd5b7034f611172f208352e191e7e7e0f))

## [7.0.41] - 2026-12-13

### Documentation

- update CHANGELOG for v7.0.41 ([bb75455](https://github.com/ZoneMinder/zmeventnotificationNg/commit/bb75455012bf8ffb367364c6418e83bf34701333))

### Features

- pass ZoneMinder Inactive and Privacy zones to pyzm ([296b0bd](https://github.com/ZoneMinder/zmeventnotificationNg/commit/296b0bd82ba4b95f3d46371820ef44b850216147))

### Miscellaneous

- bump version to v7.0.41 ([ef02da0](https://github.com/ZoneMinder/zmeventnotificationNg/commit/ef02da04170bfff095eae03a6548000ff292da20))

### Testing

- contract-test pyzm Zone.type and the stub's Zone ([1e9c4e4](https://github.com/ZoneMinder/zmeventnotificationNg/commit/1e9c4e41cfedf4b744934da831525b454e8aa06d))

## [7.0.40] - 2026-12-07

### Documentation

- update CHANGELOG for v7.0.40 ([94930c1](https://github.com/ZoneMinder/zmeventnotificationNg/commit/94930c1e182fb40dea3e365f0d47feee035e3101))
- explain the "could not fetch the frame" gateway warning ([87af97a](https://github.com/ZoneMinder/zmeventnotificationNg/commit/87af97a8a74ef63f57659742bdfcc9b968e4f282))

### Features

- keep the user's comments when upgrading a config ([e6c66c2](https://github.com/ZoneMinder/zmeventnotificationNg/commit/e6c66c2723f35dc7fb9628496eaf2a6da737f2fc))

### Miscellaneous

- bump version to v7.0.40 ([5da5a15](https://github.com/ZoneMinder/zmeventnotificationNg/commit/5da5a155a8a735bfa8e906ba8e4d78a490292fcc))

## [7.0.39] - 2026-11-26

### Documentation

- update CHANGELOG for v7.0.39 ([2e7c262](https://github.com/ZoneMinder/zmeventnotificationNg/commit/2e7c262e34ec929e4a10ec73a61f3b71e5ec4331))
- drop max_size from the face model example ([a9c5ff9](https://github.com/ZoneMinder/zmeventnotificationNg/commit/a9c5ff945aa1a7b723b1a05b9274c7955abf1348))

### Miscellaneous

- bump version to v7.0.39 ([cc11c96](https://github.com/ZoneMinder/zmeventnotificationNg/commit/cc11c961462db3fbd7e16bd00aa1c10751e46cf3))

## [7.0.38] - 2026-11-25

### Bug Fixes

- read an empty or unquoted push section the way the hook expects refs [#91](https://github.com/ZoneMinder/zmeventnotificationNg/issues/91) ([dd5ffcf](https://github.com/ZoneMinder/zmeventnotificationNg/commit/dd5ffcf205f380ab50b0f5a859abdd38a7cd5c77))
- give an upgraded secrets.yml the owner and mode of a fresh install refs [#93](https://github.com/ZoneMinder/zmeventnotificationNg/issues/93) ([390949a](https://github.com/ZoneMinder/zmeventnotificationNg/commit/390949af34c7e1c782413678ac5ed7e09e6fcd1a))
- read unquoted yes/no as yes/no in the hook's string settings refs [#89](https://github.com/ZoneMinder/zmeventnotificationNg/issues/89) ([e7ea2de](https://github.com/ZoneMinder/zmeventnotificationNg/commit/e7ea2dea661df99cf2a3d410f1d1dca63f33397f))
- mask the token in the uniq pushstate log and drop the counter to 0 refs [#87](https://github.com/ZoneMinder/zmeventnotificationNg/issues/87) ([1f459ca](https://github.com/ZoneMinder/zmeventnotificationNg/commit/1f459ca5bfecb6af53686769aa5c84ad93cd7f5e))
- mask FCM tokens in the send, job and disconnect logs refs [#87](https://github.com/ZoneMinder/zmeventnotificationNg/issues/87) ([6ae2d02](https://github.com/ZoneMinder/zmeventnotificationNg/commit/6ae2d029d9a0abf59a4944c1fba49e32ac6628af))
- refuse control filter from a connection that has not authenticated refs [#85](https://github.com/ZoneMinder/zmeventnotificationNg/issues/85) ([d21ecea](https://github.com/ZoneMinder/zmeventnotificationNg/commit/d21eceae9b95510d0fae80451b0254d0fc724226))
- refuse ES logins from disabled ZoneMinder users refs [#83](https://github.com/ZoneMinder/zmeventnotificationNg/issues/83) ([4a6d42e](https://github.com/ZoneMinder/zmeventnotificationNg/commit/4a6d42ecc5b504f959a7e44ac4962a9509a13489))
- judge the event end notification by the end cause in es_rules refs [#81](https://github.com/ZoneMinder/zmeventnotificationNg/issues/81) ([54e966d](https://github.com/ZoneMinder/zmeventnotificationNg/commit/54e966d5ec4148c93ea00cf1899473f62a62653b))
- match an overnight rule's daysofweek against the day its window starts refs [#79](https://github.com/ZoneMinder/zmeventnotificationNg/issues/79) ([b1de648](https://github.com/ZoneMinder/zmeventnotificationNg/commit/b1de648655c8ad721e7eb20540051704afcffddb))

### Documentation

- update CHANGELOG for v7.0.38 ([cba0d9c](https://github.com/ZoneMinder/zmeventnotificationNg/commit/cba0d9ce9c8ad8c9ac9a42f779c3cf3d43cbc2a1))

### Miscellaneous

- bump version to v7.0.38 ([36266be](https://github.com/ZoneMinder/zmeventnotificationNg/commit/36266beefbd4289cd66bbcd6aee1925210087a06))

## [7.0.37] - 2026-11-19

### Bug Fixes

- stream_sequence frame_strategy wins when migrating, as in v1 ([54d085a](https://github.com/ZoneMinder/zmeventnotificationNg/commit/54d085a20b72b0215f31b601a8cf05ebb06b7e61))
- move frame_strategy to ml_sequence.general when migrating ini ([da8bfe3](https://github.com/ZoneMinder/zmeventnotificationNg/commit/da8bfe3db10e1c07ff2188222577e34f78dcdf21))
- treat a dlib entry without known_images_path as missing ([329606f](https://github.com/ZoneMinder/zmeventnotificationNg/commit/329606fe3e20b602357b65252647cd0dfe622fa8))
- train faces from the dlib entry in ml_sequence.face.sequence ([c5f42c2](https://github.com/ZoneMinder/zmeventnotificationNg/commit/c5f42c2406103421b85b53dbd2a9ac71f36ba787))
- weigh monitor Importance when logging memory verify failures ([e79caaa](https://github.com/ZoneMinder/zmeventnotificationNg/commit/e79caaa7d09e238b3e4087f20a079d504cbcb40b))

### Documentation

- update CHANGELOG for v7.0.37 ([53de110](https://github.com/ZoneMinder/zmeventnotificationNg/commit/53de110edbd000022a1341a938466add5a199c12))
- point the e2e prerequisites at pyzm's .env.zm_e2e ([493a484](https://github.com/ZoneMinder/zmeventnotificationNg/commit/493a48452af14118cc366b88c7ae3662b4a63bf2))
- list git as an install prerequisite ([7081540](https://github.com/ZoneMinder/zmeventnotificationNg/commit/708154089677bef21e072b7ab0f75c66372214db))

### Miscellaneous

- bump version to v7.0.37 ([f97ee23](https://github.com/ZoneMinder/zmeventnotificationNg/commit/f97ee2374e534748f411b8a42e4a14dc30f23bab))

### Testing

- cover Importance-weighted memory verify warning in checkNewEvents ([45223c2](https://github.com/ZoneMinder/zmeventnotificationNg/commit/45223c292fa00dcf4c8adb02e6c279eea9fe595e))

## [7.0.36] - 2026-10-25

### Documentation

- update CHANGELOG for v7.0.36 ([2bed93b](https://github.com/ZoneMinder/zmeventnotificationNg/commit/2bed93b1ff8ace3cf38a461c46f26d8332c77ca0))

### Miscellaneous

- bump version to v7.0.36 ([81211bd](https://github.com/ZoneMinder/zmeventnotificationNg/commit/81211bd45eb501992b748e5192edf142d592266b))

## [7.0.35] - 2026-10-25

### Bug Fixes

- check more before dropping mysql-connector ([265b4d2](https://github.com/ZoneMinder/zmeventnotificationNg/commit/265b4d218916335bb95b8b77b56367e646ecf0c4))
- write the detection to event Notes from the fork ([3803232](https://github.com/ZoneMinder/zmeventnotificationNg/commit/3803232798ed3890cf194053564196fbc58c3b11))
- warn when cv2 loads from user site-packages ([e17fafa](https://github.com/ZoneMinder/zmeventnotificationNg/commit/e17fafa327134320efa58d5f96f697a18bdf3b31))
- feat: add locale override for FCM timestamps in [#63](https://github.com/ZoneMinder/zmeventnotificationNg/pull/63) ([5669636](https://github.com/ZoneMinder/zmeventnotificationNg/commit/56696369ab470e542618467ec5fec61c04caf989))
- option 1 for an existing tag is a new version ([c604302](https://github.com/ZoneMinder/zmeventnotificationNg/commit/c604302e7ffea78958efab395b56e2ea1dd3a3e8))

### CI/CD

- don't prove red a test file that only lost tests ([516abc5](https://github.com/ZoneMinder/zmeventnotificationNg/commit/516abc53497ea89940846ff04fa719b73b6dbd95))
- run the gate, proven red, mutation smoke, and PR body check ([986bb62](https://github.com/ZoneMinder/zmeventnotificationNg/commit/986bb62b5a17832a39b6d0304bcf2393d821b47a))

### Documentation

- update CHANGELOG for v7.0.35 ([d2e62f7](https://github.com/ZoneMinder/zmeventnotificationNg/commit/d2e62f7905f88271d7d7da8c0a50c1d5873c88d0))
- say when install.sh drops mysql-connector in Path 2 ([dee9b65](https://github.com/ZoneMinder/zmeventnotificationNg/commit/dee9b65a4d26dda003ff0a223d9395750c125e4c))
- describe install.sh's database driver switch ([94551a8](https://github.com/ZoneMinder/zmeventnotificationNg/commit/94551a804b4423c4f9366196a18e6d6fda5bce51))
- note that forks write DB values they read back themselves ([15d5397](https://github.com/ZoneMinder/zmeventnotificationNg/commit/15d53970e89ca83a23fc71de4830fb638fbf0905))
- fix the Sphinx build warnings ([a86f2e4](https://github.com/ZoneMinder/zmeventnotificationNg/commit/a86f2e41fa226c7766912be4e9c33ae850cc2ff4))
- retitle Path 2 Step 2 now that it covers MQTT too ([71ba95e](https://github.com/ZoneMinder/zmeventnotificationNg/commit/71ba95e292c95f34d24d7cfc0f43543d7a5bcf9f))
- move the MQTT module install up into Path 2 Step 2 ([c47eb94](https://github.com/ZoneMinder/zmeventnotificationNg/commit/c47eb9492d89d8b3663eec78948ed89f9de1601e))
- run venv pip with sudo, verify cv2 as the hook sees it ([7e998fd](https://github.com/ZoneMinder/zmeventnotificationNg/commit/7e998fd1584cc942e4f71b4567fd6ebcab1c8df9))

### Features

- remove mysql-connector-python once PyMySQL works ([e40248b](https://github.com/ZoneMinder/zmeventnotificationNg/commit/e40248b89ac29e64868a61b5f26c19ce46a07448))
- add locale override for FCM timestamps ([9076c73](https://github.com/ZoneMinder/zmeventnotificationNg/commit/9076c73cb49df12ef650efac2b4efaa9e39ccfbf))

### Miscellaneous

- bump version to v7.0.35 ([f603953](https://github.com/ZoneMinder/zmeventnotificationNg/commit/f6039535db17da8c9968e6e9d1e38a6ccb5a45ed))
- run the instruction gate and ratchet in make gate and pre-commit ([227c435](https://github.com/ZoneMinder/zmeventnotificationNg/commit/227c4353fc7b794d9042119ed350cd98683294b1))
- add the PR body check and a PR template ([a884669](https://github.com/ZoneMinder/zmeventnotificationNg/commit/a884669b506fa1620f73eb23065a85affe610a6b))
- add a mutation smoke for the token file, job lines, and secrets ([62bb408](https://github.com/ZoneMinder/zmeventnotificationNg/commit/62bb408a3496f652699ab582e98edf34a4de6471))
- add proven red, running a branch's tests against the old code ([546fa13](https://github.com/ZoneMinder/zmeventnotificationNg/commit/546fa13b93ea9945111c8fd2a3ca68accac45fa9))
- add the count ratchet, seeded with today's violations ([630156a](https://github.com/ZoneMinder/zmeventnotificationNg/commit/630156aeae961b687aa842f2eff656f8ef44b674))
- move agent rules to gap-trap instruction files with a gate ([97578c5](https://github.com/ZoneMinder/zmeventnotificationNg/commit/97578c594f50305bfea2ca788bc37e16fd893acf))

### Refactoring

- drop the unused event_description job ([22e684f](https://github.com/ZoneMinder/zmeventnotificationNg/commit/22e684f795c429bf79947579009db89132d7b5e9))

## [7.0.34] - 2026-10-03

### Bug Fixes

- no uninitialized warning in the new-event log line ([703783d](https://github.com/ZoneMinder/zmeventnotificationNg/commit/703783d3c7041cfc6da5392f8911ce19f8777f0c))
- find the pyzm pin when it carries extras ([d4692d3](https://github.com/ZoneMinder/zmeventnotificationNg/commit/d4692d30db052bf8786d33502df3072e4a78f105))
- use snapshot for fid=objdetect when hooks are disabled ([eb43204](https://github.com/ZoneMinder/zmeventnotificationNg/commit/eb43204d4c0ff2fca8216aca568d0f7e919ec271))
- keep unknown YAML tags verbatim in config upgrade ([ac8ee86](https://github.com/ZoneMinder/zmeventnotificationNg/commit/ac8ee8694eb33d45cb695103b3946ed1fee97666))
- keep ' # ...' in migrated zmeventnotification.ini values ([fa70936](https://github.com/ZoneMinder/zmeventnotificationNg/commit/fa709369ec7f7738bff66edb9295db1476324d8b))
- edit symlinked configs through the link ([cc2449b](https://github.com/ZoneMinder/zmeventnotificationNg/commit/cc2449bd9a1cd7f58615d8817f2be7e206444fe1))
- quote PYTHON and PIP so a venv path with a space works ([7ac77b0](https://github.com/ZoneMinder/zmeventnotificationNg/commit/7ac77b0329d65da63cea1e093349f71cf19b3352))
- create the -o output directory ([d120314](https://github.com/ZoneMinder/zmeventnotificationNg/commit/d1203149d5e970fa2609a3f2776222b8c25f8323))
- no undef warning when a monitor has no push interval ([4a067f8](https://github.com/ZoneMinder/zmeventnotificationNg/commit/4a067f8fb3b672e84d1db5986d72f40c1261be07))
- don't report a finished event as new right after start ([255cfcf](https://github.com/ZoneMinder/zmeventnotificationNg/commit/255cfcfedf61ab9434d0f3f489470be771555c7e))
- skip a token FCM rejected for the rest of the event ([8b824a7](https://github.com/ZoneMinder/zmeventnotificationNg/commit/8b824a719f91d69ddb972359cd6701cf2deaf90b))
- one End: prefix per client; end cause falls back to start cause ([afebb43](https://github.com/ZoneMinder/zmeventnotificationNg/commit/afebb4325bc3f0518f0d0f85622c92b8c62e58fa))
- no uninitialized warning per tick when alarm cause is not read ([5594eb3](https://github.com/ZoneMinder/zmeventnotificationNg/commit/5594eb3a06fef0e7ec9c93075f8fc0f050c3cf49))
- warn that network.address is ignored without SSL ([592b810](https://github.com/ZoneMinder/zmeventnotificationNg/commit/592b81099e0974dc21b8ce9b1a3cc0e83406e6d9))
- count each event once in the parent's badge and monthly count ([f7360cc](https://github.com/ZoneMinder/zmeventnotificationNg/commit/f7360cc0e2ed09fbb4a1a3cadd3a453fd40388cc))
- keep dash from silently running nothing; fix --help text ([df9855a](https://github.com/ZoneMinder/zmeventnotificationNg/commit/df9855a5c6ad90be2bff9b3ee22fef5faa5cf444))
- config upgrade backup is never world-readable ([7c4bb09](https://github.com/ZoneMinder/zmeventnotificationNg/commit/7c4bb092a666bd9e11a2ac3ebaecf206f6d748f8))
- log the API push command at Info again ([874a507](https://github.com/ZoneMinder/zmeventnotificationNg/commit/874a5074dcb911afca0ff51c3d45fbba9a557f6d))
- signal token deletion to the parent after releasing the lock ([3f0dc92](https://github.com/ZoneMinder/zmeventnotificationNg/commit/3f0dc92ecb89d252c4bff8c311fe3c52a8809f9a))
- also drop a rejected token held by a disconnected websocket ([37bebb1](https://github.com/ZoneMinder/zmeventnotificationNg/commit/37bebb1267fdc99959e7ce96d40bd997cd5f2410))
- keep INI migration when only the hook config is skipped ([2451424](https://github.com/ZoneMinder/zmeventnotificationNg/commit/24514247a584b62d39ffe97485565f8472bbc95a))
- fail preflight on missing gh auth or non-master branch ([228bdb9](https://github.com/ZoneMinder/zmeventnotificationNg/commit/228bdb949ae29b2cab0a44f0b1d85a49647f37cd))
- do not require a global pip3 when installing into a venv ([e450b94](https://github.com/ZoneMinder/zmeventnotificationNg/commit/e450b9419dc1a161005f9ec80ff88a74f1b4b381))
- honor --no-install-hook/--no-install-config for INI upgrade ([7a9a663](https://github.com/ZoneMinder/zmeventnotificationNg/commit/7a9a6630c93ec293f8101a5b1b1f496b3be14e4e))
- create TARGET_BIN_HOOK before installing hook scripts ([90d13b1](https://github.com/ZoneMinder/zmeventnotificationNg/commit/90d13b11e8bf15ed708b68f37cd1f9bbe15448e5))
- never rm -rf a populated non-venv ZM_VENV directory ([9f5de8a](https://github.com/ZoneMinder/zmeventnotificationNg/commit/9f5de8aabebee155a4bc8d1dbc385a957bfc4877))
- install secrets.yml mode 640, not world-readable ([e4e61fc](https://github.com/ZoneMinder/zmeventnotificationNg/commit/e4e61fcdae43a1110265d4543e64987eccfd9933))
- make /etc/zm path rewrite idempotent ([237ff1b](https://github.com/ZoneMinder/zmeventnotificationNg/commit/237ff1bba53480a0fe90f15640df707c93d6a4b9))
- warn in install_doctor when the secrets file is world-readable ([b5519e2](https://github.com/ZoneMinder/zmeventnotificationNg/commit/b5519e2321c3b56a89539d2467d72af350f2dd61))
- treat models without an enabled key as enabled in install_doctor ([c497508](https://github.com/ZoneMinder/zmeventnotificationNg/commit/c49750885bdaabd814ae2b412301544759e33495))
- keep [monitor-N] variable overrides per monitor in migration ([488536b](https://github.com/ZoneMinder/zmeventnotificationNg/commit/488536b08a60cfa09234af088c46c48b15177630))
- strip INI quotes from zone detection patterns in migration ([c4601a4](https://github.com/ZoneMinder/zmeventnotificationNg/commit/c4601a4898600b21a2e0625284efdc07e9b026cd))
- keep scalar text intact in config_upgrade_yaml round-trip ([5983a63](https://github.com/ZoneMinder/zmeventnotificationNg/commit/5983a638b74d5ff36155d124283e2b574cf054bf))
- back up config before config_upgrade_yaml rewrites it ([0551a2c](https://github.com/ZoneMinder/zmeventnotificationNg/commit/0551a2c8db945476a0eb518b664b29e7a29e5fde))
- do not merge example monitor entries into user configs ([42986d7](https://github.com/ZoneMinder/zmeventnotificationNg/commit/42986d7138b18e399af4f0ad08864134a3517e10))
- enforce max_parallel_hooks for events arriving in the same tick ([c0cae55](https://github.com/ZoneMinder/zmeventnotificationNg/commit/c0cae55e1cc57ff45a78a5109341736534f8e3b2))
- token deleted after FCM rejection no longer comes back ([e035515](https://github.com/ZoneMinder/zmeventnotificationNg/commit/e03551585056d75bbe0385217ab5d3047bca48cc))
- write the token file atomically and lock read-modify-write ([5440f15](https://github.com/ZoneMinder/zmeventnotificationNg/commit/5440f157b79bbfd8cc97e42ae4b1ed600cd7ce76))
- count badge and monthly FCM sends in the parent ([23c1ded](https://github.com/ZoneMinder/zmeventnotificationNg/commit/23c1dede9db75b30596091862fe623572a1cbeb0))
- bad detection JSON on the job pipe no longer kills the daemon ([cd44eed](https://github.com/ZoneMinder/zmeventnotificationNg/commit/cd44eed65ed06e9ad7473fd2e846600ae8c5f3b4))
- honor escontrol mute for event end notifications ([cf82910](https://github.com/ZoneMinder/zmeventnotificationNg/commit/cf82910b2c169d02cd0b32dcd9cc9eb9bc68f7ca))
- bad hook JSON or malformed rule no longer kills the event fork ([c663881](https://github.com/ZoneMinder/zmeventnotificationNg/commit/c6638813f766dea1d80ebee6859329e198f10e93))
- pass event values to hooks and scripts as arguments, not shell text ([de32cc3](https://github.com/ZoneMinder/zmeventnotificationNg/commit/de32cc30f884b6f54d04cdf92a78c56713e28e57))
- send without attachment when the event image is missing ([9b56e2d](https://github.com/ZoneMinder/zmeventnotificationNg/commit/9b56e2ddbe8e1c4d1d56a7f1ed607a3482ff5bc7))
- add timeout to the Pushover API request ([80ab417](https://github.com/ZoneMinder/zmeventnotificationNg/commit/80ab417c4948e0f6b86794f39c1aca2a414aca39))
- read secrets when either credential is missing ([d1ce895](https://github.com/ZoneMinder/zmeventnotificationNg/commit/d1ce8950d6ca15c4fdee505c9a41e381a369b781))
- match ZM zone names literally in alarm cause ([2f9a2a9](https://github.com/ZoneMinder/zmeventnotificationNg/commit/2f9a2a98bb8faf5b34eaa1b2f5a6ca0c6ef6f894))
- default image_path to ${base_data_path}/images ([4ab8c3c](https://github.com/ZoneMinder/zmeventnotificationNg/commit/4ab8c3c2e03eeb06d97cb15d6c86e93e0c0638e5))
- let pyzm derive portal URL when portal is empty ([f84f0c1](https://github.com/ZoneMinder/zmeventnotificationNg/commit/f84f0c15ae95032851bc4d51380e6a126eed2d39))
- fetch real frame for URL-mode gateway results ([e9c43a3](https://github.com/ZoneMinder/zmeventnotificationNg/commit/e9c43a329813d73e642ad0b268ffc461a27b018f))
- URL-encode picture portal credentials ([89a3cef](https://github.com/ZoneMinder/zmeventnotificationNg/commit/89a3cef6d9e6854d55f9c48235f8d2d6379b815e))
- isolate throttle-check errors per token ([8bae301](https://github.com/ZoneMinder/zmeventnotificationNg/commit/8bae3016c28703b87455dd41f07f0c1baa2c06fb))
- delete FCM token only on token-specific errors ([17683a5](https://github.com/ZoneMinder/zmeventnotificationNg/commit/17683a5d86715ab55c9b4d2fba217042d65a33c2))
- match a message's connection by identity, not ip:port ([1125bd2](https://github.com/ZoneMinder/zmeventnotificationNg/commit/1125bd27574f3f5a8bf1d14fd6c0e189e5c33fbd))
- keep command-line arguments on self-restart ([452e892](https://github.com/ZoneMinder/zmeventnotificationNg/commit/452e892ff01821561f1aaa4df79ea3aa6bf4ba55))
- honor network.address when SSL is off ([2bca060](https://github.com/ZoneMinder/zmeventnotificationNg/commit/2bca06017ed51253c438e36091e16e9fa11aa78f))
- exit when the SSL listener cannot be created ([d9dbd61](https://github.com/ZoneMinder/zmeventnotificationNg/commit/d9dbd61f4054d649044142678f7a71b0c06a6950))
- stop trigger cause leaking into later events ([9a4227a](https://github.com/ZoneMinder/zmeventnotificationNg/commit/9a4227a891851e35464b7b0e761563365580e908))
- reject escontrol login when no password is configured ([cb2a655](https://github.com/ZoneMinder/zmeventnotificationNg/commit/cb2a6556616ee9c2903e79155282d60b8bdcef88))
- require authentication for push commands ([02d8754](https://github.com/ZoneMinder/zmeventnotificationNg/commit/02d87543233780033c40d39859d0226b82da72d8))
- reject non-object messages and contain handler exceptions ([de109a7](https://github.com/ZoneMinder/zmeventnotificationNg/commit/de109a7684035263c4e3ab4e3cd8c76bd3b128ce))
- run Perl compile check as the web user ([0a24bc3](https://github.com/ZoneMinder/zmeventnotificationNg/commit/0a24bc38b796aa4dcf4a20b247420a0c66767fad))

### Documentation

- update CHANGELOG for v7.0.34 ([344a97c](https://github.com/ZoneMinder/zmeventnotificationNg/commit/344a97c7c1993894a7990958f92a09686f589650))
- drop stale objdetect gif/mp4 note; list fid=objdetect once ([7ee1dd0](https://github.com/ZoneMinder/zmeventnotificationNg/commit/7ee1dd0b307422ae07fbf453a8aea416224e9b63))
- document hook_timeout; max_parallel_hooks drops, not queues ([16d665f](https://github.com/ZoneMinder/zmeventnotificationNg/commit/16d665f80a1d40fb8fd27ccc8bef8ce6854a3103))
- note user-visible changes from the review fixes; refresh log and backup examples ([da6303f](https://github.com/ZoneMinder/zmeventnotificationNg/commit/da6303fdce8200c7247b159a3c42bc3a1c6a32fd))
- describe new tools test coverage ([2a2f9ee](https://github.com/ZoneMinder/zmeventnotificationNg/commit/2a2f9ee616a6d5dbd8b987165a3a4ed09f6c4a07))
- map t/22-main-script.t and new websocket handler tests ([1c009d7](https://github.com/ZoneMinder/zmeventnotificationNg/commit/1c009d790190314f7bb6e4431a2513c35813bb5b))

### Features

- opt-in hook_timeout kills hung hooks ([de9273b](https://github.com/ZoneMinder/zmeventnotificationNg/commit/de9273b72807b28f5c94e98dc12131a7026fc318))

### Miscellaneous

- bump version to v7.0.34 ([36f02c1](https://github.com/ZoneMinder/zmeventnotificationNg/commit/36f02c16c0786a39ab78955381c6418258e585e9))
- require pyzm>=2.5.4 ([386114c](https://github.com/ZoneMinder/zmeventnotificationNg/commit/386114c4a81e1b186e87fd7ed481dbf966c49ac5))

### Testing

- pin INI migration comment/quote handling and core YAML tags ([727d885](https://github.com/ZoneMinder/zmeventnotificationNg/commit/727d8854ade096aea7bcad136cbce1c850866522))
- pin -o behaviour for an existing output dir ([687e5f5](https://github.com/ZoneMinder/zmeventnotificationNg/commit/687e5f5dc51c191269045d196b4eb1d5bdd53612))
- pin send decision when a monitor has no interval ([6e740ec](https://github.com/ZoneMinder/zmeventnotificationNg/commit/6e740ec64fd3ddc7e4ed9115e8fb35bd55a6d38b))
- pin hook argv/output/exit/pipe behavior for upcoming hook_timeout ([6cd6de6](https://github.com/ZoneMinder/zmeventnotificationNg/commit/6cd6de61b805912bb78efb07907d10bb2f016a5f))
- migrate shipped legacy objectconfig.ini; doctor main warns on world-readable secrets ([fc87232](https://github.com/ZoneMinder/zmeventnotificationNg/commit/fc8723289e36ad1d5ab6f78864a21393b0ca7b6d))
- pin token deletion against real push-proxy responses and pushover frame choice ([6e39e0a](https://github.com/ZoneMinder/zmeventnotificationNg/commit/6e39e0a7e333268d9aac2c9bb8b2a810c66d6640))
- cover atomic token-file replace, new-file mode and reload write-back ([07be426](https://github.com/ZoneMinder/zmeventnotificationNg/commit/07be4264706d7c20619e5d6b80e6579f42da02e9))
- pin make_release.sh preflight in a throwaway repo ([12dc1e8](https://github.com/ZoneMinder/zmeventnotificationNg/commit/12dc1e8b64163d413c0ebf363a6e004b55f4b470))
- pin install.sh function behavior in a sandbox ([7c650b7](https://github.com/ZoneMinder/zmeventnotificationNg/commit/7c650b7de058fbba0d65cd90ad29534cec605e77))
- pin install_doctor handling of YAML boolean enabled flags ([ee6c784](https://github.com/ZoneMinder/zmeventnotificationNg/commit/ee6c784ec715826b8703b7cb3ad309c4613c6608))
- pin plain monitor overrides in config_migrate_yaml ([c124a67](https://github.com/ZoneMinder/zmeventnotificationNg/commit/c124a678f5b5e8efee07bc31cdb7b351d9875ba2))
- pin config_upgrade_yaml end-to-end behavior ([cd154a4](https://github.com/ZoneMinder/zmeventnotificationNg/commit/cd154a49fb0c697c1f3ebb77e723b6aa9db29cdf))
- pin processJobs handling of every job type ([9b801c3](https://github.com/ZoneMinder/zmeventnotificationNg/commit/9b801c3df67d93dc946a24da1e744d9fe14ff675))
- pin hook/user-script/api-push argv and fork flow ([a97ba3d](https://github.com/ZoneMinder/zmeventnotificationNg/commit/a97ba3d772927fd0eb83d4b06273ffc5e0fce8c4))
- pin pushapi_pushover.py credentials, title and attachment ([306e491](https://github.com/ZoneMinder/zmeventnotificationNg/commit/306e491b5a9c00fb193df4268f117e271cb2aeac))
- pin zone-name matching against alarm cause ([c296565](https://github.com/ZoneMinder/zmeventnotificationNg/commit/c29656502bcd2ec34fd9076094268320935a7565))
- pin image_path default, explicit value and -o override ([0d72af7](https://github.com/ZoneMinder/zmeventnotificationNg/commit/0d72af7a6c24a546958329b9815083e42597ae75))
- carry result image through FakeResult.to_dict like pyzm ([99fbe47](https://github.com/ZoneMinder/zmeventnotificationNg/commit/99fbe47de55606db5c0aeed92ccde7182b4a4e9e))
- pin FCM token deletion, picture creds and per-token error isolation ([4332093](https://github.com/ZoneMinder/zmeventnotificationNg/commit/433209397a5b86207cd920f1a72e36ed7ea68095))
- characterize websocket handler and main-script subs ([7477b8a](https://github.com/ZoneMinder/zmeventnotificationNg/commit/7477b8aaa3ffb61905316304fb17887033bddc6f))

## [7.0.33] - 2026-10-03

### Bug Fixes

- make interval check atomic and stop end notifications moving it ([0d0006f](https://github.com/ZoneMinder/zmeventnotificationNg/commit/0d0006f609532aa4444fd903da033a4f953aa69c))
- serialize zm_detect push sends so token interval holds ([1c2edba](https://github.com/ZoneMinder/zmeventnotificationNg/commit/1c2edba7292a89528a6c886981af17463efc3743))
- enforce per-monitor notification interval across event forks ([1365e15](https://github.com/ZoneMinder/zmeventnotificationNg/commit/1365e152f4e11345c3c840ae3208e4459acfb6fe))
- give each loaded token a unique connection id ([82a64fa](https://github.com/ZoneMinder/zmeventnotificationNg/commit/82a64fa85102362a19e7a64a3908dfeb3753af1a))

### Documentation

- update CHANGELOG for v7.0.33 ([63548ec](https://github.com/ZoneMinder/zmeventnotificationNg/commit/63548ecbb8b9a2add2db2c7beda66811917ee037))

### Miscellaneous

- bump version to v7.0.33 ([b055267](https://github.com/ZoneMinder/zmeventnotificationNg/commit/b055267e4f52db3b69f1a77b967c8edbb13aa18d))

## [7.0.32] - 2026-09-25

### Bug Fixes

- handle time windows that cross midnight ([e67cc0f](https://github.com/ZoneMinder/zmeventnotificationNg/commit/e67cc0f2c593574819560359af179a5a0aac23bd))

### Documentation

- update CHANGELOG for v7.0.32 ([486b212](https://github.com/ZoneMinder/zmeventnotificationNg/commit/486b2125d8d33439209acd6dbdc6dfc778505d73))

### Miscellaneous

- bump version to v7.0.32 ([7a13b23](https://github.com/ZoneMinder/zmeventnotificationNg/commit/7a13b231bfe75ab4eee44bcde3b138d0ee29a971))

## [7.0.31] - 2026-09-18

### Bug Fixes

- constrain documented OpenCV installs to 4.x ([4e9d899](https://github.com/ZoneMinder/zmeventnotificationNg/commit/4e9d89987900126ba23391b3a370e9cc6759e523))
- diagnose broken cv2 imports and OpenCV 5 Darknet removal ([358b68f](https://github.com/ZoneMinder/zmeventnotificationNg/commit/358b68fe4ac3998e42e38f78c9af1c1e23c6e734))

### Documentation

- update CHANGELOG for v7.0.31 ([4f25eb2](https://github.com/ZoneMinder/zmeventnotificationNg/commit/4f25eb25fd0e65975dccb2c6bae0952f041b8b2b))
- state the OpenCV range per model family and recommend ONNX ([9534359](https://github.com/ZoneMinder/zmeventnotificationNg/commit/95343599899b31229d2689981c87003c9d12cc57))
- correct which models the shipped config enables ([add3dcc](https://github.com/ZoneMinder/zmeventnotificationNg/commit/add3dcc7dd6e6ea8f6a497d3def9c6ed3eee6e49))

### Miscellaneous

- bump version to v7.0.31 ([4f42496](https://github.com/ZoneMinder/zmeventnotificationNg/commit/4f42496f77e6da9eeb4958bfb9bc4a5caf8ec0b4))

### Refactoring

- drop dead check_opencv_version() ([1ebfc19](https://github.com/ZoneMinder/zmeventnotificationNg/commit/1ebfc19ccfea759fe08e37b7470af0f872401f23))

## [7.0.30] - 2026-08-29

### Bug Fixes

- join config zone patterns onto ZoneMinder zone geometry by name ([50beae7](https://github.com/ZoneMinder/zmeventnotificationNg/commit/50beae7d5f36f1d45a4b5505180e76685da9fc52))

### Documentation

- update CHANGELOG for v7.0.30 ([e1285a4](https://github.com/ZoneMinder/zmeventnotificationNg/commit/e1285a412c7dccc514b5f399b3633cdfb2a85a07))
- document zone_match_strategy alongside the ZM zone join ([31a6ac4](https://github.com/ZoneMinder/zmeventnotificationNg/commit/31a6ac43fde7a115a1c1064358bb9adaf2f56593))

### Miscellaneous

- bump version to v7.0.30 ([ad9862a](https://github.com/ZoneMinder/zmeventnotificationNg/commit/ad9862a3a093840379bacb62de8b0c3ed3d97cba))

### Testing

- load StubZM at compile time in t/21 ([9d72086](https://github.com/ZoneMinder/zmeventnotificationNg/commit/9d72086ea2b3f9c06c8ccafb35b1fb27cee7880a))

## [7.0.29] - 2026-07-30

### Bug Fixes

- depend on pyzm[ml] so onnx is installed ([02fc932](https://github.com/ZoneMinder/zmeventnotificationNg/commit/02fc93239c74feb6f9952f7595bc1cd8c1e1c878))

### Documentation

- update CHANGELOG for v7.0.29 ([782e230](https://github.com/ZoneMinder/zmeventnotificationNg/commit/782e230401aa1dffa064f607db053c65cfea19a0))
- add a roadmap at the top of the remote ML section ([4e65e4e](https://github.com/ZoneMinder/zmeventnotificationNg/commit/4e65e4e885f4bd7d006df276152d7f4d2b4e0c76))
- connect the remote ML sections to each other and to pyzmNg ([7bf450b](https://github.com/ZoneMinder/zmeventnotificationNg/commit/7bf450befcbb69ee866419a5e1e034d2c6304654))
- say why the models shorthand serves YOLO but not faces ([65bd34b](https://github.com/ZoneMinder/zmeventnotificationNg/commit/65bd34bb7d2281fa12b6e6cbabd7446e9f6b95a9))
- face recognition needs detector_config on the gateway ([5d2a4d2](https://github.com/ZoneMinder/zmeventnotificationNg/commit/5d2a4d270b9f6ce9741421def62037881453c6b3))

### Miscellaneous

- bump version to v7.0.29 ([953443e](https://github.com/ZoneMinder/zmeventnotificationNg/commit/953443e8e056c7f452067bd20de3771dccef4485))

## [7.0.28] - 2026-07-26

### Bug Fixes

- guard badge token comparison against undef ([8119bf8](https://github.com/ZoneMinder/zmeventnotificationNg/commit/8119bf8a346e006468d578ed096a059e0f06c1cf))

### Documentation

- update CHANGELOG for v7.0.28 ([71482b1](https://github.com/ZoneMinder/zmeventnotificationNg/commit/71482b13c12a7e8e84f4acfe9a6b6587f6ee343b))
- install from release packages, and point at [full] for training ([92c499d](https://github.com/ZoneMinder/zmeventnotificationNg/commit/92c499d63df9e80cc6d808d68ee8eea33e3209ca))
- fix remote ML install and setup across the remaining guides ([ec0aeee](https://github.com/ZoneMinder/zmeventnotificationNg/commit/ec0aeeedab84e7e2c8c013e7813a68c9467ffb66))
- restructure the remote ML guide around the two-box split ([20806c7](https://github.com/ZoneMinder/zmeventnotificationNg/commit/20806c7eb1e92965f54357f9bec0ba3eb1fa7b55))
- how to publish gateway models under the client's names ([e642f39](https://github.com/ZoneMinder/zmeventnotificationNg/commit/e642f39b353442da2dbbadbc5562ccc195c4c9ab))
- state which side owns which setting in remote mode ([b2091b3](https://github.com/ZoneMinder/zmeventnotificationNg/commit/b2091b31d0fdb58f00ce4ddb18c1fd7577ad7cdf))
- URL mode is default and implemented (gateway fetches frames) ([e8c1f0c](https://github.com/ZoneMinder/zmeventnotificationNg/commit/e8c1f0cbeaf4a1364c7a0a4e7cba5714140d4fcb))
- describe dumb remote inference gateway + local↔remote parity ([89d507e](https://github.com/ZoneMinder/zmeventnotificationNg/commit/89d507e526afd750e6eb7587d1a04263a2183c1f))

### Miscellaneous

- bump version to v7.0.28 ([43334c1](https://github.com/ZoneMinder/zmeventnotificationNg/commit/43334c1114d89392c8d1e629385879fec2a0a035))
- run e2e verbosely (-v) so test names show ([9f55fae](https://github.com/ZoneMinder/zmeventnotificationNg/commit/9f55faec961249395496541b01cd46091f77a07b))
- add 'make test-all-e2e' (both repos incl. real-model e2e) ([b4cca5c](https://github.com/ZoneMinder/zmeventnotificationNg/commit/b4cca5cbd3f560fdaa42bff2b10e35d1014d4fd0))
- add 'make test-all' to run ES + pyzm suites; document in README ([ec13f53](https://github.com/ZoneMinder/zmeventnotificationNg/commit/ec13f53b492accd0f24994293cca36c0162c48f0))

## [7.0.27] - 2026-07-23

### Bug Fixes

- supply model_names in --fakeit path (show_models KeyError) ([edb01ef](https://github.com/ZoneMinder/zmeventnotificationNg/commit/edb01efa8ce5f24a70d4a8dbfde9744ea4e5af48))

### Documentation

- update CHANGELOG for v7.0.27 ([b91a54e](https://github.com/ZoneMinder/zmeventnotificationNg/commit/b91a54e5a58f3bf370e176b7651fffbb8c632f8b))

### Miscellaneous

- --no-verify internal pushes so the gate isn't re-run per push ([c9fa1af](https://github.com/ZoneMinder/zmeventnotificationNg/commit/c9fa1af599600ba069a1b4c689d639404884ea13))
- auto-run cross-repo ES+pyzm e2e before release, abort on failure ([91a0c48](https://github.com/ZoneMinder/zmeventnotificationNg/commit/91a0c4891d58d6dc30cafba6e463cfe67422b7db))
- bump version to v7.0.27; pin pyzm>=2.4.0 ([85b4517](https://github.com/ZoneMinder/zmeventnotificationNg/commit/85b4517d8abc6415a2afbe9141860469e621c1d7))

### Refactoring

- centralize job-pipe parsing into parse_job_line + contract test ([d7bf9ce](https://github.com/ZoneMinder/zmeventnotificationNg/commit/d7bf9ce58a973a011259e77d8363fa43c9c6b810))

### Testing

- extract + cover fork state-machine decisions (P3) ([57ca9ba](https://github.com/ZoneMinder/zmeventnotificationNg/commit/57ca9bae0b1837f8c0d4a3693f5350171dc1bc51))
- local gate + real-pyzm contract test + model-require enforcement ([5c13e04](https://github.com/ZoneMinder/zmeventnotificationNg/commit/5c13e042a8ba00f5c94807527ed8296628e5ebda))
- cover config-upgrade in-place write, secrets check, detector signature ([fe1d08f](https://github.com/ZoneMinder/zmeventnotificationNg/commit/fe1d08f361200cf1c9a65eb569a13642252c3bb3))

## [7.0.26] - 2026-07-20

### Bug Fixes

- stop silent config corruption in migrate and overrides ([76e5232](https://github.com/ZoneMinder/zmeventnotificationNg/commit/76e523265215e4719d527fc33d89dfa1c1a27052))
- route URL-mode frame fetch through pyzm ZMAPI ([22bf084](https://github.com/ZoneMinder/zmeventnotificationNg/commit/22bf084cb779f271d76b16c978064aef9c2d77ad))

### Documentation

- update CHANGELOG for v7.0.26 ([921c19e](https://github.com/ZoneMinder/zmeventnotificationNg/commit/921c19e9ad668b32c3273512e112903fc4f138b5))
- unify CLAUDE.md and AGENTS.md into a single source of truth ([d037afe](https://github.com/ZoneMinder/zmeventnotificationNg/commit/d037afec34965a0a0bc6563bcd306e720b460be7))
- document full test suite and add test-first agent gate ([b625456](https://github.com/ZoneMinder/zmeventnotificationNg/commit/b625456bd98df927f34196a9ec59b3fa985edb8c))

### Features

- fetch frame image from ZM when using remote gateway URL mode ([0d696fa](https://github.com/ZoneMinder/zmeventnotificationNg/commit/0d696fa1f6dfb36d813a27cd812d02a66d7ce6a5))

### Miscellaneous

- bump version to v7.0.26 ([f28a04d](https://github.com/ZoneMinder/zmeventnotificationNg/commit/f28a04d63676d3718edbcd1063c37ab2c10bed0f))

### Refactoring

- make config_edit.py testable, fix parse_var crash ([b211e50](https://github.com/ZoneMinder/zmeventnotificationNg/commit/b211e5089534e6ddfe5a6f85ea77e8f4aa58b2b5))

### Testing

- harden test suite into a regression net ([aeda619](https://github.com/ZoneMinder/zmeventnotificationNg/commit/aeda619b67fa52b801463d6c64cbfd862a60d99c))

## [7.0.25] - 2026-07-19

### Bug Fixes

- make --debug actually emit DBG logs ([6abdfbc](https://github.com/ZoneMinder/zmeventnotificationNg/commit/6abdfbc729a213ab03e87badd99590228181df8c))

### Documentation

- update CHANGELOG for v7.0.25 ([e5d9c12](https://github.com/ZoneMinder/zmeventnotificationNg/commit/e5d9c127f3ccecd83a2bc44f1c53d3990208be36))
- make Path 2 Step 8 self-contained for ML hook setup ([9e78f88](https://github.com/ZoneMinder/zmeventnotificationNg/commit/9e78f888692691482ddac4867cb6df5b9e53dcd3))

### Miscellaneous

- bump version to v7.0.25 ([022c25a](https://github.com/ZoneMinder/zmeventnotificationNg/commit/022c25a3573e5cb01dd588643e3d7b8e81ae9d52))

## [7.0.24] - 2026-07-19

### Documentation

- update CHANGELOG for v7.0.24 ([0065ee1](https://github.com/ZoneMinder/zmeventnotificationNg/commit/0065ee1000e35f5d6ff7d678037c9ef40f102cec))

### Features

- add zm_conf_path to locate zm.conf for DB tagging ([a086a1e](https://github.com/ZoneMinder/zmeventnotificationNg/commit/a086a1ecf89593e6427435849deabbd634251103))

### Miscellaneous

- bump version to v7.0.24 ([9c75eeb](https://github.com/ZoneMinder/zmeventnotificationNg/commit/9c75eebc3fcc2636b83b178f507f85b60ef25030))

## [7.0.23] - 2026-07-14

### Bug Fixes

- carry event id in Android notification tag, stack by default ([5d815f5](https://github.com/ZoneMinder/zmeventnotificationNg/commit/5d815f53e802209434d100917d0d9995fc7424d1))

### Documentation

- update CHANGELOG for v7.0.23 ([de06c79](https://github.com/ZoneMinder/zmeventnotificationNg/commit/de06c79c077b29f5e05610f0beb013ebaaf2bf9a))

### Miscellaneous

- bump version to v7.0.23 ([ab311fb](https://github.com/ZoneMinder/zmeventnotificationNg/commit/ab311fb92bdeccee62411114f4a3bbcca9310ab1))

## [7.0.22] - 2026-06-07

### Bug Fixes

- bootstrap venv pip reliably when a system pip is present ([0bab251](https://github.com/ZoneMinder/zmeventnotificationNg/commit/0bab25179ff74650fdcbc3c3bd83c8cdd43a1f6b))

### Documentation

- update CHANGELOG for v7.0.22 ([8f2846e](https://github.com/ZoneMinder/zmeventnotificationNg/commit/8f2846e2d5707db47af7f9226d7297e7e8780a4a))

### Miscellaneous

- bump version to v7.0.22 ([bff4a39](https://github.com/ZoneMinder/zmeventnotificationNg/commit/bff4a39f43c5fef820f7cc6024fdd5c76a5fa059))

## [7.0.21] - 2026-06-03

### Documentation

- update CHANGELOG for v7.0.21 ([9ec87b6](https://github.com/ZoneMinder/zmeventnotificationNg/commit/9ec87b6abc556d77d1269c880bdee596973237df))

### Miscellaneous

- bump version to v7.0.21 ([9a920a4](https://github.com/ZoneMinder/zmeventnotificationNg/commit/9a920a44606f2a215de66072de1a8a7d323cfef5))
- install pyzm[full] on local update + verify in gate ([6a97fcb](https://github.com/ZoneMinder/zmeventnotificationNg/commit/6a97fcbc6a96e6377f7426c54b066a0eca9b2ee7))
- offer local install + validation gate after release ([404c8d8](https://github.com/ZoneMinder/zmeventnotificationNg/commit/404c8d857d849100a3a70ca1cefa2f24edde664f))
- auto-sync pyzm pin in hook/setup.py to latest PyPI ([8c6b239](https://github.com/ZoneMinder/zmeventnotificationNg/commit/8c6b23982dd4f238d207cf3e73ef7490f4084ae2))

## [7.0.20] - 2026-06-01

### Bug Fixes

- bootstrap pip into venv and document prerequisites ([88e010a](https://github.com/ZoneMinder/zmeventnotificationNg/commit/88e010a6a76dbf011bc830dbe5a392aca0b69e1e))

### Documentation

- update CHANGELOG for v7.0.20 ([25d7c81](https://github.com/ZoneMinder/zmeventnotificationNg/commit/25d7c81056b4f8bc9b1466898c8e6f9747c618a6))
- note pip3/python3-venv prerequisite for both paths ([3beda52](https://github.com/ZoneMinder/zmeventnotificationNg/commit/3beda52b2008e9c93f5a7d0b27ea8d8d9397c381))
- point repo references to ZoneMinder/zmeventnotificationNg ([3b9d381](https://github.com/ZoneMinder/zmeventnotificationNg/commit/3b9d3819da9b626767d63610f8d8601459c5823e))

### Miscellaneous

- bump version to v7.0.20 ([52aa9c2](https://github.com/ZoneMinder/zmeventnotificationNg/commit/52aa9c21b898d9d760f355864e1699b42129215c))
- finish ZoneMinder/zmeventnotificationNg rename sweep ([c480b8f](https://github.com/ZoneMinder/zmeventnotificationNg/commit/c480b8fe6a0abb9281f1972e0ea28d1506467ab3))

## [7.0.19] - 2026-05-16

### Documentation

- update CHANGELOG for v7.0.19 ([28489db](https://github.com/ZoneMinder/zmeventnotificationNg/commit/28489dbcdbf1382e2cf881ef04ad1fa9bcc864b0))
- document convert_snapshot_to_fid default flip to "no" ([2a3716c](https://github.com/ZoneMinder/zmeventnotificationNg/commit/2a3716c6b7efec4633b4d49286e77c1de4b3d479))

### Miscellaneous

- bump version to v7.0.19 ([2b4e8d5](https://github.com/ZoneMinder/zmeventnotificationNg/commit/2b4e8d56a736fcaaaeac1bdb68b1eaad90bbe5e4))
- verbump ([a32cd8a](https://github.com/ZoneMinder/zmeventnotificationNg/commit/a32cd8af5548119090c89d7d0dfbf7f5a5fb522a))

## [7.0.18] - 2026-05-12

### Bug Fixes

- patch venv shebang and fix tuple assignment for user key ([7da1057](https://github.com/ZoneMinder/zmeventnotificationNg/commit/7da1057b3a776a26ab7fde3984e0f6c69b0931c6))

### Documentation

- update CHANGELOG for v7.0.18 ([f9d4fc4](https://github.com/ZoneMinder/zmeventnotificationNg/commit/f9d4fc4db64cb78863fa3e68b1fa0ea13894a52d))
- update RTD title to zmesNg Event Notification Server Documentation ([b00464d](https://github.com/ZoneMinder/zmeventnotificationNg/commit/b00464d135d20dfe0dac25c5ecc87ee66eccfc62))

### Features

- log resolved file path on startup via pyzm get_log_file() ([f43a88e](https://github.com/ZoneMinder/zmeventnotificationNg/commit/f43a88e0e6f303486eb7adb4e34290aa9ff9dece))

## [7.0.17] - 2026-04-08

### Bug Fixes

- we don't need resize ([d99fa70](https://github.com/ZoneMinder/zmeventnotificationNg/commit/d99fa70b1d2a291442d95eb3ad40dae94179b94d))

### Documentation

- update CHANGELOG for v7.0.17 ([a34b290](https://github.com/ZoneMinder/zmeventnotificationNg/commit/a34b2901cc809880097e0dbf0a84a025e7bf520c))
- rename project to zmeventnotificationNg / pyzmNg across all user-facing docs ([fa50785](https://github.com/ZoneMinder/zmeventnotificationNg/commit/fa50785b393acc4bcc4bb5e535388bdc7dbc27dc))

### Miscellaneous

- ver bump ([1624a69](https://github.com/ZoneMinder/zmeventnotificationNg/commit/1624a697b0db279da073565e51edb4c1982bce20))
- ver bump ([647370d](https://github.com/ZoneMinder/zmeventnotificationNg/commit/647370d4ee37e9c81a4c766a51785a8dcd6b9644))

## [7.0.16] - 2026-03-17

### Bug Fixes

- use fid=alarm in push picture URL when detection has no match ([694c993](https://github.com/ZoneMinder/zmeventnotificationNg/commit/694c993777178e180c37343aaf3c6a881a4e5b3c))

### Documentation

- update CHANGELOG for v7.0.16 ([f3b4b28](https://github.com/ZoneMinder/zmeventnotificationNg/commit/f3b4b28406eefeed277097b1e491422741cc4a7e))
- update CHANGELOG for v7.0.16 ([36c0a37](https://github.com/ZoneMinder/zmeventnotificationNg/commit/36c0a3775dad1081d32d34abb131611a9e9cae04))

### Features

- add push.send_push_on_no_match for direct mode push on detection failure ([65ea0dd](https://github.com/ZoneMinder/zmeventnotificationNg/commit/65ea0ddff94dcea0261063927cb123625fe3f1a4))

### Miscellaneous

- bump version to v7.0.16 ([dd7efbb](https://github.com/ZoneMinder/zmeventnotificationNg/commit/dd7efbb2b9376e7bc9441bc070be5ef38738599e))
- default replace_push_messages to yes in ES example config ([5dd0b6a](https://github.com/ZoneMinder/zmeventnotificationNg/commit/5dd0b6a40ec7d6a42269258cff7ceb8230fc5351))

## [7.0.15] - 2026-03-15

### Documentation

- update CHANGELOG for v7.0.15 ([cb2d8dd](https://github.com/ZoneMinder/zmeventnotificationNg/commit/cb2d8dd30fd2258c4c981b04728b7b1ccf773964))
- restructure config guide for clarity ([347b090](https://github.com/ZoneMinder/zmeventnotificationNg/commit/347b090cecac2328b530cfc5a6b1baaf9c51d87c))
- add push table to Complete Hook Config Reference ([459b35d](https://github.com/ZoneMinder/zmeventnotificationNg/commit/459b35dd5b16547b4dfbc4afca772e25c6619e49))
- add complete ES config reference and push config table ([5b90029](https://github.com/ZoneMinder/zmeventnotificationNg/commit/5b900296a272c1a2e1886e572d7fbf5b7d7ff9a9))

### Features

- add --override/-O CLI flag to zm_detect.py ([238570d](https://github.com/ZoneMinder/zmeventnotificationNg/commit/238570d49b1dd8ecd03c7883066c4fab610d7d17))
- update send_push cloud function for zmNinjaNG ([0255db6](https://github.com/ZoneMinder/zmeventnotificationNg/commit/0255db6410da36a06f0d966344964375b7ba15bd))

### Miscellaneous

- bump version to v7.0.15 ([da34a7a](https://github.com/ZoneMinder/zmeventnotificationNg/commit/da34a7a643ada7d53bb35ac30145f7b6e0b872c7))
- verbump ([0b2ffb1](https://github.com/ZoneMinder/zmeventnotificationNg/commit/0b2ffb1e0d9251bcfd90d4111ec696e818455d90))
- added separator between detection and motion ([57d9368](https://github.com/ZoneMinder/zmeventnotificationNg/commit/57d93687fd166bf320a6d0137cada7add5f3674e))

## [7.0.14] - 2026-03-10

### Bug Fixes

- handle missing frame match prefix in pushover and ftp plugins ([9476153](https://github.com/ZoneMinder/zmeventnotificationNg/commit/9476153a1080d768eefb1f8e4991c14ae77f7e93))
- move max_detection_size, match_past_detections to ml_sequence.general ([2c4c280](https://github.com/ZoneMinder/zmeventnotificationNg/commit/2c4c280b8e20d16c3d6e2f2ed5c6c1527ba1d611))
- register ml_gateway_mode and ml_timeout in common_params ([6606e8d](https://github.com/ZoneMinder/zmeventnotificationNg/commit/6606e8d1bfb2936bb1b728f1707b5cd2dbbf112e))
- inject monitor_id and image_path into ml_options ([dfb23d2](https://github.com/ZoneMinder/zmeventnotificationNg/commit/dfb23d28eb43381bef6c0abb4df74506de395a26))
- cache zm.event() call, remove private detector._gateway access ([d4d0b5c](https://github.com/ZoneMinder/zmeventnotificationNg/commit/d4d0b5caff1ab863e794946686dfc4d103450cd3))
- honor allow_self_signed in animation, guard ZeroDivisionError ([53bb1b0](https://github.com/ZoneMinder/zmeventnotificationNg/commit/53bb1b03ed45ebab7eb186cddb7dcf1a5b39061e))
- exit with error code 1 on config parse failure ([56e3a5e](https://github.com/ZoneMinder/zmeventnotificationNg/commit/56e3a5e82af036916b5240ef1b064731299529cc))
- pass through pattern and ignore_pattern in import_zm_zones ([ce59da3](https://github.com/ZoneMinder/zmeventnotificationNg/commit/ce59da34b7b99bf7a6d8fe9071d17bda1679f8da))

### Documentation

- update CHANGELOG for v7.0.14 ([319387b](https://github.com/ZoneMinder/zmeventnotificationNg/commit/319387bc7b989d3eb27994ca6cbae5654cac0a24))
- add implementation plan for show_frame_match_type ([57ef67a](https://github.com/ZoneMinder/zmeventnotificationNg/commit/57ef67a38161c51fd4ad5a4135d4cb607c57be6d))
- add keep_frame_match_type removal to breaking changes ([cb91c16](https://github.com/ZoneMinder/zmeventnotificationNg/commit/cb91c16ad029152e9b39368891aec611020afdea))
- update config reference for show_frame_match_type, remove keep_frame_match_type ([90ecee9](https://github.com/ZoneMinder/zmeventnotificationNg/commit/90ecee97f05510713f6ff5f55f2f22d16184f636))
- rename zmNg/zmNinja to zmNinjaNG across all references ([e890afc](https://github.com/ZoneMinder/zmeventnotificationNg/commit/e890afce9158d61dbe050b83063411a167e1fcf9))
- fix RST formatting — promote config reference, fix nested markup ([b6c905f](https://github.com/ZoneMinder/zmeventnotificationNg/commit/b6c905f923971952c9532bd03f379074df912704))
- add complete config reference table, document breaking changes ([16a7f4f](https://github.com/ZoneMinder/zmeventnotificationNg/commit/16a7f4f4bd214656d13ec5ac2ac896f92d23bf67))
- fix frame_strategy placement, clarify ml_sequence.general keys ([3e5697f](https://github.com/ZoneMinder/zmeventnotificationNg/commit/3e5697fd14d233073ef392472440c6bf069ff042))
- add AGENTS.md with plan file hygiene instructions ([a3c6644](https://github.com/ZoneMinder/zmeventnotificationNg/commit/a3c6644cc25780fa765fc674081db32fe588fb59))
- update remote detection docs for thin server refactor ([b8f8b0b](https://github.com/ZoneMinder/zmeventnotificationNg/commit/b8f8b0bc5b966fa90bdd7180e48de6fd162cc654))
- fix push_config ref label so it renders as a clickable link ([3ce03c7](https://github.com/ZoneMinder/zmeventnotificationNg/commit/3ce03c723deb202a5f974dfc6b0040860205eb3a))
- clarify Path 1 vs Path 2 notification capabilities across all docs ([3ac2818](https://github.com/ZoneMinder/zmeventnotificationNg/commit/3ac2818b60d2f29314d7cce5172d3f6207cba29e))

### Features

- add include_profile_in_push config flag ([681459c](https://github.com/ZoneMinder/zmeventnotificationNg/commit/681459cfab3352bdb599b9efb2f7167a20d17c6d))
- add profile to visible push notification display ([a579000](https://github.com/ZoneMinder/zmeventnotificationNg/commit/a57900017a0f0f02e208a542a679b1bfc3d83592))
- include profile in direct-mode FCM push payload ([72a4da3](https://github.com/ZoneMinder/zmeventnotificationNg/commit/72a4da3a2c9fe64832197d31f4a2b9ccf48cea23))
- include profile in FCM push data payload ([edfd896](https://github.com/ZoneMinder/zmeventnotificationNg/commit/edfd896d2752190cf43c6b972a861b311742d388))
- parse and store profile in token registration ([4dbdca6](https://github.com/ZoneMinder/zmeventnotificationNg/commit/4dbdca6803c7715102d4490d20c2525af85342f3))
- auto-remove keep_frame_match_type during config upgrade ([48b7983](https://github.com/ZoneMinder/zmeventnotificationNg/commit/48b798310008162ed70672d483cdacb067e04180))
- add show_frame_match_type config to control [a]/[s]/[x] prefix ([2b18e0c](https://github.com/ZoneMinder/zmeventnotificationNg/commit/2b18e0cc5c67637535806f66f2b638800b08ad16))

### Miscellaneous

- ver bump ([76bc545](https://github.com/ZoneMinder/zmeventnotificationNg/commit/76bc5451b108b8fa7f71bd3e1f838e01881d521c))
- add docs/plans/ to .gitignore ([619aadc](https://github.com/ZoneMinder/zmeventnotificationNg/commit/619aadcb7c31c2da77b5f94ab366ed10935458d2))
- ver bump ([f640add](https://github.com/ZoneMinder/zmeventnotificationNg/commit/f640add12e2edd9c0f060d74cfab2e2f7adcc66d))
- remove unused deps (imageio, pygifsicle, future) from setup.py ([1484e09](https://github.com/ZoneMinder/zmeventnotificationNg/commit/1484e098230d06db552aaf18715cd28902b462d3))
- ver bump ([de84ce7](https://github.com/ZoneMinder/zmeventnotificationNg/commit/de84ce71fed27881578ebd8cda4ddc94030b3494))
- remove dead code from hook helpers ([b02ae11](https://github.com/ZoneMinder/zmeventnotificationNg/commit/b02ae1155d2055ef0fdba108f1f78852297ebf67))

### Refactoring

- remove keep_frame_match_type — replaced by hook-side show_frame_match_type ([263b3d2](https://github.com/ZoneMinder/zmeventnotificationNg/commit/263b3d2182e0ea4bec086a445a3fb91913ce07c9))
- use frame_id from detection JSON in buildPictureUrl ([c749631](https://github.com/ZoneMinder/zmeventnotificationNg/commit/c749631fc111844808c9745fb02d0cd1cbfa0385))
- config simplicity — fix key placement, remove dead code, add validation ([99bcd99](https://github.com/ZoneMinder/zmeventnotificationNg/commit/99bcd99b330e6316fc947909de6570079a381dbf))

### Testing

- config flow tests for monitor overrides, remote, and monitor_id injection ([a6d0cfc](https://github.com/ZoneMinder/zmeventnotificationNg/commit/a6d0cfcee827688c08b087d55ee8d334ce69bd13))

## [7.0.12] - 2026-03-06

### Bug Fixes

- feat: auto-update managed FCM defaults during install in [#22](https://github.com/ZoneMinder/zmeventnotificationNg/pull/22) ([0c8c889](https://github.com/ZoneMinder/zmeventnotificationNg/commit/0c8c889e1a402c4be270f40c8b691afc2d9d6a50))
- read hook version from VERSION file instead of installed package ([9767d62](https://github.com/ZoneMinder/zmeventnotificationNg/commit/9767d6248fcea13b56845ffd6936c370df8934cd))
- generic invalid token detection for FCM proxy responses ([a4b4c13](https://github.com/ZoneMinder/zmeventnotificationNg/commit/a4b4c135f33b0b392a01a8ead7062b337fc33516))
- clean up NotRegistered tokens from FCM proxy response ([be58ae2](https://github.com/ZoneMinder/zmeventnotificationNg/commit/be58ae29ae732a9af71f5587b8516d7b1608d1d7))
- include push module in setup.py py_modules ([03a50a6](https://github.com/ZoneMinder/zmeventnotificationNg/commit/03a50a6ba90e6bfe5c358dba9d4e67ab5b18c198))
- log FCM payload at debug level 1 for visibility in logfile ([d7e7f51](https://github.com/ZoneMinder/zmeventnotificationNg/commit/d7e7f51acbcd1dd659b8c7efcfbbe9524f2355c4))

### Documentation

- update CHANGELOG for v7.0.12 ([d790632](https://github.com/ZoneMinder/zmeventnotificationNg/commit/d7906321a571720767aeeb64f378b8411db6bab3))
- add manual push notification testing instructions ([a076f74](https://github.com/ZoneMinder/zmeventnotificationNg/commit/a076f7479dc667652416da113af6beeb7d5a2c5b))
- add note about desktop polling in Direct mode ([70f9a12](https://github.com/ZoneMinder/zmeventnotificationNg/commit/70f9a12509189de11cfd9758b67724c31147414a))
- update Path 1 references to reflect push notification support ([7daceb0](https://github.com/ZoneMinder/zmeventnotificationNg/commit/7daceb079802564379b79283fc5f9dd51058e633))
- add setup steps for push config with secrets and key instructions ([5a16c56](https://github.com/ZoneMinder/zmeventnotificationNg/commit/5a16c5621d94ddd653d5f27323d71dcfc8ee61c6))
- document push notification support in Path 1 and push config section ([c7d7ae2](https://github.com/ZoneMinder/zmeventnotificationNg/commit/c7d7ae2c0e8a591cacd21721d30f1f8ed9a3759d))

### Features

- warn when push include_picture is set but picture_url is missing ([4dbecf8](https://github.com/ZoneMinder/zmeventnotificationNg/commit/4dbecf81c70dd2ee5b26a976553e6bd964da3600))
- include picture URL in push notification payload ([c0918cc](https://github.com/ZoneMinder/zmeventnotificationNg/commit/c0918cc3249b71b8d090f7e35091b5c80df4e023))
- ship managed FCM key and URL as defaults in push config ([6bc1f8f](https://github.com/ZoneMinder/zmeventnotificationNg/commit/6bc1f8f6b2b79e891e3162c166b3c64c8037160c))
- add direct FCM push notifications to zm_detect ([ca13f62](https://github.com/ZoneMinder/zmeventnotificationNg/commit/ca13f6228d57424c765f03ade05cd0bd27b74ba9))
- pass managed_defaults.yml during ES config upgrade ([f5bddc5](https://github.com/ZoneMinder/zmeventnotificationNg/commit/f5bddc583fee2e85b90236d3315e5ce719e16c1e))
- add --managed-defaults flag to config_upgrade_yaml.py ([ccab79c](https://github.com/ZoneMinder/zmeventnotificationNg/commit/ccab79cf48dceb17f3c1424f35f072d2ec5214e3))

### Miscellaneous

- bump ES to 7.0.12, require pyzm >= 2.3.0 ([72f60c8](https://github.com/ZoneMinder/zmeventnotificationNg/commit/72f60c8ba643342bbcd2b5c418274ba047dae17a))
- add managed_defaults.yml with old FCM key/URL defaults ([8c02fc8](https://github.com/ZoneMinder/zmeventnotificationNg/commit/8c02fc89f9ee9e3290ad96e9fa0bb8b9ef65ddc1))
- update FCM defaults to zmng-b7af6 cloud function ([e11324b](https://github.com/ZoneMinder/zmeventnotificationNg/commit/e11324b2ad63bc729e080ff8c6551aeaa10f769f))

### Refactoring

- use picture_url template for push image instead of hardcoding ([f1bb55d](https://github.com/ZoneMinder/zmeventnotificationNg/commit/f1bb55da753e166508fb0c8c04e96a2fc399b15f))
- unified managed defaults for ES and hook configs ([6b64dbd](https://github.com/ZoneMinder/zmeventnotificationNg/commit/6b64dbd96738197eadbbbe4653bd2a7d0256ec52))
- remove redundant keys from objectconfig.yml ([009b1a2](https://github.com/ZoneMinder/zmeventnotificationNg/commit/009b1a257fa2ea6a2029ad64386185d230a3ac38))
- remove deprecated FCM legacy API, add monitorName/cause to push data ([4756a26](https://github.com/ZoneMinder/zmeventnotificationNg/commit/4756a26cd0ad0087a7b731dc0b91b26f2a9bda1a))

### Testing

- add tests for managed defaults config upgrade ([71d15b1](https://github.com/ZoneMinder/zmeventnotificationNg/commit/71d15b17727601c9c5b40a1660490a352cc5456d))

## [7.0.11] - 2026-03-02

### Bug Fixes

- case-insensitive secret token lookup in _resolve_secret ([f526979](https://github.com/ZoneMinder/zmeventnotificationNg/commit/f526979c2c8b9f6a59273c607750894fb2b0462f))
- ensure cv2.polylines receives int32 coordinates ([a35358c](https://github.com/ZoneMinder/zmeventnotificationNg/commit/a35358cc886dcd6e064356452a27f306a538aa27))
- parse float zone coordinates in objectconfig.yml ([3dc483e](https://github.com/ZoneMinder/zmeventnotificationNg/commit/3dc483e0e56b97ca83e27551a06019e563655e61))

### Documentation

- update CHANGELOG for v7.0.11 ([2a13157](https://github.com/ZoneMinder/zmeventnotificationNg/commit/2a131570ca0486a80f3d4f00fe71f5d1e82952e0))
- fix ([e190179](https://github.com/ZoneMinder/zmeventnotificationNg/commit/e19017934f18726ede3b32ecae6106e879a9e515))
- document recursive and case-insensitive secret resolution ([7b46539](https://github.com/ZoneMinder/zmeventnotificationNg/commit/7b46539ed908069d9b44170a17bda1718210f65e))

### Miscellaneous

- bump version to v7.0.11 ([c398d1b](https://github.com/ZoneMinder/zmeventnotificationNg/commit/c398d1b2f24ddfc724b3ac28734fad230be7113e))

### Refactoring

- use Event.save_objdetect() from pyzm for image writing ([7cc665d](https://github.com/ZoneMinder/zmeventnotificationNg/commit/7cc665ddd05ad5728fa2d986fa1f3f64439d09fc))
- replace _draw_bbox with result.annotate() from pyzm ([6575f19](https://github.com/ZoneMinder/zmeventnotificationNg/commit/6575f190e2d2bb68889b90d75ed244defbc86ae9))
- recursive secret resolution in process_config ([8b0f9e9](https://github.com/ZoneMinder/zmeventnotificationNg/commit/8b0f9e91312ff332cf1c935cf9880c19cf7fc861))
- use pyzm ZMClient for zone import instead of raw urllib ([8d83425](https://github.com/ZoneMinder/zmeventnotificationNg/commit/8d834258da3d371680cfb59bdaa1efb953419da6))

## [7.0.10] - 2026-03-01

### Documentation

- update CHANGELOG for v7.0.10 ([81adc64](https://github.com/ZoneMinder/zmeventnotificationNg/commit/81adc64693718acb7a59ca566834760dbe2b6bea))

### Miscellaneous

- bump version to v7.0.10 ([114c50e](https://github.com/ZoneMinder/zmeventnotificationNg/commit/114c50e9505f70c89175905f29243433530336a4))
- pyzm ver bump ([07b4ca7](https://github.com/ZoneMinder/zmeventnotificationNg/commit/07b4ca7626ea185e6a00063cb1127d5804a217eb))

## [7.0.9] - 2026-02-23

### Documentation

- update CHANGELOG for v7.0.9 ([9d27e2e](https://github.com/ZoneMinder/zmeventnotificationNg/commit/9d27e2e308ca69a71f80ffb5b73567113d093593))

### Fix

- Update README.md broken install link ([826fea3](https://github.com/ZoneMinder/zmeventnotificationNg/commit/826fea3b312e2c50522f00c4bbe7f3431cc5aa4e))

### Miscellaneous

- bump version to v7.0.9 ([df46ae4](https://github.com/ZoneMinder/zmeventnotificationNg/commit/df46ae4d46f605115ce3389a14de850a73c67d30))
- pyzm ver bump ([4d7bc7b](https://github.com/ZoneMinder/zmeventnotificationNg/commit/4d7bc7bd9df92c50485098c025e1707b91231c27))

## [7.0.8] - 2026-02-22

### Bug Fixes

- log objdetect image write path ([f2c5633](https://github.com/ZoneMinder/zmeventnotificationNg/commit/f2c5633f0895c2e8501a29e39af218e6073b4559))

### Documentation

- update CHANGELOG for v7.0.8 ([5250d7d](https://github.com/ZoneMinder/zmeventnotificationNg/commit/5250d7d04a821f3309a3407f1f85872b3f4425c7))

### Miscellaneous

- bump version to v7.0.8 ([88a29ce](https://github.com/ZoneMinder/zmeventnotificationNg/commit/88a29ce659fe5f35c58fa30bbe8d62cb16f2c038))
- pyzm ver bump ([6927139](https://github.com/ZoneMinder/zmeventnotificationNg/commit/692713950229fc925eaa20e0177716f939a0ffdc))
- pyzm ver bump ([b19db27](https://github.com/ZoneMinder/zmeventnotificationNg/commit/b19db27696924fe664b91b9fe40052658e64ea46))

## [7.0.7] - 2026-02-22

### Bug Fixes

- inline pyzm.helpers.utils functions removed in pyzm v2 ([4665014](https://github.com/ZoneMinder/zmeventnotificationNg/commit/4665014031607f108b2ef41fb1acbc824ae533e2))
- stop using PY_SUDO for system package installs and broaden ensure_venv scope ([bc928c8](https://github.com/ZoneMinder/zmeventnotificationNg/commit/bc928c8bba28b2165a069b7b8f7a5d2fb272938f))
- only show pyzm extras message when pyzm was freshly installed ([c2d9979](https://github.com/ZoneMinder/zmeventnotificationNg/commit/c2d99797b005ec6920e3cc77d36ba389ba759848))

### Documentation

- update CHANGELOG for v7.0.7 ([12303a5](https://github.com/ZoneMinder/zmeventnotificationNg/commit/12303a527d2643b0eff5066c643d4d9db35e061d))
- expand face recognition install with BLAS and reinstall steps ([067f267](https://github.com/ZoneMinder/zmeventnotificationNg/commit/067f267a4b044d00f4e77879e6768ca536473baa))
- remove the test count and fix gramar ([c89d7ab](https://github.com/ZoneMinder/zmeventnotificationNg/commit/c89d7abb4698ff3597d7398d17dc9953bb4c0114))

### Miscellaneous

- bump version to v7.0.7 ([79833b5](https://github.com/ZoneMinder/zmeventnotificationNg/commit/79833b52b0a759399ed1acee7ad371203f16a0ae))
- ver bump ([0d4a94c](https://github.com/ZoneMinder/zmeventnotificationNg/commit/0d4a94c60a637ddad58d58b94eee99cc3955a749))
- ver bump ([b3dfb02](https://github.com/ZoneMinder/zmeventnotificationNg/commit/b3dfb02e3e07ffdea1d44f71900982cb2747e2cb))

## [7.0.6] - 2026-02-20

### Documentation

- update CHANGELOG for v7.0.6 ([d647693](https://github.com/ZoneMinder/zmeventnotificationNg/commit/d647693cd52127b47ef7d1a48df1a5f1712b8184))
- fix inline code quoting for mlapi and pyzm.serve in breaking.rst ([55eaf84](https://github.com/ZoneMinder/zmeventnotificationNg/commit/55eaf843932590b69fa3eb3f2827b7b2f0ae503a))
- fix sidebar/note formatting in principles.rst section 3.2.1 ([e249c05](https://github.com/ZoneMinder/zmeventnotificationNg/commit/e249c05c8e70ca0082382e1e40325bb74e47eaf2))

### Miscellaneous

- bump version to v7.0.6 ([adc4564](https://github.com/ZoneMinder/zmeventnotificationNg/commit/adc4564dbe6f6b571091f23209c9aa3a5a0ae677))
- ver bump for pyzm ([babbe4a](https://github.com/ZoneMinder/zmeventnotificationNg/commit/babbe4ab9d140cf0002bafd92fad062d7d4d6c7d))

## [7.0.5] - 2026-02-19

### Documentation

- update CHANGELOG for v7.0.5 ([6f375d9](https://github.com/ZoneMinder/zmeventnotificationNg/commit/6f375d9f65410bb8276da5a06ca63814771d9f73))
- added documentation notes and pyzm reliance ([49dd557](https://github.com/ZoneMinder/zmeventnotificationNg/commit/49dd5575447882d2444a29abe1a417967f5d0f74))
- comprehensive RTD documentation audit and fixes ([ea81fe1](https://github.com/ZoneMinder/zmeventnotificationNg/commit/ea81fe1b0f742296eb3528860234a306258b67c3))

### Miscellaneous

- bump version to v7.0.5 ([e07aa97](https://github.com/ZoneMinder/zmeventnotificationNg/commit/e07aa9785dcbd70a7226601f72e30fb31c30ebea))
- pyzm bump ([98da324](https://github.com/ZoneMinder/zmeventnotificationNg/commit/98da32425fe28412a17bd9a4d1f4b843e3591b51))

## [7.0.4] - 2026-02-18

### Bug Fixes

- broken --venv-path argument parsing ([a44915b](https://github.com/ZoneMinder/zmeventnotificationNg/commit/a44915b5797f047037632f4c27659cfb212e559d))

### Documentation

- update CHANGELOG for v7.0.4 ([5a4b6db](https://github.com/ZoneMinder/zmeventnotificationNg/commit/5a4b6dbc2644f70eeff9f8dc483621497239420a))
- fix objectconfig gateway mode default, comment out auth keys ([c8cea48](https://github.com/ZoneMinder/zmeventnotificationNg/commit/c8cea484188781bfe9b204908dcc479744cd66ca))
- update CHANGELOG for v7.0.4 ([bb0a012](https://github.com/ZoneMinder/zmeventnotificationNg/commit/bb0a01288e55c23349ae19afbf3ef8469f741cbb))
- add BirdNET audio section to objectconfig and hooks guide ([c9c655e](https://github.com/ZoneMinder/zmeventnotificationNg/commit/c9c655e0df5e395f506debfa5d479de288ad38c8))
- add BirdNET audio detection to hooks documentation ([55d4bf0](https://github.com/ZoneMinder/zmeventnotificationNg/commit/55d4bf0e3e4ecf8c81fe1fd56ee8eb2b6bc242ef))
- add zmES7+ logo to README and RTD docs ([a416f7d](https://github.com/ZoneMinder/zmeventnotificationNg/commit/a416f7ddbc553abe14d8874b36ed679b2bf62f1a))
- point zmNg sidebar and doc links to RTD ([2fea09d](https://github.com/ZoneMinder/zmeventnotificationNg/commit/2fea09d77f9fa94c1e2af68b95886f915bbffa0c))

### Features

- add --install-birdnet flag for BirdNET audio detection ([abca135](https://github.com/ZoneMinder/zmeventnotificationNg/commit/abca1356439729cce6ffa20eca1324a7a416b224))
- default zm_detect.py config to /etc/zm/objectconfig.yml ([00e4fca](https://github.com/ZoneMinder/zmeventnotificationNg/commit/00e4fca394fd860c2ea1e4d821dbe578b0f59980))
- use shared venv instead of --break-system-packages ([dce5934](https://github.com/ZoneMinder/zmeventnotificationNg/commit/dce593482463ace5cff5456f025a0c8534d81d2b))

### Miscellaneous

- bump version to v7.0.4 ([e07bb9c](https://github.com/ZoneMinder/zmeventnotificationNg/commit/e07bb9cfbeade2df243ebcf3dd41e681f24df3e0))
- bump version to 7.0.4 ([8524214](https://github.com/ZoneMinder/zmeventnotificationNg/commit/85242149ada8c0ad0df300da4e6244b66fd6dc40))
- bump pyzm dependency to >=2.1.0 ([6c0a459](https://github.com/ZoneMinder/zmeventnotificationNg/commit/6c0a459c10da2fefbfeca3553bf8b1f0fa9cf07f))

### Refactoring

- use pyzm v2 OOP methods in zm_detect ([f9ce160](https://github.com/ZoneMinder/zmeventnotificationNg/commit/f9ce160ce7c60c31f0d8293ae062f98fed5068a8))

## [7.0.3] - 2026-02-15

### Bug Fixes

- sync hook __version__ with VERSION file ([9880c5e](https://github.com/ZoneMinder/zmeventnotificationNg/commit/9880c5e0306988ef3f23df944ee84272c6a030f0))

### Documentation

- update CHANGELOG for v7.0.3 ([ffcd4ab](https://github.com/ZoneMinder/zmeventnotificationNg/commit/ffcd4ab0f23300dcae11bb918c07e17d9bf5436e))
- update pyzm.serve examples from yolov4 to yolo11s ([c2f7c4c](https://github.com/ZoneMinder/zmeventnotificationNg/commit/c2f7c4cbb6c5ee5352f33f43310244ac86d6b2ed))

### Miscellaneous

- bump version to v7.0.3 ([a749a4a](https://github.com/ZoneMinder/zmeventnotificationNg/commit/a749a4a5e1243d9a145491cba4a81829f3adb106))

## [7.0.2] - 2026-02-15

### Bug Fixes

- fix sed regex not matching indented FALLBACK_VERSION line ([551a94f](https://github.com/ZoneMinder/zmeventnotificationNg/commit/551a94f10535a1654ffaac0eb8aa1b812630535d))

### Documentation

- update CHANGELOG for v7.0.2 ([6abf272](https://github.com/ZoneMinder/zmeventnotificationNg/commit/6abf2728a15f7c222d9d5e6f0fae782d439f147d))
- update all references from YOLOv26 default to YOLOv11 ONNX default ([b5a459d](https://github.com/ZoneMinder/zmeventnotificationNg/commit/b5a459d76a1b01803c6c1949203adecf5c91316e))
- add --pyzm-debug to EventStartCommand examples ([693acc0](https://github.com/ZoneMinder/zmeventnotificationNg/commit/693acc0f7e351f86fc9afe192198433f46cc91d0))

### Miscellaneous

- bump version to v7.0.2 ([9310d87](https://github.com/ZoneMinder/zmeventnotificationNg/commit/9310d877b92f46af0faf0cbd2460ff295904197f))

### Refactoring

- consolidate YOLO ONNX into single entry with yolo11 default ([1abdc62](https://github.com/ZoneMinder/zmeventnotificationNg/commit/1abdc6285b0e0190b57e90971d597007a4cec348))
- migrate all scripts from ZMLog to setup_zm_logging ([68d37c7](https://github.com/ZoneMinder/zmeventnotificationNg/commit/68d37c72fecf93eb3e3b8d12dae4d4a6f0aeccc1))

## [7.0.1] - 2026-02-15

### Bug Fixes

- add GitHub Release step to make_release.sh, pin --repo to pliablepixels fork ([adeca59](https://github.com/ZoneMinder/zmeventnotificationNg/commit/adeca59dbd7ca8f6b8e46c0acf3e9d7af83008d1))

### Documentation

- update CHANGELOG for v7.0.1 ([e6f50f5](https://github.com/ZoneMinder/zmeventnotificationNg/commit/e6f50f5fbb68eba9509f1622406dd672ff1cb3d0))

### Features

- add version bump option when tag already exists ([d6ecb51](https://github.com/ZoneMinder/zmeventnotificationNg/commit/d6ecb5160938f03c5b850924a39d22fe40ec495d))
- add ignore_pattern zone support and first_new frame strategy ([a2fcc11](https://github.com/ZoneMinder/zmeventnotificationNg/commit/a2fcc11112ba3f740401e039cc3fae2d310e4ff8))
- migrate zm_detect and helpers to pyzm.log.setup_zm_logging ([e38c801](https://github.com/ZoneMinder/zmeventnotificationNg/commit/e38c801536aad504b1c0f65243b4670cb5aebeed))

### Miscellaneous

- bump version to v7.0.1 ([0d54762](https://github.com/ZoneMinder/zmeventnotificationNg/commit/0d54762db7ce31996768bec9032655a6addcc574))

## [7.0.0] - 2026-02-14

### Bug Fixes

- guard against undef values in active_connections iterations ([5ca77e2](https://github.com/ZoneMinder/zmeventnotificationNg/commit/5ca77e293812cf16fa5aa76ba5598e5624e30c86))
- deep-merge monitor overrides into global config instead of replacing ([3bcd64d](https://github.com/ZoneMinder/zmeventnotificationNg/commit/3bcd64dce3f478c72337f6f500a5bae243dee2e3))
- install.sh Path 1 flow — skip ES config prompt and show correct final message ([1077c53](https://github.com/ZoneMinder/zmeventnotificationNg/commit/1077c538b6805a0e5e09d9217c5d8af1a608f378))
- use requirements file for RTD python dependencies ([8884ef4](https://github.com/ZoneMinder/zmeventnotificationNg/commit/8884ef488b50a64d0c2d92204a7948dcec2f7d60))
- fix Sphinx conf.py for RTD build compatibility ([8cfd6b1](https://github.com/ZoneMinder/zmeventnotificationNg/commit/8cfd6b1d6d14b6ba3faafe2056aca4fdf2291991))
- update test stubs for pyzm v2 imports ([d93a840](https://github.com/ZoneMinder/zmeventnotificationNg/commit/d93a84090fb51491fa068e6b974ed2d387b6c13a))
- use public API methods instead of private/raw calls in zm_detect ([6e5cfec](https://github.com/ZoneMinder/zmeventnotificationNg/commit/6e5cfecc4ce38b295ef52934933b37fdeb4dea7d))
- use hash ref access for secrets in getZmUserId ([9685f38](https://github.com/ZoneMinder/zmeventnotificationNg/commit/9685f3808bdd2b5e255a195cdcd5f74b0240eb0d))
- handle zm_detect JSON format in _tag_detected_objects ([1b5b90a](https://github.com/ZoneMinder/zmeventnotificationNg/commit/1b5b90af50ddfdb56ef731d42640f851c5fe4e1f))
- strip surrounding quotes in ES/secrets INI-to-YAML migration ([44d751f](https://github.com/ZoneMinder/zmeventnotificationNg/commit/44d751ff822e63284cf62efb56cc3c1ae228d234))
- substitute /etc/zm paths in config files when TARGET_CONFIG differs ([f856d38](https://github.com/ZoneMinder/zmeventnotificationNg/commit/f856d38b61aae25ddd9494a66b767d26c8215b00))
- auto-substitute all hardcoded paths in hook scripts ([7c0fd70](https://github.com/ZoneMinder/zmeventnotificationNg/commit/7c0fd706041824c31600161d541b7a8558aacf5a))
- auto-substitute config path in zm_event_start.sh ([809b35c](https://github.com/ZoneMinder/zmeventnotificationNg/commit/809b35c33a55a5a1cd72fc093e79d41b7d478dfc))
- strip whitespace from stream/eventid to handle non-breaking spaces ([52aac3d](https://github.com/ZoneMinder/zmeventnotificationNg/commit/52aac3da9b4a7b9c17031677c101c114e48b7151))
- fix INI-to-YAML migration losing keys, chained vars, and types ([f2e3707](https://github.com/ZoneMinder/zmeventnotificationNg/commit/f2e3707a2de9cec2d4eab6960ae4cb6f7d87a85c))
- add bind mount fallback for Perl module installs too ([e5364b9](https://github.com/ZoneMinder/zmeventnotificationNg/commit/e5364b974a7828b69c63e59a4670964010bba4d3))
- fall back to in-place copy when install fails on bind mounts ([819e3c6](https://github.com/ZoneMinder/zmeventnotificationNg/commit/819e3c698228eed10511940fc737f7ff8c2d7d01))
- split OpenCV checks for yolov26 vs yolov4 in doctor ([4fd55ca](https://github.com/ZoneMinder/zmeventnotificationNg/commit/4fd55cafb941559719bb9daaa024e718dd136082))
- parse ml_sequence under correct YAML path in doctor checks ([e692e9e](https://github.com/ZoneMinder/zmeventnotificationNg/commit/e692e9e3d6813cd83f725b3f36bddbe620e6e664))
- update minimum OpenCV version to 4.13+ for ONNX YOLOv26 models ([549eeac](https://github.com/ZoneMinder/zmeventnotificationNg/commit/549eeace162d6b60b2f62b4b1c113c4a2558044f))
- support legacy {{base_data_path}} syntax in path substitution ([590a8e7](https://github.com/ZoneMinder/zmeventnotificationNg/commit/590a8e7766ef5da00aaa2aa7b1e52a175ef73eac))
- expand {{variable}} references during INI to YAML migration ([ddf75eb](https://github.com/ZoneMinder/zmeventnotificationNg/commit/ddf75ebd6865c60af66e46c479ca3fd2b07ccbe7))
- update secrets.ini to secrets.yml reference in objectconfig.yml ([823a379](https://github.com/ZoneMinder/zmeventnotificationNg/commit/823a379b8353c324da3f64f196a96c99a9e16e27))
- add defensive checks for undefined values across codebase ([e26d5cc](https://github.com/ZoneMinder/zmeventnotificationNg/commit/e26d5cc2048a785085491b8b5d79c7bf1acc24b6))
- resolve uninitialized value warnings in Rules.pm and Version.pm ([b03347a](https://github.com/ZoneMinder/zmeventnotificationNg/commit/b03347a8bea685f9a73b3a5fc3f014856354515c))
- make VERSION file the single source of truth ([d940e10](https://github.com/ZoneMinder/zmeventnotificationNg/commit/d940e1038e874924f631ad45abf71633f90730eb))
- move version to Perl module to fix install path issue ([bc56a86](https://github.com/ZoneMinder/zmeventnotificationNg/commit/bc56a86414f60926f5399931a14d823fa1da6e16))
- resolve uninitialized variable warnings and add comprehensive tests ([e284021](https://github.com/ZoneMinder/zmeventnotificationNg/commit/e2840218c68228a9e4f873ea605c6db424d6ba30))
- add id-token permission for Claude OIDC auth ([013270a](https://github.com/ZoneMinder/zmeventnotificationNg/commit/013270a1e9e24918fd34aa7cccfd5e4a1e2262c3))
- use correct OAuth token secret for Claude action ([57b9ba4](https://github.com/ZoneMinder/zmeventnotificationNg/commit/57b9ba49b3742537c89a74c7f1b7fc100d864fee))
- auto-install pyyaml for config migration ([8bb25c9](https://github.com/ZoneMinder/zmeventnotificationNg/commit/8bb25c9d28f8a00f55dda004baa607cd3849ff34))
- always update stale secrets.ini path in config ([7a1eb48](https://github.com/ZoneMinder/zmeventnotificationNg/commit/7a1eb48f3582cd1d9cf1ab616a8556b73176cc2f))
- import ceil from POSIX module ([736a5b4](https://github.com/ZoneMinder/zmeventnotificationNg/commit/736a5b43442dd0ce1ccb37c26cb936b1b80d8330))
- remove Perl taint mode causing socket startup crash ([0c0f4d9](https://github.com/ZoneMinder/zmeventnotificationNg/commit/0c0f4d90f2040648500cc2479e41619d2ca398d8))
- fix event_end cause update bug, remove dead code and legacy templates ([e4af17a](https://github.com/ZoneMinder/zmeventnotificationNg/commit/e4af17a5b28360421e0208e11a22f674ff0618ef))
- guard missing secrets, remove dead import, improve error handling ([4d916a4](https://github.com/ZoneMinder/zmeventnotificationNg/commit/4d916a47616343372264db69b752439c52c55b4e))
- update zm_detect.py for YAML secrets, disable yolov3 defaults ([5035eba](https://github.com/ZoneMinder/zmeventnotificationNg/commit/5035eba3e1e140da2e508c2977382bcbf6cdcb67))
- move imports before ES version check ([ad24d3a](https://github.com/ZoneMinder/zmeventnotificationNg/commit/ad24d3ab21ba7be5e0da5e9d87c65490fa5b3e51))
- always prompt before ultralytics install in interactive mode ([f76ad28](https://github.com/ZoneMinder/zmeventnotificationNg/commit/f76ad283595ad693b90ab81ecd0dcfc3bb8ef6e6))
- use --no-deps for ultralytics/torch to preserve source-built OpenCV ([548becf](https://github.com/ZoneMinder/zmeventnotificationNg/commit/548becf36f4b3f39ffad590bce852dcf5bad1cdf))
- guard against undef last_event_processed in log message ([036396f](https://github.com/ZoneMinder/zmeventnotificationNg/commit/036396f0ba5d54b7bd998b7606083c272e46d60b))
- set CreateDate when creating new tags ([7d5e539](https://github.com/ZoneMinder/zmeventnotificationNg/commit/7d5e5390a87623612495bf893a7207d444520205))
- use // '' instead of defined() for End state guards ([a698086](https://github.com/ZoneMinder/zmeventnotificationNg/commit/a698086ea97dd38678e5b88515f926ddc3a06820))
- guard $alarm->{End}->{State} checks against undef ([98e8984](https://github.com/ZoneMinder/zmeventnotificationNg/commit/98e8984592a93bfad449806bbea316e482190afe))
- apply upstream Python hook fixes ([a8459e4](https://github.com/ZoneMinder/zmeventnotificationNg/commit/a8459e44dd27f1aff4983e5c456e4ed56f738a6e))
- apply critical DB/fork crash fixes from upstream ([aec9cdb](https://github.com/ZoneMinder/zmeventnotificationNg/commit/aec9cdb0eb64259ba3eb58b6f8cf50c1aba26fbc))

### Documentation

- update CHANGELOG for v7.0.0 ([0c590d6](https://github.com/ZoneMinder/zmeventnotificationNg/commit/0c590d66c5d9fb0e3bc72fae1f81bc86fd6c4dd8))
- added self notes for release process ([a83feda](https://github.com/ZoneMinder/zmeventnotificationNg/commit/a83fedabb2a549b142fdc5740f83b8f830fa4d63))
- add feature comparison table to installation page ([f6a1ca2](https://github.com/ZoneMinder/zmeventnotificationNg/commit/f6a1ca2add614495a00b2bfabd2f1b5f4aeea48a))
- restructure principles for both paths; professionalize tone; update install.sh ([29210df](https://github.com/ZoneMinder/zmeventnotificationNg/commit/29210dfff42796c5fb1d72794037f859a7d55fd9))
- remove pip seg fault claim from OpenCV install section ([eb7c31b](https://github.com/ZoneMinder/zmeventnotificationNg/commit/eb7c31b8de58532efe70318f99e8aa9258c1d887))
- link to Ubuntu 24 OpenCV build gist in install guide ([337ee88](https://github.com/ZoneMinder/zmeventnotificationNg/commit/337ee8895b230ee710d56c2242be3bfbe0bd820c))
- expand sidebar navigation to show subsection indicators ([465663d](https://github.com/ZoneMinder/zmeventnotificationNg/commit/465663d15c9c93d2193233b1be712124f02a43a8))
- note pyzm[serve] extra for remote ML server capability ([5fdd0c5](https://github.com/ZoneMinder/zmeventnotificationNg/commit/5fdd0c54326280d124142bac682c21041c394346))
- consolidate troubleshooting into hooks_faq.rst ([2f9b769](https://github.com/ZoneMinder/zmeventnotificationNg/commit/2f9b769822f2e32a370c1ec84d1d5fd65dff91cd))
- cross-link hooks troubleshooting and FAQ triage sections ([874da9e](https://github.com/ZoneMinder/zmeventnotificationNg/commit/874da9eaf25f1d180d4849df7f66fa7ad12d93d9))
- update Python requirement to 3.10+ in README ([8dbfe62](https://github.com/ZoneMinder/zmeventnotificationNg/commit/8dbfe6271ee797d7bde6d09135e8d8fe9dfd855c))
- warn about pycoral Python 3.10+ compatibility issues ([cef23d7](https://github.com/ZoneMinder/zmeventnotificationNg/commit/cef23d7e510a460fa7b1ad677fbf535a88c5e7f7))
- fix OpenCV minimum version to 4.13+ for ONNX YOLOv26 ([f9a7af0](https://github.com/ZoneMinder/zmeventnotificationNg/commit/f9a7af059f5129c2e1d4bdf98e6f8ee6c2cd7661))
- update Path 1 minimum ZM version to 1.38.1+ ([9926056](https://github.com/ZoneMinder/zmeventnotificationNg/commit/9926056e4da3d2fa7c86b7c63d6d1d3bdd59a434))
- add prominent pycoral install notice to installer and FAQ ([b8a59a5](https://github.com/ZoneMinder/zmeventnotificationNg/commit/b8a59a5f2f93a0bf4c37c47b7a6e72368e924435))
- add "Triaging No Detection Problems" section to hooks FAQ ([21b4bf5](https://github.com/ZoneMinder/zmeventnotificationNg/commit/21b4bf579f7a4011f5d5cd0db6c7d7a79533f5cb))
- add ES version check to Path 2 test step ([626f182](https://github.com/ZoneMinder/zmeventnotificationNg/commit/626f182d7fc055e4aa53d0f783dda33036bb6bdd))
- rename test step to "Test manually", fix Path 2 version check ([0331a12](https://github.com/ZoneMinder/zmeventnotificationNg/commit/0331a12ca95fb56308311793bdd03d20e7876403))
- add version check step to install test sections ([ceb7339](https://github.com/ZoneMinder/zmeventnotificationNg/commit/ceb733966f0e2b5051dd2518036ca42fc02ac70c))
- replace duplicated install/test instructions with RTD links ([141ca99](https://github.com/ZoneMinder/zmeventnotificationNg/commit/141ca99c889244eb16687a66350e7b62ca7cdb12))
- restructure installation into clean Path 1 / Path 2 sidebar ([73d8e99](https://github.com/ZoneMinder/zmeventnotificationNg/commit/73d8e996d2df433393de6c0d5282e565264b9a02))
- rename pyzm to pyzmv2+ in sidebar ([7ad2811](https://github.com/ZoneMinder/zmeventnotificationNg/commit/7ad2811002f6ddf533b7dd784bc9481d14cccb40))
- add pyzm and zmNg to sidebar ([ff79942](https://github.com/ZoneMinder/zmeventnotificationNg/commit/ff799426abeb15f39b35cdd8ff9eb64f292a3306))
- auto-update copyright year in Sphinx config ([97dbd66](https://github.com/ZoneMinder/zmeventnotificationNg/commit/97dbd660298d10c1d8c8e11ad44f9cc74625b36d))
- add pyzm and zmNg links to documentation section ([78e2d50](https://github.com/ZoneMinder/zmeventnotificationNg/commit/78e2d50c8c93732d5a64806ac026d9b2af9180a4))
- add overview of Event Server and ML Ecosystem to index page ([8263929](https://github.com/ZoneMinder/zmeventnotificationNg/commit/8263929e924ce4070c504353a3d2ae12defaf9d1))
- update title to Event Notification Server v7+ ([523af0e](https://github.com/ZoneMinder/zmeventnotificationNg/commit/523af0eb953994926304ea2348586b8be41e8a4c))
- add inline context for Path 1/Path 2 references in install.rst ([562855e](https://github.com/ZoneMinder/zmeventnotificationNg/commit/562855ef6658c1bfd333aff2565886a977a60dd2))
- fix EventStartCommand location to Monitor Config -> Recording tab ([3e25d55](https://github.com/ZoneMinder/zmeventnotificationNg/commit/3e25d55d4a94473097e04521e3f295424e9806fa))
- restructure around two setup paths ([577db84](https://github.com/ZoneMinder/zmeventnotificationNg/commit/577db8408d56c4a548d9beda9e0348bc7a940a5c))
- fix Perl dependency list — add RSA, SSL, LWP, JSON ([1fc0a5c](https://github.com/ZoneMinder/zmeventnotificationNg/commit/1fc0a5c32b3d2c7293247f368e24c7df60a1744f))
- remove outdated performance comparison section ([306b573](https://github.com/ZoneMinder/zmeventnotificationNg/commit/306b57372d937d841db067678d4d4e412e28e2ae))
- rewrite ES docs for pyzm v2 accuracy ([09f6c98](https://github.com/ZoneMinder/zmeventnotificationNg/commit/09f6c988dba08fc86e292e4a7381237938572d31))
- point README to zmeventnotificationv7.readthedocs.io ([b283338](https://github.com/ZoneMinder/zmeventnotificationNg/commit/b2833386022926cd3449d7249b324a64492810e2))
- update for pyzm v2 and URL-mode remote detection ([9d4a6cd](https://github.com/ZoneMinder/zmeventnotificationNg/commit/9d4a6cdecfc9426a31c62ed0e0f6069ede49a525))
- clarified scope ([104483d](https://github.com/ZoneMinder/zmeventnotificationNg/commit/104483dde2896716c6136cc13479e8650ea21dce))
- cleanup ([97e04d7](https://github.com/ZoneMinder/zmeventnotificationNg/commit/97e04d729b8db458ca019f33719a2978b2a5324d))
- quick summary of improvements ([e8187ae](https://github.com/ZoneMinder/zmeventnotificationNg/commit/e8187ae5488ab5c76d72f2db6918f305de14bc3c))
- install clarifications ([b468592](https://github.com/ZoneMinder/zmeventnotificationNg/commit/b468592b1a369d287def9febc08d84ac57ecf628))
- update all documentation for YAML config migration ([0cd32ca](https://github.com/ZoneMinder/zmeventnotificationNg/commit/0cd32ca095e01ccd1c89e63323b2f0c39e8f0629))
- add CLAUDE.md with project instructions and commit conventions ([bd30158](https://github.com/ZoneMinder/zmeventnotificationNg/commit/bd301587ff6cdeebed5b5a666fcc3d5c88472d79))

### Features

- use pyzm.serve for remote ML detection, remove legacy remote_detect() ([1cac40b](https://github.com/ZoneMinder/zmeventnotificationNg/commit/1cac40bdfd80c42cdeca8a2778a4d4085085e51b))
- rewrite zm_detect.py for pyzm v2 pipeline ([ad2b82e](https://github.com/ZoneMinder/zmeventnotificationNg/commit/ad2b82ecabc7bef31a1cf810be3fd4245c8667e5))
- expand doctor checks to cover full install environment ([ffcb8f1](https://github.com/ZoneMinder/zmeventnotificationNg/commit/ffcb8f101baf2f6e0d01eb4247552bfe122e22a1))
- add post-install doctor checks for common config issues ([d63e39b](https://github.com/ZoneMinder/zmeventnotificationNg/commit/d63e39bfcaa8209cb0305412feb92a5766cc8d2e))
- switch from YOLOv11 to YOLOv26 ONNX models ([dd475f5](https://github.com/ZoneMinder/zmeventnotificationNg/commit/dd475f5a2fc5895acb5a7ada897d51c812373c72))
- migrate objectconfig.ini to YAML format ([90fbf3e](https://github.com/ZoneMinder/zmeventnotificationNg/commit/90fbf3e0d144c3071fd0b57a104f566e830cad65))
- add INSTALL_YOLOV11 flag for ONNX model downloads ([7711333](https://github.com/ZoneMinder/zmeventnotificationNg/commit/7711333fbcfb2a10b4eaf7de51c3abdf3ab9efc6))
- add ONNX YOLOv11 config entries to objectconfig.ini ([cac48d2](https://github.com/ZoneMinder/zmeventnotificationNg/commit/cac48d2209f72885bea910654fafcd62c4add2e1))
- Add Ultralytics YOLO model support to install.sh and objectconfig.ini ([decdfca](https://github.com/ZoneMinder/zmeventnotificationNg/commit/decdfca1aa94bc1cc6266fa4750ff10c1a51af8a))
- tag detected objects in ZM database ([b35274e](https://github.com/ZoneMinder/zmeventnotificationNg/commit/b35274e470629f2a28427b9d3f76a77eb03bf544))
- add dependency checks, Perl module install, and modernize helpers ([0545691](https://github.com/ZoneMinder/zmeventnotificationNg/commit/0545691ea2d5086530e585b1f4ba1ab885b8e4e5))

### Miscellaneous

- clean up changelog config — add commit/issue links, filter old history ([04aae9b](https://github.com/ZoneMinder/zmeventnotificationNg/commit/04aae9b49ecbf540f4c4470244b7ce3f51757403))
- replace github_changelog_generator with git-cliff and consolidate release scripts ([a20f6e5](https://github.com/ZoneMinder/zmeventnotificationNg/commit/a20f6e5d93358e42b1f004a7d30171f1498370cf))
- add docs/_build/ to .gitignore ([75c18f9](https://github.com/ZoneMinder/zmeventnotificationNg/commit/75c18f901073b91d47efd114f305653484948292))
- add .readthedocs.yaml for RTD builds ([0653e46](https://github.com/ZoneMinder/zmeventnotificationNg/commit/0653e46a51f172de41fe00d38b99e65408d7bf50))
- remove exta quote ([f8fcb6e](https://github.com/ZoneMinder/zmeventnotificationNg/commit/f8fcb6e62e31acf91b1264e5487d5b535e8dff21))
- add libtest-warn-perl to install dependencies ([a9536ac](https://github.com/ZoneMinder/zmeventnotificationNg/commit/a9536ac39912aac84ceb1d0e251c26d42c23f88c))
- add Claude GitHub Actions workflow ([5174fe1](https://github.com/ZoneMinder/zmeventnotificationNg/commit/5174fe198db23bc1137192d2ae6182ff87298f81))
- bump pyzm dependency to >=0.4.0 ([38480df](https://github.com/ZoneMinder/zmeventnotificationNg/commit/38480df145344b3d0f88811c8fbf7a14afa0aa36))
- don't push to ZM ([04a4c81](https://github.com/ZoneMinder/zmeventnotificationNg/commit/04a4c81dd7e3ea3effaac4761f2508345362c5ef))
- add zm_detect_fake.sh test utility to contrib ([051acec](https://github.com/ZoneMinder/zmeventnotificationNg/commit/051acec806487f72304d61fe2cbcb2c34bead66f))
- more explicit instructions ([c175cee](https://github.com/ZoneMinder/zmeventnotificationNg/commit/c175cee15fd331b663b1ab584b58a508957fbe03))
- apply upstream misc fixes and additions ([4e51f63](https://github.com/ZoneMinder/zmeventnotificationNg/commit/4e51f634717238830faef682c878ac7481584f0c))
- add fcm_service_account_file option and reset use_hooks default ([89c3d7a](https://github.com/ZoneMinder/zmeventnotificationNg/commit/89c3d7aefeb52f6a581f1edc5dcecdea1e8f1dbe))

### Refactoring

- use ZMClient.event_path() instead of local path lookup ([65366d9](https://github.com/ZoneMinder/zmeventnotificationNg/commit/65366d9b49d96bc931c91db3a344f49566d58975))
- move doctor checks from inline heredoc to tools/install_doctor.py ([b25fffe](https://github.com/ZoneMinder/zmeventnotificationNg/commit/b25fffeb329b55fc443579af6bc8b1b3886c1999))
- comprehensive code simplification across all modules ([d34847b](https://github.com/ZoneMinder/zmeventnotificationNg/commit/d34847b4ce4c4641d6593ca09d387b2018730ed8))
- read version from VERSION file in make_changelog.sh ([4228bc8](https://github.com/ZoneMinder/zmeventnotificationNg/commit/4228bc82641b4a73de7572be78bd585929fde64f))
- centralize version into single VERSION file ([8bb3eea](https://github.com/ZoneMinder/zmeventnotificationNg/commit/8bb3eeaba3d33e86c62f92a3f6149a4960d64f72))
- migrate ES config, secrets, and rules from INI/JSON to YAML ([2932658](https://github.com/ZoneMinder/zmeventnotificationNg/commit/2932658a308686092b316245d46bf187ded9acb3))
- simplify objectconfig - inline ml_sequence, remove {{}} templating ([f48bdf9](https://github.com/ZoneMinder/zmeventnotificationNg/commit/f48bdf98c3b6dfd609a9ef69355f73d87e7c1348))
- remove direct ultralytics support, use ONNX via OpenCV DNN ([393cb24](https://github.com/ZoneMinder/zmeventnotificationNg/commit/393cb2445f5b612fa69709879a2118c9cdeb14b3))
- replace printDebug/printInfo/printError with ZM native logging ([03c5a6a](https://github.com/ZoneMinder/zmeventnotificationNg/commit/03c5a6a456341437cdacc9e861b6fa731e0ce4cd))
- replace ~60 individual config vars with 10 grouped hashes ([7562d24](https://github.com/ZoneMinder/zmeventnotificationNg/commit/7562d24766d60450a6548eca46c974a9d4cf282e))
- extract constants, DB, and rules into ZmEventNotification/ package ([6dd9e77](https://github.com/ZoneMinder/zmeventnotificationNg/commit/6dd9e779d8388443066738382410e24c3f9984b1))

### Testing

- add 26 e2e tests for full config→pyzm detection→output chain ([fabfe1b](https://github.com/ZoneMinder/zmeventnotificationNg/commit/fabfe1bdcc9bb45634dd4a8618b7355b8e5c2b83))
- add comprehensive edge case tests for undefined values ([a2e31b0](https://github.com/ZoneMinder/zmeventnotificationNg/commit/a2e31b055ae56232a1061a63a81a598d677408fb))
- expand test suite with 10 new test files and refactor detection output ([67a8c00](https://github.com/ZoneMinder/zmeventnotificationNg/commit/67a8c00dee374891aedd738f0537bfb719bf5012))
- add comprehensive test suite for ES modules and Python hooks ([a720faa](https://github.com/ZoneMinder/zmeventnotificationNg/commit/a720faa895e7f2f3836cbc3908b50301f27b4a8c))
<!-- generated by git-cliff -->
