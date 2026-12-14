# Integration matrix — design candidates

| Feature | Reference | Target approach | Gate |
|---|---|---|---|
| Installer, pinned lanes | Alzeo | compatibility adapter, preserve existing scripts | P0/P1 |
| Lifecycle and cockpit | Alzeo dashboard/lifecycle.py | extract states, single authority | P1/P3 |
| PLE and ATS | Alzeo lanes/flash-ats-check.sh and flash docs | per-engine resource preflight | P2 |
| Download integrity | Alzeo ckpt-fetch.py, gguf-fetch.py | storage manager and immutable receipts | P2/P5 |
| Keepalive, API guards | Alzeo servers/keepalive-proxy.py | native gateway compatibility | P4 |
| Admission, priority, pin, TTL | Orchestration Stack | independent implementation, no source copy pending permission | P3 |
| Adaptive memory | Orchestration Stack design + Alzeo measurements | per-engine fixed/adaptive/profiled policy | P2 |
| LiteLLM / llama-swap | official upstreams | optional gateway/adapter, never second GPU authority | P3/P4 |
| Forge, registry, SparkRun | Spark Studio forge.py, registry.py | audited MIT reuse or adapter | P5 |
| Auto-Fix / Optimize | Spark Studio agents.py, recipe_brain.py | isolated proposal and controlled bench loop | P6 |
| Bench and tool eval | Spark Studio bench.py, benchy.py, tooleval.py; Alzeo bench/ | comparable workload and quality checks | P6 |
| Doctor, recovery | Spark Studio doctor.py, recovery.py; Alzeo existing diagnostic tools | read-only doctor and owned-resource recovery | P0/P2/P8 |
| UI profiles | both MIT projects | Alzeo UI base, beginner/advanced | P7 |

Exact external revision and source-level reuse decisions remain pending. No independent manager may start GPU jobs outside Runtime Manager. Existing upstream paths are reference points, not confirmation that all advertised features pass.

## 상세 비교 근거 및 추적성 (2026-12-12)
[외부 비교 분석](research/README.md), [기능 채택 추적표](research/decisions/FEATURE-ADOPTION-MATRIX.md), [소스 재사용 후보](research/decisions/SOURCE-REUSE-CANDIDATES.md)를 연결한다. 위 초기 통합 계획은 보존한다. 원본별 상세 근거, 수치의 조건, 미채택 이유 및 검증 과제를 별도 문서에서 관리한다. P0.5 exact source/license, P0.6 ADR, P0.7 Task/시험 연결은 아직 미완료.

## P0.4 감사 연계 (2026-12-13)
[위험 등록부](audits/RISK-REGISTER.md)의 88개 위험 및 책임 Task, [재사용·재설계 매트릭스](audits/REUSE-REFACTOR-MATRIX.md)의 조건부 후보를 기존 후속 계획에서 참조한다. 신규 채택 결정, ADR, 시험 또는 구현 완료를 주장하지 않는다.


## 2026-12-13 P0.5 — MIT 개별 허가 확인
사용자는 Orchestration Stack 개발자가 전체 재사용을 MIT 조건으로 허가했다고 명시했다 (USER_REPORTED_AUTHOR_PERMISSION). 공개 저장소의 라이선스 metadata는 null이고 고정 revision eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd의 LICENSE 조회는 404, recursive tree 138항목/truncated=false에서 LICENSE/LICENCE/COPYING/NOTICE/COPYRIGHT 이름은 발견되지 않았다. 공개 라이선스 게시와 개별 허가를 구분한다. 기존 DESIGN_ONLY/SOURCE_COPY_BLOCKED 판정은 이 신규 근거에 따라 권리자가 소유한 코드에 한해 MIT 재사용 후보로 대체한다. 승인 원문 및 권리자 범위는 직접 검증되지 않았으므로 실제 복사·공개 배포 전 보존된 허가 원문, 저작권자와 MIT 고지, 파일별 제3자 권리 및 출처를 확인한다. 독립 구현은 선택지이며 강제하지 않는다. 기술 채택은 P0.6 이후, 제품 변경 없음. 기존 분석 및 판정 이력 보존.

## 2026-12-14 P0.5-7 권리 게이트 연결
[단계 5 후보 분류](audits/EXTERNAL-SOURCE-AUDIT-P0.5-5.md), [단계 7 통합 추적](audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md)를 최신 권리 경계로 적용한다. 초기 표는 역사적 설계 후보로 보존한다. Admission/priority 등의 독립 구현은 선택지이며 Orchestration R09 조건부 재사용도 G7 충족 시 검토 가능하다. 실제 기술 선정은 P0.6, Task/시험 연결은 P0.7. 두 분기 전체 merge 금지 및 단일 Runtime Manager 권한 유지.

