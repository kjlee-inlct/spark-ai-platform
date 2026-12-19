# P1.3 체크 1 — 고정 입력의 source/회귀 pin

2026-12-19 KST / project `103a56670a436a339d0247bfe6af5f758fbdd4b0`, tree `e9ce55994223473c392eca356cfe4b6a83967ad2` (비절단). [착수 판정](START-READINESS.md), [계획 원본 근거](SOURCE-REFERENCES.md), [5R 소스/회귀](../P1.2-engine-contract/SOURCE-FIRST-5R2A-P1-LEGACY-ACCEPTANCE.md). 현재 계승 원본은 고정, R-01 latest는 관측만. SAME_BLOB은 지정 파일 일치이며 전체 기능/실제 검증 아님.

## 9개 기존 계획 고정 pin
| path | 계획 및 현재 project 동일 blob | 외부 최신 R-01 29a2c97의 blob(미채택) |
|---|---|---|
| `lanes/lane_registry.py` | `2359d5456e19f589bab3fd5ccf46c2060ee0772a` EXACT | `5951ddc2f8bcea8bad446e5ef481acfd71be9c61` DIFFERENT(기존 delta) |
| `lanes/boxmem.py` | `510af274be3da0048c212d9b0c6d81d41d958f26` EXACT | `d0ea965ef0231b1c1d6bd876674a2b451a4a1250` DIFFERENT(기존 delta) |
| `switch-model.sh` | `2bc44c0102b505e117d60dc056b3b7416575848f` EXACT | `361387be9cee0c4e39ed93e40356925d89cca991` DIFFERENT(기존 delta) |
| `install.sh` | `392533e641cc49e04a7970b43ee2d03f89946a2a` EXACT | `ce246a1b112a9aba1c9b229fb243492551318a67` DIFFERENT(기존 delta) |
| `dashboard/recipes.py` | `8b76892e26c1f36a56c33ddb992df54b184cc5cb` EXACT | `8b76892e26c1f36a56c33ddb992df54b184cc5cb` SAME_BLOB |
| `dashboard/cockpit.py` | `5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4` EXACT | `3fd6281e542e1393f250dd788b9e5ad8b9c693db` DIFFERENT(기존 delta) |
| `dashboard/lifecycle.py` | `39671d1ecb574593fca4513692d44f77fc282439` EXACT | `7e83356259b23106be5fb9bf2a5f6d52db27886e` DIFFERENT(기존 delta) |
| `tests/test_lane_registry.py` | `875251e11333786589b94d1f236deafc9a4a88c6` EXACT | `84ee1678729bd45a5b5939524d7d87c3e5bb0680` DIFFERENT(기존 delta) |
| `tests/test_boxmem.py` | `30e983112362a83ecba16fbd06410c4d9ffa145c` EXACT | `30e983112362a83ecba16fbd06410c4d9ffa145c` SAME_BLOB |

