# P1.5 — 기존 엔진 pin의 타입 계약 연결

2027-01-02 KST / SOURCE_ONLY. 사용자 결정: 계승 원본 R-01과 참고 R-02/R-03이 각각 동작하는 경로라는 사실을 구현 가정으로 채택하고, 추가 운영 증거 수집을 P1.5 선행 조건으로 두지 않는다. 이것은 세 저장소의 조합이 실제 GB10에서 검증되었다는 주장이 아니다. 실행 확인은 P8/P9 NOT_RUN이며 R-03 코드 복사·포팅은 G7 권리 제한에 따라 하지 않는다.

## 선택과 연결

| 입력 | 처리 |
|---|---|
| R-01 `dashboard/engines.py::ENGINES/runs_pin` 및 `dashboard/cockpit.py::engine_table` | **REUSE/EXTEND**. 기존 설치 unit의 image 참조와 `pinned`/`window` 판정을 그대로 사용한다. 정확한 `repo@sha256`가 unit 입력에 있을 때 P1 `EngineDescriptor`를 `contract_engine` 선언 행으로 투영한다. 기존 화면/실행 경로는 유지한다. |
| R-02 `recipe_guard.py::lint`, `runners.py::engine_available` | 경고/가용성·Runner 제어를 참고한 비교 대상. 현재 원본의 설치 이미지 pin 판정이나 단일 실행 권한을 대신하지 않아 이 변경에는 **코드 이식 없음**. [P1 제품 대조](../../GOV-05-p1-p2-fusion-review/CHECK-2-P1-PRODUCT-CALLERS.md). |
| R-03의 별도 오케스트레이션/엔진 관리 | 단일 native 권한과 별개인 제어기 이식은 선택하지 않는다. 원문 권리 G7 미해소이므로 외부 코드 사용 없음. [참조 평가](CHECK-1-NATIVE-READER.md). |

`native_descriptor(unit)`는 기존 pin을 P1의 `EngineDescriptor` 값으로 변환한다. Cockpit의 실제 `collect_engine_table()`이 이를 소비하고 `family/adapter_version/platform/backend_kind/backend_digest/engine_digest`를 JSON에 둔다. `scope=declared_pin`으로 선언임을 명시한다. 원본 `runs_pin=True`가 움직이는 tag 또는 빌드 tag 때문에 성립한 경우에는 실제 이미지 digest를 알 수 없으므로 계약 행을 내지 않는다. 입력 reader 실패·외부 이미지·wheel도 기존 UNKNOWN/False 동작을 보존한다.

이 연결은 **제품의 read-only 타입 소비**다. 이미지 실행, Recipe 전체 artifact manifest, 선택된 파일의 SHA, generation/owner, typed health·metrics, 실제 alias/provider는 아직 연결하지 않았다. 체크 2/3/4와 최종 수용은 [ ] 및 전체 1/5. 이전 [선택 차단](CHECK-2-SELECTION-GATE.md)은 당시 판정으로 보존하며, 추가 증거를 선행 조건으로 둔 부분은 이 사용자 결정으로 대체한다. 동작 가정으로 후속 소스 구현을 이어가되 없는 digest나 실행 결과를 만들어 `ExpectedIdentity`에 넣지 않는다.

검증: `dashboard/tests/test_engines.py`의 네 family 이미지 pin 타입 회귀, `dashboard/tests/test_cockpit_code.py::Fingerprint`의 정확 pin/움직이는 tag/외부 이미지 및 reader 실패 회귀. 전체 CPU/실기/운영 NOT_RUN. 신규 head CI는 제출 후 확인한다.

## Native Recipe source/provider 연결 (2027-01-02)

기존 `rp.builtins(assigns, templates, mode)`를 유일한 built-in reader로 재사용한다. `core/compatibility/native_source.py`는 이 결과를 복사한 immutable source binding과 exact Recipe ID 조회를 제공하며, 실제 `recipes_snapshot()`이 이를 소비한다. R-01의 27B 6종은 model@revision + 별도 DFLASH@revision, Flash 3종은 model@revision + 내부 NEXTN 관계를 보존한다. 유효 custom Recipe는 같은 binding 함수를 개별 호출하며, 움직이는 tag에는 엔진 digest를 만들어 넣지 않는다. native `serve.mem_fraction` 등 float는 기존 Recipe 객체와 `native_decimal_options`에서 그대로 유지한다.

`selection_id`는 기존 native Recipe ID일 뿐 서비스의 served alias가 아니다. `NativeSourceProvider`는 새로운 실행·전환 manager가 아니고 기존 built-in 조회를 색인하는 read-only 타입 어댑터다. 이 단계에서 P1 `ValidatedRecipe`/`ArtifactManifest`/`ExpectedIdentity` 또는 실제 alias 권한으로 승격하지 않는다. R-02 guard/Runner와 R-03 제어기 코드를 이식하지 않는 이유 및 권리 경계는 위 비교와 같다. 체크 2/3/4 [ ], P1.5 1/5 Draft, P2.5 의존 구현 보류.

