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
