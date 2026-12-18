# 2026-12-18 Alzeo 신규 원본 관측 — ds4/DeepSeek V4.1

SOURCE_ONLY / 입력 project 8be8d2f9e15f5a400b28596a30b4a54f861aac22. R-01 main 신규 9255180436e10c7d47d8da339d9e6f0e18f6e9c7, 직전 관측 403c88ea909ef70b83cfe1df20039c2a40acfd0b, GitHub compare status ahead, ahead 8, behind 0, total 8, files 131. too_large=null. [비교](https://github.com/hasso5703/alzeo/compare/403c88ea909ef70b83cfe1df20039c2a40acfd0b...9255180436e10c7d47d8da339d9e6f0e18f6e9c7), [등록부](../../../workflow/UPSTREAM-SYNC-REGISTER.md), [5R-1A](SOURCE-FIRST-5R1A-LANE-INVENTORY.md). 발견/부분 검토만, 전체 delta commit/파일 검토·채택·포팅·실행 NOT_RUN. 기존 승인/권리/보존 정책 유지. 보호 mirror의 새 SHA 확인/독립 복원 없음.

## 직접 조회한 차이
| 파일/고정 blob | 확인 내용 및 영향 |
|---|---|
| [lanes/lane_registry.py](https://github.com/hasso5703/alzeo/blob/9255180436e10c7d47d8da339d9e6f0e18f6e9c7/lanes/lane_registry.py) / 5951ddc2f8bcea8bad446e5ef481acfd71be9c61 | 정적 23/30, deepseek-v41 ds4 text. P1/P5/P7/P8 목록·계약·호환/회귀 대상 추가 후보. |
| [systemd/qwen38-deepseek-v41.service.template](https://github.com/hasso5703/alzeo/blob/9255180436e10c7d47d8da339d9e6f0e18f6e9c7/systemd/qwen38-deepseek-v41.service.template#L51-L89) / ad847a385d48be3605ce89cee58c7900f2ad37ae | 원본 주석은 V4.1 --ctx 거부 및 header context 사용을 설명. L61~82 파일 preflight, RO base/vision GGUF 및 Engram safetensors, RW KV dir, ds4-server, explicit mem budget/floor 및 disk KV 설정. P1/P2/P3/P5: hybrid artifact/identity/resource/typed flag, owned writes와 runtime 권한 분리. 실제 engine 지원·수치 안전성 미검증. |
| [lanes/gguf-window.py](https://github.com/hasso5703/alzeo/blob/9255180436e10c7d47d8da339d9e6f0e18f6e9c7/lanes/gguf-window.py) / 3e3f8ed467d3ab638f733daa5a8308cce411131c | L2~13,31~71 header 읽기/키 식별, 문서상 in-place window 수정 및 readback. 원본 hash와 derived artifact digest 및 provenance, 승인된 mutation boundary 필요. immutable manifest와 단순 재사용 금지. 실제 patch 미실행. |
| lanes/install-deepseek-v41.sh / 8ab8cd8bbebb6c706797cb6011a385d3376a5cdc | 아래 tree/compare의 신규 파일, 본문 상세 재검토 필요. |
| tests/test_deepseek_lane.py / 9a457088d8ec60be31078b5bc976c4b66b537b36 | 신규 회귀 자산 관측, 본문/권리/격리 검토 및 실행 미실시. |
| dashboard/lifecycle.py, servers/keepalive-proxy.py | 변경 blob 각각 7e83356259b23106be5fb9bf2a5f6d52db27886e, 6b9fdb69dedd8d204a07f1cc0a3171b2129b6464. P3/P4 영향 후보. 본문 delta 상세 미검토. |

수치와 실제 실행 특성은 원본 주장/정적 소스 범위에 한함.

## 전체 compare 경로 목록
기존 전체 과거 delta 판정은 보존한다. 아래는 신규 비교 경로 인벤토리만이며 각 경로별 ADOPT/ADAPT/ALREADY_PRESENT/DEFER/REJECT/BLOCKED 상세 판정은 미완료. 신규 전체 포팅은 DEFER(권리·안전/현재 Task 영향 검토 전).

| path | status |
|---|---|
| .github/workflows/ci.yml | modified |
| CHANGELOG.md | modified |
| README.md | modified |
| clients/oc-deepseek-v41.py | added |
| clients/oc-limits.sh | modified |
| clients/oc-merge-limits.py | modified |
| clients/oc-point-default.py | modified |
| clients/pi-gen.py | modified |
| dashboard/cockpit.py | modified |
| dashboard/engine_metrics.py | modified |
| dashboard/engines.py | modified |
| dashboard/lifecycle.py | modified |
| dashboard/registry.py | modified |
| dashboard/static/css/cockpit.css | modified |
| dashboard/static/img/logos/NOTICE.md | modified |
| dashboard/static/img/logos/deepseek.svg | added |
| dashboard/static/index.html | modified |
| dashboard/static/js/base.js | modified |
| dashboard/static/js/lanes.js | modified |
| dashboard/static/js/now.js | modified |
| dashboard/static/js/ops.js | modified |
| dashboard/sudoers-cockpit.template | modified |
| dashboard/tests/fixtures/ds4-boot.log | added |
| dashboard/tests/test_cockpit_http.py | modified |
| dashboard/tests/test_cockpit_prepare.py | modified |
| dashboard/tests/test_deepseek_cockpit.py | added |
| dashboard/tests/test_embed_cockpit.py | modified |
| dashboard/tests/test_engines.py | modified |
| dashboard/tests/test_flash_local_lane.py | modified |
| dashboard/tests/test_lifecycle.py | modified |
| dashboard/tests/test_page_behaviour.py | modified |
| dashboard/tests/test_page_promises.py | modified |
| dashboard/tests/test_speech_card.py | modified |
| dashboard/tests/test_stillness_page.py | modified |
| dashboard/tests/test_target_names.py | modified |
| docs/README.md | modified |
| docs/architecture.md | modified |
| docs/clients.md | modified |
| docs/clipstral-lane.md | modified |
| docs/cockpit.md | modified |
| docs/deepseek-v41-lane.md | added |
| docs/embed-lane.md | modified |
| docs/engine-restarts.md | modified |
| docs/external-disk.md | modified |
| docs/install.md | modified |
| docs/licenses.md | modified |
| docs/models/README.md | modified |
| docs/models/deepseek-v41.md | added |
| docs/ocr-lane.md | modified |
| docs/opencode.md | modified |
| docs/operations.md | modified |
| docs/pair.md | modified |
| docs/pi.md | modified |
| docs/qwen38-lanes.md | modified |
| docs/repo-map.md | modified |
| docs/speech-lane.md | modified |
| install.sh | modified |
| lanes/boxmem.py | modified |
| lanes/deepseek-v41-files.txt | added |
| lanes/gguf-window.py | added |
| lanes/install-deepseek-v41.sh | added |
| lanes/install-image-h3.sh | modified |
| lanes/install-image.sh | modified |
| lanes/install-speech.sh | modified |
| lanes/install-transcribe.sh | modified |
| lanes/install-video.sh | modified |
| lanes/lane_registry.py | modified |
| lanes/lanes.sh | modified |
| lanes/prepare-lane.sh | modified |
| lanes/vllm-lane.sh | modified |
| servers/keepalive-proxy.py | modified |
| switch-model.sh | modified |
| systemd/qwen38-clipstral.service.template | modified |
| systemd/qwen38-cyber-frost-35b.service.template | modified |
| systemd/qwen38-deepseek-v41.service.template | added |
| systemd/qwen38-embed.service.template | modified |
| systemd/qwen38-flash-local.service.template | modified |
| systemd/qwen38-flash-unsloth.service.template | modified |
| systemd/qwen38-flash.service.template | modified |
| systemd/qwen38-image-h3.service.template | modified |
| systemd/qwen38-image.service.template | modified |
| systemd/qwen38-inkling.service.template | modified |
| systemd/qwen38-keepalive.service.template | modified |
| systemd/qwen38-kolibri.service.template | modified |
| systemd/qwen38-lfm25.service.template | modified |
| systemd/qwen38-lfm3.service.template | modified |
| systemd/qwen38-nemotron-super.service.template | modified |
| systemd/qwen38-nemotron.service.template | modified |
| systemd/qwen38-ocr.service.template | modified |
| systemd/qwen38-ornith-122b.service.template | modified |
| systemd/qwen38-qwen4-35b-fp8.service.template | modified |
| systemd/qwen38-qwen4-35b.service.template | modified |
| systemd/qwen38-sglang-1m.service.template | modified |
| systemd/qwen38-sglang-64.service.template | modified |
| systemd/qwen38-sglang.service.template | modified |
| systemd/qwen38-speech-launch.sh.template | modified |
| systemd/qwen38-speech.service.template | modified |
| systemd/qwen38-transcribe.service.template | modified |
| systemd/qwen38-video.service.template | modified |
| tests/lane-templates-check.py | modified |
| tests/test_check_pins.py | modified |
| tests/test_ckpt_whole.py | modified |
| tests/test_clipstral_lane.py | modified |
| tests/test_cockpit_top_of_rack.py | added |
| tests/test_deepseek_lane.py | added |
| tests/test_docs_facts.py | modified |
| tests/test_embed_lane.py | modified |
| tests/test_flash_unsloth_lane.py | modified |
| tests/test_fresh_machine.py | modified |
| tests/test_image_lane.py | modified |
| tests/test_install_every_lane.py | modified |
| tests/test_install_oc_artifact.py | modified |
| tests/test_install_speech.py | modified |
| tests/test_install_speech_default.py | modified |
| tests/test_lane_lists_whole.py | modified |
| tests/test_lane_registry.py | modified |
| tests/test_lane_templates_check.py | modified |
| tests/test_ocr_lane.py | modified |
| tests/test_one_engine_units.py | modified |
| tests/test_proxy_abort.py | modified |
| tests/test_proxy_guard.py | modified |
| tests/test_proxy_hold.py | modified |
| tests/test_proxy_pair.py | modified |
| tests/test_rootless_ckpt_fetch_user.py | modified |
| tests/test_spark_64.py | modified |
| tests/test_switch_unchanged_unit.py | modified |
| tests/test_tensorfold_lanes.py | modified |
| tests/test_uninstall_deepseek.py | added |
| tests/test_video_lane.py | modified |
| tools/check-pins.sh | modified |
| uninstall.sh | modified |

## 후속
기존 계승 22/29 보존 및 신규 23/30 별도 추적. 5R-1B/C에서 현재 contract와 실제 요구 영향, 관련 권리/위험 및 기존 시험을 비교한다. 전체 8-commit 상세 검토·보존/복원 및 승인된 실제 채택은 기존 UPSTREAM 정책에 따라 추적하며 본 5R 문서에서 자동 port/merge하지 않는다.

## 5R-1B1 추가 직접 조회
lanes/install-deepseek-v41.sh 정확 blob 8ab8cd8bbebb6c706797cb6011a385d3376a5cdc L176–187,448–520,578,682–688: 40 input parts + assembled model + vision/Engram, 기존 llane_fetch 재사용, assembly 및 published/served SHA 구분, header 변경 후 SHA 검증 및 복원 시도, loopback/proxy auth 및 /v1/models readiness. [B1 상세](SOURCE-FIRST-5R1B1-ENGINE-ARTIFACT.md). 기존 source helper 재사용의 직접 사례이며 전체 delta 승인 또는 운영 검증 아님. 신규 채택 DEFER 유지.
