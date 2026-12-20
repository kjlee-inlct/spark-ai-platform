# 원본·참고 코드 우선 재사용 및 ADAPT 기록 규약

2026-12-20 사용자 지시 / ACTIVE / 모든 구현 Task(P1~P9 및 유지보수). [자율 개발 3.1](AUTONOMOUS-DEVELOPMENT.md), [원본 갱신](../UPSTREAM-POLICY.md), [출처](../SOURCE-PROVENANCE.md), [권리 G1~G8](../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [검증](IMPLEMENTATION-VALIDATION-POLICY.md)의 세부 실행 규칙. 기존 안전·권리·별도 승인 및 검증을 완화하지 않는다.

## 판단 순서 (기능/책임 단위)

| 판단 | 실행 원칙 |
|---|---|
| KEEP | R-01 Alzeo의 실제 기능/테스트/API/실행권한을 그대로 보존. 결함은 기존 회귀 근거로 정정. |
| REUSE | 현재 또는 계승 원본의 실제 함수·설정·스크립트·시험을 직접 소비. 적합한 R-02/R-03 코드의 그대로 채택은 ADOPT(출처/권리/검증 충족 후)로 구분. |
| ADAPT | 어느 참고 코드(R-01/R-02/R-03 또는 별도 승인 공식 upstream)를 어떻게 가져와 기존 경계에 맞출지 특정. 새로운 확장 기능에도 적용. 이름이나 아이디어만 참조하는 것을 코드 ADAPT 완료로 표시 금지. |
| EXTEND | KEEP/REUSE/ADAPT로 해결한 기존 경로에 부족한 기능만 추가. 확장 코드도 3개 원본에서 우선 탐색하며 적합한 증분 구현을 재사용/ADAPT한다. REFACTOR는 호환 구조 정리의 보조 판정. |
| NEW | 실제 비교 후 적합한 기존 코드가 없거나 계약·보안·호환상의 차이로 채택 불가할 때에만 최소 신규 작성. 독립 구현 이유/대안 및 실제 caller/검증 경계 필수. 동일 기능의 신규 manager/registry/parser/수집기/실행경로 중복 금지. |
| DEFER/REJECT/BLOCKED/UNKNOWN | 후보의 부적합·권리/접근/검증 차단 또는 미확인 이유와 해소 조건을 기록한다. 권리/안전 차단을 신규 복제 또는 자동 fallback으로 우회하지 않는다. |

R-01 = hasso5703/alzeo (계승 기반); R-02 = TheAwaken1/Spark-Studio (확장 참고); R-03 = mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama (확장 참고). 고정 기준은 [연구 인덱스](../research/README.md) 및 해당 Task의 정확한 source/target pin을 따른다. R-02/R-03 전체 fork/병합이나 신규 외부 의존성 도입을 자동 승인하지 않는다. 두 참고 repo 모두 관련 기능을 대조하며, 미확인/해당 없음도 이유를 명시한다. private mirror의 read-only 접근은 보존 근거이며 권리 증명·자동 최신 동기화·배포 승인이 아니다. 민감 URL/승인 원문/원시 파일 공개 금지.

## ADAPT/ADOPT 및 EXTEND의 필수 추적 형식

각 기능별 실제 계획/SA/근거 문서에 아래 필드를 채우고 기존 근거를 링크한다(미확인은 UNKNOWN, 적용 불가의 이유 필수). 단순 repo 이름/README만으로 READY 불가.

| 필드 | 기록 내용 |
|---|---|
| Task/요구/기능 | 기존 Task·SR·F/CA/시험 ID, 목적 및 기존 caller/권한 |
| 비교/선정 | R-01의 기존 함수와 R-02/R-03의 기능 대조; 선택한 KEEP/REUSE/ADAPT/EXTEND/NEW 및 채택하지 않는 이유 |
| ADAPT 원본 | R-ID, 공개 원본 owner/repo, immutable commit SHA, path, 함수/클래스/구간, blob SHA, 원본 동작/입출력. 비공개 보존본은 R-ID와 pin/path만 기록. 관련 원본 시험 경로·method·blob 또는 미확인 |
| target | 현재 target SHA, 기존 파일/함수/소비자, 원본에서 **그대로 가져올 로직과 변경할 로직**, 제외할 부작용·정책·새 의존성, 단위/계약/오류/호환/migration/rollback |
| 권리/안전 | 파일별 권리·고지·전이 의존성·G1~G8, 외부 자원/UNKNOWN 보호, SOURCE_ONLY·단일 Runtime, 필요한 별도 승인. 조건 미충족 시 BLOCKED 및 독립 범위만 진행 |
| 검증 | 원본의 기존 시험/실기 근거 수준 및 현 플랫폼의 기존 회귀(원본 기대값 유지), 추가 equivalence/negative/source-backed 시험, 실제 실행 명령·환경·결과·정확 SHA/CI. 남은 P9 이관/해소 조건 |
| 상태 | 후보(ADAPT_CANDIDATE), 설계 참고만(DESIGN_REFERENCE), 원문 검토(SOURCE_REVIEWED), 실제 코드 반영(ADAPTED/ADOPTED), 원본 연결·시험 수준 및 남은 미확인/차단. 코드 반영은 실제 diff와 출처 기록으로만 판단. |

예: ADAPT(R-02, runners.py::Runner._llamacpp / _LLAMACPP_SHORT_KEYS) → 기존 llama.cpp renderer와 typed option mapping; short key 및 bool flag 정규화 후보만, 범용 raw flag 전달/별도 실행기는 제외. 정확 pin·blob·현 계약·시험·권리 조건은 [P1 재평가](../audits/P1-P2.2-SOURCE-REUSE-P1.md)에 연결. 후보 표기가 실제 소스 채택을 뜻하지 않는다.

## 실기 제한 환경에서의 검증 전략

원본·참조 프로젝트가 가진 현장 피드백/실기 경험과 기존 소스/시험을 활용해 불필요한 자체 설계와 시험 위험을 줄인다. 그러나 UPSTREAM_REPORTED(원본 주장), SOURCE_REVIEWED(정적 검토), SYNTHETIC_ONLY, SOURCE_BACKED_TEST, PRODUCT_CALLER_CONNECTED, 실제 현 플랫폼 시험 결과를 분리한다. 원본 테스트의 존재만으로 실행 PASS로 기록하지 않으며, 참조 구현의 현장 경험은 현재 GB10/엔진 버전/모델/이미지 조합의 인증을 대체하지 못한다. 코드 재사용의 위험 저감 효과와 통합 검증을 함께 확보한다. 일반 Task는 기존 경량 CI·변경 관련 필수 회귀·안전/권리/Git gate 유지, 전체 CPU/GB10/운영 인증은 기존 P9 및 승인 정책대로 이관한다.

현재 적용: [P1~P2.2 재평가](../audits/P1-P2.2-SOURCE-REUSE-REASSESSMENT.md). 과거 완료/실패/판정 및 체크박스는 보존하고 실제 결함만 좁은 정정 PR로 회수한다. 현재 Task에서 순차적으로 필요한 연결부터 진행한다.

2026-12-20 사용자 정정: 실제 기존 caller와 권한을 먼저 특정하고 원본 또는 참고 구현으로 충족되지 않는 차이가 확인된 경우에만 EXTEND/ADAPT/NEW를 진행한다. 별도 추상화의 모든 Target 투영, 합성 모드·추가 시험 수는 원본 계승 진척률이 아니다. 중복 또는 실제 소비자 부재 시 [보류 및 해소 절차](AUTONOMOUS-DEVELOPMENT.md) 적용. R-01/02/03 선택·권리·검증 및 실제 caller 연결 기준 유지.
