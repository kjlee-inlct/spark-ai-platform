## P0.4-8 업무 등록 (2026-12-12)
사용자 지정에 따라 초기 비교 기록 복원 작업은 [P0.4-8](../plans/P0.4-safety-audit/implement_plan.md)으로 추적한다. 복원 산출물 검증 커밋 ae6169018272c3b738dedbe8d210bf114dc86d76, platform-ci 48931132991 SUCCESS. 이는 최초 기록 복원 범위의 완료이며 P0.5 이후 실제 외부 파일별 검증 또는 운영 수용 완료가 아니다.

## P0.4-8 재점검 A (2026-12-12)
범위: 첨부 최초 분석 기록(2026-12-12 13:37:55 export, 2,209줄) 보존성과 기존 사실의 선별 대조만. C-01~10 신규 상세 분석은 위 연계 Task에서 수행한다. P0.4-1~7 및 후속 계획/판정은 변경하지 않는다. 기존 P0.4-8 DONE은 복원 범위의 판정으로 보존한다.

### 원본 선별 재조회
아래는 기존 인덱스에 기록된 immutable revision에서 이번 직접 조회한 파일이다. 최신 HEAD 재확인 또는 최초 조사 시점과 동일 revision이라는 증거는 아니다. 줄 번호는 이번 반환 본문 기준. 외부 코드 복사 없이 관측만 기록한다.