## 실제 선행 API, 기존 caller 및 관련 시험 경로
아래는 같은 tree의 존재·정확 blob. 주요 실제 함수·경계는 착수 문서 및 5R 상세에서 대조, 나머지 시험은 존재/핀 확인 범위, 실행/안전 격리/전체 variant 미검증.
| path | blob |
|---|---|
| `core/contracts/recipe_provider.py` | `c430dd10896686a0f7a6d277787b9aa3fb2882d3` |
| `core/verification/evidence.py` | `d026de4c9efb85220bded97f4582d20aed1736aa` |
| `core/contracts/recipe.py` | `a0de8c3830f0fee984a8b154c1ff9b84dbaca785` |
| `core/contracts/identity.py` | `d735bad8f21288e170cb837460150648b2d8d7d1` |
| `core/contracts/artifact_formats.py` | `22d506f407987307b380a64f9841521fee017dde` |
| `core/contracts/engine.py` | `4c1ebd2c09766c35509cada2519e3687eb940986` |
| `core/contracts/engine_ports.py` | `354dc50b92df5e41e8ce68c296f0ae0852aeb31e` |
| `engines/registry.py` | `b35f19841400042618d5f7e06995da8ad43adc45` |
| `engines/vllm/plugin.py` | `8404b3d2129f477c78d7db0e6c8e19d6ac6b4bc1` |
| `engines/llama_cpp/plugin.py` | `d8f81d0282bb036b9b95094dc3b4e32b2e7ee10f` |
| `engines/sglang_synthetic/plugin.py` | `ee7620bedef52f1b6d1b6b01068ea168d11e7741` |
| `engines/sglang_synthetic/format.py` | `620afafb2a7525152c7e42579576ceb40606b2f7` |
| `tests/test_layout.py` | `e4321dba6700a331eaa44cc0f079d1c669e613da` |
| `tests/test_platform_ci.py` | `365c0fbe91c0a57d949a531ea37d475f731a5af8` |
| `tests/test_patch_yarn.py` | `746a507bf7d39e11fb73110a0ce5144a23a845b1` |
| `tests/test_patch_kv.py` | `e380b58e29ec22dfcdc5303c6e2dbff569836d14` |
| `tests/test_lane_registry.py` | `875251e11333786589b94d1f236deafc9a4a88c6` |
| `tests/test_boxmem.py` | `30e983112362a83ecba16fbd06410c4d9ffa145c` |
| `tests/test_prepare_load_wait.py` | `1f4715bb8fcd584745af92303c4a31963be23c07` |
| `tests/test_switch_native_restore.py` | `c3cf0884baa9d0547617de4e330481e227ab3d8d` |
| `tests/test_switch_fetch_only.py` | `408dab6e96091f13b79756c50793cd93f038ea75` |
| `tests/test_ckpt_whole.py` | `eec79ae27af0379caaf749abc5f9bfdcec6ce29b` |
| `tests/test_engine_inputs.py` | `3b503bb78eecf50b4951e08512fe9c5c6ebb6dfc` |
| `tests/test_transcribe_lane.py` | `651fc07bc15ff2a4f16e7654cf449fa1a4fbb1f0` |
| `tests/test_tensorfold_lanes.py` | `ef7bdb482b9b2fa1745c1c8ea3f0bde60c473b59` |
| `tests/test_image_lane.py` | `353e51828ff4b7517d72d2078278ac293dc96e49` |
| `tests/test_image_turbo_switch.py` | `b44144bc0d24bd0d2ae69604cf7e4861e68d3858` |
| `tests/test_video_lane.py` | `74dde4c7a4a875988c94150fe84ca3a724552971` |
| `tests/test_embed_lane.py` | `4172c0f309de1620b5a2b55b536f303a1ebef3a9` |
| `tests/test_ocr_lane.py` | `e60ee56166d1987da47f9ccd5937422126cc36de` |
| `tests/test_speech_server.py` | `d0821e874145bc95f9d4d15046a41a12a11e85c5` |
| `tests/test_switch_unchanged_unit.py` | `ac18a0f200884ce181b38aefe5725689c52e1a8b` |
| `dashboard/tests/test_lifecycle.py` | `7e4e2aac846c6e3f840e41a4d4afa75cc58703e7` |
| `dashboard/tests/test_cockpit_http.py` | `87e81f0ddeee2c97a52779889839831c35a61738` |
| `lanes/prepare-lane.sh` | `a788acea32b383f0d2af3d0e6ec357466a3862dd` |
| `lanes/engine-inputs.py` | `c3a6c4b6889e4ca5281122efe0bb713f2a6f9ad1` |
| `dashboard/static/js/base.js` | `9cbcfa809d7451f02ce48501f583d14989449cb4` |
| `dashboard/registry.py` | `14c9f22c35d28bbb8ec873b2a8e95482d46ad202` |
| `systemd/qwen38-flash-local.service.template` | `b99527a37efde5ff4ab83863289b876ca0ed0b90` |
| `lanes/install-flash-local.sh` | `be99cb7a26c2a3953b51efa677df41952a338731` |
| `systemd/qwen38-flash-unsloth.service.template` | `b9303893feb06e2b84dc6e76bb8b1c58f04a0115` |
| `lanes/install-flash-unsloth.sh` | `679fd52e4d775f73f0c9afb18c3fc5a1b885e236` |

P1.2 제3 합성 포함 기존 3 fixture blob: `tests/fixtures/p1/engines/fx-vllm-engine-01.json` bf054ced738a1cb94f73b668db02fced7e55b39e, `fx-llamacpp-engine-01.json` 60418015098f5b47d19e9b74c3767b73b9090a0c, `fx-sglang-synthetic-01.json` ed86232def3bdb3726c7cefb8de5a9a9ba91d8cd. 기존 그대로. 현재 P1.3 신규 core/compatibility 경로 및 독립 legacy golden/fixture/test는 미생성. 원 P1.1/1.2 원장·권리/기존 시험 이력 유지.