관련 isolated 시험: 9종 source/DFLASH·NEXTN·pin 타입, 중복/무효/없는 ID, 실제 Cockpit built-in/custom 행의 float·tag·응답 호환. 기존 경량 CI의 원본 Recipe 단계에 `tests.unit.test_native_source_binding`을 추가한다. 실제 모델/Hub/GB10 실행 및 전체 P9 검증은 NOT_RUN. 제출 head/CI는 PR #22에서 확인한다.

코드 검토 보완: Cockpit이 한 번 import하는 새 adapter와 P1 계약 모듈을 `REPO_CODE_FILES`에 등록해 clone 갱신 뒤 기존 `code_is_stale()`가 오래된 프로세스를 표시하도록 한다. 원본 코드 fingerprint 시험에 실제 경로 확인을 추가한다. 서비스 재시작이나 자동 갱신은 수행하지 않는다.

## 설치 선언과 현재 서비스 alias 교차 관측 (2027-01-02)

`rp.profile_from_text()`가 이미 읽는 설치 unit/launcher와 새 `rp.served_alias_from_text()`의 **명시적 `--served-model-name`**을 재사용한다. Cockpit의 기존 30초 `engine_info` 응답은 현재 유일한 ready text activation과 같고 60초 이내일 때만 `recipes_snapshot()`에서 읽는다. `observe_native_serving()`은 source binding의 model repo/revision, DFLASH 별도 revision 또는 NEXTN/none 관계, 정확한 엔진 image digest와 설치 선언을 비교하고, 엔진 응답의 `model_path`/`revision`/`served_model_name`과 설치 alias를 다시 비교한다. 일치하는 유효 Recipe가 정확히 하나일 때에만 API의 `native_served_observation.matched=true` 및 화면의 `serving <alias>`를 표시한다. 명시적 alias가 없거나 중복·틀린 image·revision·drafter, 오래된 세대/응답, 복수 custom Recipe가 같은 설치를 설명하면 일치 표시를 거부한다. Recipe ID나 첫 번째 built-in을 alias로 가정하지 않는다.

이 응답은 `scope=native_served_observation`, `generation_bound=false`인 **읽기 전용 현재 관측**이다. 엔진의 실제 프로세스 image digest·선택 artifact bytes·owner/receipt·P1 `ExpectedIdentity`, health/metrics의 동일 세대 판정까지 검증한 것이 아니다. 로컬 snapshot 경로만 보고하는 엔진처럼 repo/revision을 명시적으로 증명하지 못하면 일치 표시를 내지 않는다. R-02/R-03 코드를 복사하지 않고 R-01 caller를 확장했다. 따라서 체크 2/3/4와 최종 수용 [ ], 1/5 Draft, P2.5 의존 보류 및 실제 GB10/P8/P9 NOT_RUN을 유지한다.

변경 기능 검증: 원본 Recipe·Cockpit snapshot·binding·화면 경량 CI selector 69/69 로컬 PASS(초기 UI fixture의 기존 placeholder 행을 지우지 않아 68개 중 1 FAIL, fixture 정정 후 재실행), 잘못된 alias/세대/revision·중복 custom·이미지/DFLASH 불일치 사례 포함. 제출 head CI는 원격 실행 결과로 별도 갱신한다.

첫 원격 head `1e35891616860229cd689dcb7e86e53b3eeaaf81` [CI 53289034583](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/53289034583) 필수 Legacy Lane 선언 호환 단계 FAIL: `dashboard/recipes.py`의 current Git blob 고정 시험이 이전 reader `b833f103...`을 기대했다. 이력을 보존하고 현재 blob `ba723b210b8f25ae0afa62f06d01cb726e682ced`만 갱신했다. Legacy 44/44, 변경 기능 69/69 로컬 재실행 PASS. 후속 head CI를 확인한다. 이 실패를 PASS로 재분류하지 않는다.

정정 제품 head `5eb67fa60f0b656adb601ef8c4e076ce86866b2c` [CI 53289276486](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/53289276486) policy 37/37 SUCCESS(제품 Recipe 단계 및 Legacy current blob 포함), 선택 history/probe 2 SKIPPED. Cockpit 전체 화면/코드 273/273 로컬 PASS. 원격 Git tree `baa9a1e955527376bbab14bbe6de1836c3010c6b`는 로컬과 일치. 본 문서 기록 head CI는 별도 확인. P8/P9 실행 NOT_RUN, 체크 2/3/4 및 최종 수용 [ ].

## Native invocation 로컬 입력 경계 (2027-01-02)

