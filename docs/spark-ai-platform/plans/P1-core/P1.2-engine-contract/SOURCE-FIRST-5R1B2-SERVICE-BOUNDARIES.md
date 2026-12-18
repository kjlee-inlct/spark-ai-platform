# 5R-1B2 — 비텍스트·CPU·복합 서비스와 공통 계약 대조

2026-12-18 KST / SOURCE_ONLY / 입력 4ad8602f0c9034106275f0718b3ed06589915323. [5R](SOURCE-FIRST-REASSESSMENT.md), [B1](SOURCE-FIRST-5R1B1-ENGINE-ARTIFACT.md), [CA 지도](../../../audits/LANE-CONTRACT-MAP-P0.6-4-AUTHORITY.md). 기존 22 Lane의 서비스 유형을 대표 실제 unit/기존 회귀 자산과 대조. 실제 API/장비 호출 없음.

| CA/서비스 | 직접 조회한 기존 소스/줄 | 보존할 실행·서비스 차이 / 판정 |
|---|---|---|
| CA03 transcribe | systemd/qwen38-transcribe.service.template / 2fdc634cb6a58e0d4e580a6394ca1705c338f987 L52–67 | GPU Docker, mmproj 별도, audio/transcription, 전용 port, native auth. REUSE/EXTEND 기존 launcher; text chat/generation/abort를 그대로 강제 금지. |
| CA05 image | systemd/qwen38-image.service.template / 190e5e1184097ade8c7d4b312f3252eae27be99d L20–31,49–80 | pinned venv, offline, native sglang serve(Diffusion), loopback/별도 proxy auth, 입력/출력 저장 제한. KEEP/REUSE. LLM SGLang flags와 분리. image-h3는 동일 CA 지도, 개별 unit/installer 상세 잔여. |
| CA05 video | systemd/qwen38-video.service.template / 234bcbd6b1631034d8aac7ba9e707349c477a63d L21–35,53–85 | native venv, allocator env, model variant, output path, 장시간 job/stop. REUSE/EXTEND; 소유 출력 공간과 polling/cancel, task evidence 필요. |
| CA06 embeddings | systemd/qwen38-embed.service.template / bcdecb07a32ee27391dbda9c4e435902135e7eef L37–62 | CPU container(공유 engine image라도 GPU LLM 아님), memory/cpuset/threads, code/model RO, loopback, vector endpoint. KEEP/REUSE. resource 및 output 유형 독립. |
| CA06 clipstral | systemd/qwen38-clipstral.service.template / 9c45d33a6186c72b8ef9512ca92fde601ede96c7 L40–66 | CPU container, image/text embedding, 동일 memory/cpu/RO 보호이나 별도 model/code/port. REUSE/EXTEND. |
| CA07 OCR | systemd/qwen38-ocr.service.template / a6dd18a4ad53901448e69246982d6fe2d8be97e2 L16–22,36–100 | host front + SGLang GPU container + PDF render helper, 두 endpoint, wait/stop coupling, side memory guard. REUSE/REFACTOR. component group ownership and evidence; name-filter cleanup은 신규 authority로 그대로 승격 금지. |
| CA08 speech | systemd/qwen38-speech.service.template / ec2efc7b8f8cb74dcf78bd929e17499ee2fcf49c L13–35; systemd/qwen38-speech-launch.sh.template / bb04877f6dfe5911b09cd668c490d1d544c54b81 L15–29 | CPU native process group, ASR+TTS, taskset/threads, wait/kill, 별도 ports. REUSE/EXTEND. group identity, typed audio output/input, cancellation/drain 필요. |

위 unit은 선언과 실제 source boundary 근거이지 운영 capability/효과 인증이 아님. 기존 auth/loopback/memory/ownership/switch 제약 유지. 모든 서비스의 기존 실제 handler/caller를 직접 끝까지 추적한 것은 아님.