## P0.6 — 비교 근거에서 ADR 입력으로 (2026-12-14)

입력 develop `ea0a534ed7cfb1b5827928dd85196ca53e64645f` (PR #6 MERGED, push CI 49203048971 SUCCESS). 기존 C/D 연구 원문 및 6개 계약 초안과 [P0.5-7 권리 추적](audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md)을 대조했다. 아래 ADR 번호는 계획상 예정 식별자이며 실제 ADR 파일·Lane 맵은 아직 작성하지 않았다. 기술 방향의 비교 입력으로만 사용한다. 원문 revision은 위 입력 SHA로 고정한다.

| 근거 | 채택/제외 방향 | 기능 ID | 예정 ADR 번호 |
|---|---|---|---|
| [C-01](research/comparisons/ARCHITECTURE-COMPARISON.md) | 기존 Lane 계승 및 단일 제어 계층; 개발 도구 분리 | F01/F03/F04/F12 | 0001/0002 |
| [C-02](research/comparisons/FEATURE-COMPARISON.md) | 기능별 선택적 통합, 전면 합병 제외 | F01~F12 | 0001~0004 |
| [C-03](research/comparisons/ENGINE-COMPARISON.md) | 엔진별 adapter와 명시 capability; Ollama 실지원 미확인, 모델·이미지 pin 별도 | F01/F02 | 0001/0003 |
| [C-04](research/comparisons/RESOURCE-MANAGEMENT-COMPARISON.md) | GB10 통합 메모리 fixed/adaptive/profiled, stale·unknown fail-closed; upstream 수치 일반화 금지 | F02/F04 | 0002/0003 |
| [C-05](research/comparisons/ORCHESTRATION-COMPARISON.md) | Runtime 단일 권한, manual/exclusive 기본, lease/queue/TTL; R09 조건부 및 G7 유지 | F03/F04/F06 | 0002 |
| [C-06](research/comparisons/GATEWAY-COMPARISON.md) | native proxy 우선, 프로토콜 분리, auth/cancel/SSE; LiteLLM 선택적, 제2 실행 권한·Enterprise 제외 | F05/F06 | 0002/0004 |
| [C-07](research/comparisons/RECIPE-REGISTRY-COMPARISON.md) | immutable recipe, 구조화 argv, digest·신뢰 검증·원자적 활성화 | F07/F01 | 0003 |
| [C-08](research/comparisons/DEVELOPMENT-TOOLS-COMPARISON.md) | Lab 격리·Auto-Fix proposal-only·역할별 UI; 무제한 shell 제외 | F08/F09/F10 | 0002/0003/0004 |
| [C-09](research/comparisons/BENCHMARK-COMPARISON.md) | 동일 workload·품질·조건 및 증거 기록; 단일 TPS 인증 제외 | F08 | 0003 |
| [C-10](research/comparisons/SECURITY-COMPARISON.md) | 소유권 검증·auth/role/CSRF·복구·별도 운영 승인; 이름/포트만으로 소유권 추정 금지 | F05/F10/F11/F12 | 0001/0002/0004 |
| [D-01](research/decisions/BASE-PROJECT-SELECTION.md) | Alzeo 기준선·이력 보존, 선택적 호환 계승 | F01/F12 | 0001 |
| [D-02](research/decisions/FEATURE-ADOPTION-MATRIX.md) | 기존 F01~F12 보존, 후속 Task/시험 매핑 P0.7 | F01~F12 | 0001~0004 |
| [D-03](research/decisions/SOURCE-REUSE-CANDIDATES.md) | R/I/D/B 24개 최신 분류 및 G1~G8 우선; 실제 채택 미승인 | F01~F12 | 0001~0004 |
| [D-04](research/decisions/INTEGRATION-STRATEGY.md) | 기존 동작 보존형 단계 이전, 전환·rollback 설계는 후속 단계 | F01~F12 | 0001~0004 |

ADR-0001 Alzeo 기반, ADR-0002 단일 실행 권한, ADR-0003 범용 Recipe, ADR-0004 Gateway. Migration은 네 ADR의 교차 경계로 다루며 단계별 이전·rollback은 계획의 기존 6번째 체크리스트에서 확정한다. C/D 14개 입력은 연결했으나 F별 상세 채택 결정 및 실제 ADR 참조는 미완료이므로 첫 체크리스트 OPEN 유지. R/I/D/B 개별 게이트와 BLOCKED 우선 규칙은 P0.5-7의 기존 등록부가 권위 있다. 실제 채택·권리·기능 수용 PASS 없음. 역사적 분기 전체 merge 금지.