원본 `rp.profile_from_text()`의 설치 unit/launcher를 읽는 `recipes_snapshot()`에 `rp.invocation_local_inputs()`를 추가한다. `core/compatibility/native_source.py::declared_native_inputs()`는 같은 source binding과 설치 선언의 model/revision·DFLASH 또는 NEXTN 관계·이미지 digest가 정확히 일치할 때만 `native_invocation_inputs` API 행을 만든다. 27B/Flash의 `--chat-template`과 `--config`는 경로만 노출하고 내용이나 비밀은 읽지 않는다. Flash tier 스크립트의 `--speculative-token-map`은 조건부 후보, `--ple-offload-dir`은 실행 중 생성될 파일의 위치로 분류한다. 중복된 단일 경로 flag나 `..`/잘못된 절대 경로는 부분 목록으로 승격하지 않는다. 기존 원본 reader와 caller를 확장한 SOURCE_ONLY 제품 경로이며 별도 실행 관리자나 외부 R-02/R-03 코드 이식은 없다.

응답의 `source_match`는 **소스 선언 사이의 일치**다. Hub 응답에 포함된 전체 저장소 파일 중 SGLang이 실제 열 파일, token map tier의 실제 선택, 로컬 파일 SHA256/크기 및 PLE 출력 bytes는 알 수 없다. 따라서 `artifact_selection_complete=False`, `bytes_verified=False`를 고정하고 P1 `ArtifactManifest`나 Ready identity로 변환하지 않는다. 실제 선택/byte 관측은 [P8/P9 실행 인계](EXECUTION-TRANSFER-P8-P9.md) 및 별도 수용 게이트에 남는다. 체크 2/3/4와 최종 [ ], 1/5 Draft, R-03 G7 유지. 변경 관련 원본 Recipe parser·실제 Cockpit snapshot·P1 adapter 정상/부정 시험을 기존 필수 Recipe 경량 단계에서 71/71 로컬 PASS, Legacy current reader pin 정정 후 44/44 로컬 PASS. 새 head CI는 제출 후 확인한다.

제품 head `762cc62e71c99b320c65a6eb2bd9ba556ed2d080` [CI 53299510472](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/53299510472) 필수 policy 37/37 SUCCESS·선택 2 SKIPPED, 원격 tree `c9bef3da2b3cd9297570f29c1903ddfc5ae7d43c` 로컬과 일치. 코드 검토에서 P1 adapter를 Cockpit parser 외부에서 직접 호출할 때 상대/이탈 경로나 잘못된 derived 역할·중복 입력을 허용하는 차이를 발견했다. 동일 경계에서 원자적으로 거부하도록 정정했고 관련 직접 호출 부정 시험을 추가했다. 현재 본 정정 head CI는 별도 확인한다.

후속 head `48bba21439e667b52a3c5e5ea422fdc5060ed766` [CI 53300087411](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/53300087411) 필수 policy 37/37 SUCCESS·선택 2 SKIPPED, tree `b9457a3e6067affddba0a56fb1df7549f3bc4cd1` 로컬과 일치. 직접 adapter의 unhashable role/selection/path가 예외를 일으킬 수 있어 문자열 타입을 검사한 뒤 멤버십과 경로 검사를 수행하도록 보완했다. 관련 Recipe 71/71 로컬 PASS, 이 최종 보완 head CI는 별도 확인한다. 실행 검증이나 artifact 전체 수용 결과는 아니다.

## 현재 native health·metrics 관측 연결 (2027-01-02)

원본 `dashboard/cockpit.py::sampler`의 `engine_fast` 1초 및 `engine_metrics` 5초 수집을 그대로 사용한다. 수집 전후의 유일한 ready text `(unit, LIFE.enter)`가 동일한 경우에만 Cockpit 프로세스의 monotonic 표본 시간을 저장한다. `recipes_snapshot()`의 유일하게 일치한 설치 Recipe·현재 30초 `engine_info`의 model/revision/alias·동일 activation을 다시 대조하고, 5초/15초 이내 두 표본에서 SGLang의 실제 load 요청 수와 읽힌 metrics의 요청/토큰 수만 `native_telemetry`로 제공한다. 캐시된 Recipe 응답에서도 현재 표본을 다시 읽으며 수집 실패·세대 변경·시간 초과·엔진/alias 불일치·비정상 숫자는 `null`이다. 외부 신규 probe·실행 권한은 없다.

이는 원본의 표시용 **현재 관측**으로 `generation_bound=False`, `artifact_verified=False`다. 원본 `LIFE.enter`는 P1의 `ExpectedIdentity.plan_digest/owner/generation`이 아니며, 부재한 전체 artifact manifest를 합성하지 않는다. `HealthEvidence`·`MetricSample` 또는 READY 판정으로 승격하지 않고 P1.2 체크 3 및 체크 2/4 [ ], 1/5 Draft를 유지한다. 실행 선택·bytes·실기 같은 인계 범위는 [P8/P9](EXECUTION-TRANSFER-P8-P9.md)의 NOT_RUN이다. 변경 관련 Recipe 73/73, Cockpit collector/code 149/149 로컬 PASS; 원격 CI는 이 제출 head에서 확인한다.