## 기존 시험 우선 활용
- tests/test_image_lane.py / 353e51828ff4b7517d72d2078278ac293dc96e49 L56–172: template/venv/exclusivity/flag/loopback/readiness/output/boot. tests/test_video_lane.py / 74dde4c7a4a875988c94150fe84ca3a724552971 L64–174: variant/socket/stop ceiling/allocator/pin. 기존 시험 자산 REUSE 후보.
- tests/test_transcribe_lane.py / 651fc07bc15ff2a4f16e7654cf449fa1a4fbb1f0 L49–152: cache selection/restart decision/proof bind. 신규 text fixture만으로 대체하지 않음.
- tests/test_embed_lane.py / 4172c0f309de1620b5a2b55b536f303a1ebef3a9 L35,94–182: placement/cache/pin/disk/model/64 GB 및 route.
- tests/test_ocr_lane.py / e60ee56166d1987da47f9ccd5937422126cc36de L73–332: model/code/port, co-existence and memory, child failure coupling, PDF reader pin/cleanup.
- tests/test_speech_server.py / d0821e874145bc95f9d4d15046a41a12a11e85c5 L106–232: voices, WAV/PCM, language/error/body cap. 기존 실제 서비스 증거의 semantics를 재사용. 테스트 본문/실행 환경·격리 전수 감사 및 실행은 미실시.

## P1.1/P1.2 구조적 차이 및 잠정 판단
| 현재 공통 구조 | 원본 요구와의 차이 | 판단 |
|---|---|---|
| recipe.py L389–399 engine image/native union | OCR 및 speech는 여러 member의 실행 identity; 단일 Engine descriptor만으로 group readiness/ownership 증명 부족 | CHANGE_REQUIRED 검토. 단일 engine identity는 유지하고 composite service boundary에서 member별 identity/port/evidence 표현을 검토. 원본 launch를 무조건 분해하거나 모두 새로 구현하지 않음. |
| recipe.py L508–565 fixed resource names, 9 capabilities, orchestration | CPU thread/affinity, native/diffusion job, multimodal embedding, ASR/TTS/OCR; ds4 disk KV/memory floor 및 PLE 등 | 기존 common units/UNKNOWN 유지. 의미가 다른 값을 기존 GMU/context/slot에 억지 매핑하지 않음. typed optional/service-specific 의미와 P2 소비 범위 검토. |
| engine.py / 321b11e2636a09c8769c62a4a4552a0671ddcb02 L283–340 LaunchPlan SYNTHETIC, one port/argv, RO mounts | video output/KV owned RW 영역, group/multiport, native runner | 안전 제한 유지. 실제 실행용 설계를 직접 완화하지 않음. 기존 unit/launcher와 연결하는 별도 승인된 plan/member 참조 및 writable output policy 필요성 검토. |
| engine_ports.py / 354dc50b92df5e41e8ce68c296f0ae0852aeb31e L101–131 ten operations; engines/base.py / 588b7d58e12213ae3f35759e5637d41388c9150e L159–185 health/generation body | generation requires positive generated_tokens/text; image/job, vector, OCR, audio are not that shape; ds4 readiness route differs | 기존 text generation probe 유지, typed service verification/probe selection 검토. UNKNOWN/UNSUPPORTED와 actual evidence 분리. 공통 health는 readiness/serving/functional success와 구분. |
| PluginCatalog family/version selection | same family different service e.g. llama.cpp text/transcribe, SGLang text/OCR; diffusion wheel vs LLM container | 기존 lane kind 및 execution grouping을 consume. family alone을 service routing key로 쓰지 않음. versioned adapter selection을 기존 registry와 연결하는 범위 결정 필요. |

5R-2 전 설계 정정/새 계층/실제 adapter 구현은 보류한다. 대표 계약의 최소 보강 후보: 기존 선언의 service kind, member/endpoint identity, artifact provenance, typed probe semantics, optional owned writable storage, existing helper/prepare linkage. 전체 신규 runtime manager 또는 서비스 프레임워크를 미리 개발할 근거 없음. 기존 5A 92 method PASS와 5B-1 FAIL 이력 보존.

## 범위와 다음
CA01~08 대표 실제 helper/unit 및 서비스 유형·기존 시험 자산의 **구조 대조** 완료. 개별 22 Lane 전체 호출 경로/variant/원본 시험 실행은 완료하지 않았다. 다음 5R-1B3: root install 및 switch/prepare/lifecycle/proxy 실제 연결점, CA별 남은 variant/기존 proof·artifact reader 소비자 대조 및 최소 재사용 결정; 이후 5R-1C 참고 구현. 5R-1 전체는 미완료. 실제 운영 NOT_CERTIFIED.