| 원본 | 파일 | Blob SHA | 확인된 기존 분석 |
|---|---|---|---|
| Alzeo (위 56c3b64...) | [docs/gb10-memory.md](https://github.com/hasso5703/alzeo/blob/56c3b64d7d5c8728bbc2ee8361f7553fef3658d4/docs/gb10-memory.md) | 93362b28c9d3aad6091b0c7af4789a8e90b523ad | L7,31,35: 25~40 GB transient 및 cgroup 한계는 UPSTREAM_REPORTED, 독립 실측 아님 |
| Alzeo | [docs/architecture.md](https://github.com/hasso5703/alzeo/blob/56c3b64d7d5c8728bbc2ee8361f7553fef3658d4/docs/architecture.md) | 2712c15b1689cd14c29933aca0043a4fe9cb987d | L9: 128 GB pool의 18 Lane 교대 설명; 초기 README 21 Lane 주장과 집계 범위/시점 대조 필요, 동일 수치로 확정하지 않음 |
| Spark Studio (위 6062680...) | [oomguard.py](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/oomguard.py) | f2481cf3508b61e2f3d4a4fe0dc44043aecbfec5 | L34,57: protect_self, deprioritize; OOM 우선순위 조정, 메모리 상한 보장 아님 |
| Spark Studio | [recipe_guard.py](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/recipe_guard.py) | 9c456d049c6d5433087a1841afff50ec49357f18 | L40,58,103,121,165,182,193: context 검사, lint, snapshot 조회·복원 함수 존재 |
| Orchestration (위 eb75d14...) | [launch-vllm-auto.sh](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/llama-swap/scripts/launch-vllm-auto.sh) | 59fc57b56de991d621ef7a046221bd71f2273620 | L64~76: 기존 R-03의 주요 기본값 및 KV_DTYPE_BYTES=1 확인; L37~49 override/prelaunch 옵션 설명 |
| Orchestration | [gpu_admission.py](https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama/blob/eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd/LiteLLM/gpu_admission.py) | f48193f2d928137c92a0fc06654e5b20a6ca614f | L11,15,19,81,147: 오류 타입, GPUAdmission, GPULease 존재; 동시성 안전성은 미검증 |

### 보존성 재점검 중 발견한 누락 후보
D-01의 최초 가중치별 정성 점수표, D-04의 설치 Profile 중 Enterprise 및 세부 UI 메뉴, 최초 모델 전환 정책 목록이 축약되어 있다. 기존 결정을 변경하지 않고 해당 문서에 역사적 제안으로 누적할 대상이다. 첨부의 가중 종합 점수는 재계산 검토가 필요하며 원래 기록과 정정값을 분리한다. R-01~03 및 나머지 C/D 전체 보존성 대조는 미완료. 실제 실행/라이선스 감사/함수 전수 감사 NOT_RUN. 

## P0.4-8 재점검 B~E 및 수용 근거 (2026-12-12)
상태: 기존 비교 분석 기록 복원 및 보존성 재검점 완료(SOURCE_ONLY). 최초 수용 ae6169018272c3b738dedbe8d210bf114dc86d76과 이전 재점검 A 기록은 그대로 보존한다. 첨부 export 2,209줄을 검토하고 세 원본의 고정 revision에서 중복 제외 14개 파일을 선별 조회하였다. 당시 미확인 revision, 소스 전체 감사, 수치 독립 재현은 해결된 것으로 간주하지 않는다.

| 재점검 | 산출물 | 검증된 보완 범위 |
|---|---|---|
| B | D-01, D-04 | 최초 가중치 표 및 점수 재계산(74.5/77.5/88.0 일치), 설치 profile·운영 모드·UI·책임 경계 복원 |
| C | R-01~03 | 원본 파일/Blob/줄·함수·기존 수치·제약의 선별 대조 및 보존 |
| D | D-02~03 | 최초 기능 23개 영역의 기존 F01~12 연결, 소스 후보와 원본 근거 연결, 허용 경계 유지 |
| E | C-01~10 | 기존 비교의 누락/축약 기록 복원, 신규 상세 분석이나 설계 결정 없음 |

### 원격 보존성 검증
기준 ae6169018272c3b738dedbe8d210bf114dc86d76, 검증 head 594bc279aaca0e879f1a11f6f2a97c36edd9f465. 두 고정 SHA의 연구 문서 18개 본문 prefix 비교 18/18 일치(기존 끝 공백 제외); 원격 compare 연구 경로 18개 modified, 245줄 추가, 0줄 삭제, 신규/삭제 파일 0. 같은 기간 다른 세션 변경은 이 수치에 포함하지 않으며 덮어쓰지 않았다. [검증 비교](https://github.com/kjlee-inlct/spark-ai-platform/compare/ae6169018272c3b738dedbe8d210bf114dc86d76...594bc279aaca0e879f1a11f6f2a97c36edd9f465). 검증 head의 [platform-ci 48964633856](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/48964633856) SUCCESS; policy job 150601498195의 문서/경로, 정책·구조·링크·인벤토리 회귀, 고정 소스 인벤토리, 명시적 모델 revision 안전 회귀, 변경 소스 문법 검사 성공. p03-runner-probe/history-evidence SKIPPED. 이 기록은 해당 head의 검증이며 본 인덱스 갱신 commit 자체의 CI를 미리 주장하지 않는다.

### 기존 Task 연계 확인 및 해석 보완
동일 검증 head의 task.md와 P0.5~P0.7/P1~P8 계획 11개를 직접 조회했다. 모든 계획에 관련 비교 근거의 후속 검토 체크포인트가 존재한다. 기존 인덱스의 축약 표와 상세 문서의 관련 Task 표기는 역할이 다르므로 아래를 함께 읽는다. 신규 업무 배정이 아니다.

| 범위 | 기존 계획의 후속 체크포인트 |
|---|---|
| P0.5 | R-01~03/D-03 exact revision, license, 파일·함수·줄·의존성 |
| P0.6 | C-01~10/D-01~04 전체 비교 근거와 ADR 정합화 |
| P0.7 | D-02 기능/Task/계약/검증 추적 |
| P1 | C-03/C-07 엔진·Recipe 계약 및 fixture |
| P2 | C-04 엔진별 memory/PLE/ATS; C-03 상세 문서의 P2 연계 유지 |
| P3 | C-05 단일 authority/lease/queue/rollback |
| P4 | C-06 인증/프로토콜/SSE/cancel/lease |
| P5 | C-07/D-03 schema/import/Forge/activation |
| P6 | C-08/C-09 격리 workload/품질/rollback |
| P7 | C-08/C-10 역할/인증/CLI/UI |
| P8 | C-10/D-04 설치·복구·운영 수용 |

C-01의 P1/P3 및 C-10의 P0.4 연계는 기존 상세 문서의 관련성 표시이며 P0.4-8에서 해당 단계의 신규 분석을 완료해야 한다는 뜻이 아니다. C-03은 인덱스의 주 연계 P1 외 상세 문서의 P2, C-07은 주 연계 P5 외 P1 계획에도 명시적으로 연결된다. 계획/Task/ADR을 이 작업에서 변경하지 않았다. 외부 원본 라이선스 전수 감사, 모든 함수/분기 검증, Lane 수량 차이(18/21)의 해소, 성능 조건 전수 확인, 실제 DGX 실행은 미완료 또는 NOT_RUN으로 후속 관련 Task에 유지한다. P0.4-8 문서 복원 수용 범위에 한하여 완료; P0.4-1~7 수용 및 상위 P0.4 종료와 별개. PR #5 Draft/MERGE_HOLD 및 P0.5 착수 보류 유지.

## 상위 감사 종료 상태 (2026-12-13)
P0.4 8/8 문서 수용 완료. 현재 통합 상태는 [CURRENT](../workflow/CURRENT.md)와 원격 PR #5를 기준으로 한다. 위 과거 MERGE_HOLD는 당시 기록이다. 외부 revision/license/성능 및 상세 소스 검증 한계는 그대로 유지하며 P0.5 이후는 착수 승인 전 진행하지 않는다.

## 외부 저장소 지속 갱신 관리 (2026-12-15 사용자 요청)
[UPSTREAM-POLICY](../UPSTREAM-POLICY.md)의 원본 및 참고 저장소 신규 commit 절차를 R-01~03 모두에 적용한다. 위 역사적 관측 SHA는 현재 HEAD나 전수 검토·채택 경계가 아니다. Alzeo만 계승 baseline이며 Spark Studio/Orchestration Stack은 기능 연구 및 권리 확인된 선별 반영 대상이다. 변경된 근거를 해당 R/C/D 상세 문서 및 F/SA/Task에 누적하고 P0.8의 공통 추적 인덱스에서 저장소별 SHA, 판정, 보류, 실제 반영 및 검증을 분리한다. 기존 기록·권리 제한 유지. 신규 원본 조회/포팅/자동화 미실행.

## 원본 보존 근거 보강 (2026-12-15)
[원본 소스 보존·복원 정책](../workflow/UPSTREAM-SOURCE-PRESERVATION.md)으로 P0.4-8의 연구 기록과 P0.5 pin/notice 및 실제 원본 객체 보존을 구분한다. Alzeo 계승 baseline은 존재하나 비교 Alzeo 및 R-02/03의 독립 mirror/bundle/복원 근거는 미확인. P0.8의 기존 단계에서 접근·보존/복원 상태·권리 및 비교 기준을 평가한다. 과거 연구 기록/고정 SHA·제한 보존, 실제 복제/복원 NOT_RUN.

## P0.8-1 신규 원본 관측 (2026-12-15)
[입력 기준선 및 선행 수용 근거](../audits/P0.8-BASELINE-ACCEPTANCE.md)에서 실제 원본 main 3/3 조회값과 기존 보존 기록을 대조했다. R-01 비교 pin 이후 SHA 변경, R-02/03 동일. 변경 상세 분석은 P0.8-2이며 기존 권리·복원 제한 유지.

2026-12-15 P0.8-2: [고정 R-01 변경 영향 및 정합성 수용](../audits/P0.8-CONSISTENCY-REVIEW-B.md), 24개 변경 경로/5 후보/4 검토 항목. 기존 R/C/D와 F 추적 보존, 채택/포팅 미실행. 다음 -3에서 차단 분류.

2026-12-18 원본 계승·확장 및 참고 선별 반영: 기존 R/C/D 근거를 재활용하여 [자율 개발 3절](../workflow/AUTONOMOUS-DEVELOPMENT.md) 및 [5R](../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-REASSESSMENT.md)의 실제 구현 판단에 연결한다. 기존 분석·권리·실패 보존.

2026-12-18 5R-1C 참고 구현 비교: [상세](../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R1C-REFERENCE-ADOPTION.md). R-02 고정 실제 runner/recipe/registry/Forge/guard와 Alzeo 실행/등록 경계 대조. R-03 현재 접근 404 및 historical 근거/사용자 보고 MIT 허가/G7/B02 보존, 신규 채택 BLOCKED. 계획용 비교 범위 완료, 실제 구현/실행/권리 해제 아님. 다음 5R-2A.

2026-12-18 5R-2A [P1 계약 및 최소 보강](../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2A-P1-CONTRACT-AND-LEGACY.md), [실제 계승 수용 계획](../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2A-P1-LEGACY-ACCEPTANCE.md). 원본·참고 비교를 P1 gap/대표 시험·후속 책임에 연결, 채택·실행 없음. 다음 5R-2B.

2026-12-18 5R-2B1 [P2 자원](../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B1-P2-RESOURCES.md)/[P3 Runtime](../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B1-P3-RUNTIME.md) 9개 child 계획 대조, SA-02/04/05/06 및 C-04/05 기존 근거·44/44 참조 blob 일치, R-02 ADAPT 후보/R-03 접근·권리 차단 유지. 실제 채택/시험 없음; 다음 P4/P5.

5R-2B2 [P4](../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B2-P4-GATEWAY.md)/[P5](../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B2-P5-REGISTRY.md): 고정 참조 24+12 일치, 계획만 완료, R-03 차단 유지.

5R-2B3 [P6](../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B3-P6-LAB.md)/[P7](../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B3-P7-COCKPIT.md): 39+16 참조 일치, 계획만.
