# D-03 - 소스 재사용 후보 및 허용 경계

**최신 실행 해석(GOV-04):** 아래 초기 제안/비교표는 HISTORICAL_REVIEW 또는 목표 설계 이력. [ADR-0001](../../adr/ADR-0001-ALZEO-BASE.md), [원본·참고 재사용](../../workflow/REFERENCE-REUSE-STANDARD.md), [Phase 융합 수용](../../workflow/PHASE-FUSION-ACCEPTANCE.md), [G1~G8](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [P9 정책](../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md)이 우선한다. 독립 저장소는 Alzeo 누적 패치 기반이며 greenfield 또는 F04/R09 독립 구현 강제를 뜻하지 않는다. 참조 원문/권리/실제 caller를 우선; R-03 G7 차단 유지. 초기 P8 실기/운영 수용 표현은 P8 준비와 별도 승인 P9 실제 실행으로 구분한다. 원래 F/Task/시험/표는 보존.

- 상태: ACTIVE (초기 비교 기록 복원; 외부 소스 재감사 미완료)
- 관련 Task: P0.5, P0.6
- 복원 기준: 2026-12-12, 최초 프로젝트 선정 대화의 보존된 분석 기록. 정확한 당시 외부 revision/줄 범위가 없는 내용은 HISTORICAL_REVIEW로 한정한다. 신규 실행 시험 NOT_RUN, 운영 NOT_CERTIFIED.

| 원본 | 경로/기능 후보 | 초기 판정 | 필요한 근거 |
|---|---|---|---|
| Alzeo | Lane scripts, systemd templates, installer/update/uninstall | KEEP/ADAPT 후보 | inherited MIT/기능/호출권한 |
| Alzeo | lifecycle.py, keepalive-proxy.py | EXTEND/REFACTOR 후보 | state/auth/SSE/ownership 회귀 |
| Alzeo | ckpt-fetch.py, gguf-fetch.py, engine preflight/ATS | KEEP/ADAPT 후보 | revision/hash/PLE/경계 |
| Alzeo | cockpit, diagnostics, bench, tests | KEEP/EXTEND 후보 | 안전/호환/검증 |
| Spark Studio | forge.py, registry.py, recipe_guard.py | MIT 감사 후 ADAPT 가능 | 실제 license/commit/파일/의존성 |
| Spark Studio | bench.py, benchy.py, tooleval.py, taskbench.py | 감사 후 ADAPT 가능 | fixture/벤치 조건/데이터 |
| Spark Studio | agents.py, recipe_brain.py, agentlab.py | 격리 제안 기능 후보 | terminal/CLI/로그 권한 분리 |
| Spark Studio | oomguard.py, recovery.py, doctor.py | 설계 및 감사 후보 | 실제 소유권/권한/복구 |
| Orchestration Stack | gpu_admission.py 및 hooks, launcher, recipe import | DESIGN_ONLY / 코드 복사 BLOCKED | 라이선스 원문 및 명시적 허가 없으면 독립 구현 |
| 공식 upstream | LiteLLM, llama-swap, SparkRun, engines | DEPENDENCY 후보 | 개별 라이선스·버전·보안·호환 |

P0.5에서 각 후보에 immutable revision, source path/blob/줄, SPDX/notice, 수정 내용, dependency/assets/model terms, test evidence를 기록한다. 원본 전체 복사나 고유 소스 표현 재현을 허용하지 않는다. 이 문서는 승인 목록이 아니다. [원본 출처](../../SOURCE-PROVENANCE.md), [라이선스](../../THIRD-PARTY-LICENSES.md), [SA-10](../../audits/source-analysis/SA-10-PROVENANCE-LICENSE.md).

## P0.4-8 재점검 D — 기존 재사용 후보 경로와 확인 근거 연결 (2026-12-12)
출처: 첨부 최초 분석 2.3/2.5/2.6/3.3/3.6/4.8절 및 13:49 응답의 라이선스·통합 제안. 기존 후보를 구체화할 뿐 파일별 허용 확정은 P0.5에 남긴다.

| 원본 | 기존 후보의 구체 경로 또는 식별자 | 참조 및 한계 |
|---|---|---|
| Alzeo | dashboard/lifecycle.py: derive_state, parse_boot_log, eta_for, pool_shortfall | [R-01](../repositories/ALZEO-ANALYSIS.md)의 재점검 C: blob 및 선언 위치 확인, 내부 전체 계약 미감사 |
| Alzeo | servers/keepalive-proxy.py, lanes/engine-preflight.sh, lanes/flash-ats-check.sh, lanes/ckpt-fetch.py, lanes/gguf-fetch.py | R-01 기존 경로 후보, 이 재점검에서 해당 파일의 신규 재사용 허용 판단 없음 |
| Studio | oomguard.py: protect_self, deprioritize; recipe_guard.py: lint, snapshot_file, file_snapshot_restore | [연구 인덱스](../README.md)의 재점검 A: blob 및 선언 위치 확인 |
| Studio | recovery.py: clear_finished_runs, clean_containers, reset_registry, wipe_db | [R-02](../repositories/SPARK-STUDIO-ANALYSIS.md)의 재점검 C; prefix/confirmation만으로 소유권·안전 완전성 입증 불가 |
| Studio | server.py, runners.py, docker_recipe.py, engine_images.py, forge.py, recipe_brain.py, registry.py, recommend.py, agents.py, agentlab.py, hermes_terminal.py, bench.py, benchy.py, tooleval.py, taskbench.py | R-02 최초 파일 지도. 실제 재사용 대상 확정 및 의존성·자산 라이선스 확인은 후속 |
| Orchestration | LiteLLM/gpu_admission.py: GPUAdmission, GPULease; LiteLLM/gpu_priority_hook.py, headroom_hook.py, complexity_hook.py, priority_hook.py, pin_guard.py | [연구 인덱스](../README.md)의 재점검 A에서 admission 선언 확인; hooks는 최초 경로 후보, 직접 코드 복사 BLOCKED |
| Orchestration | llama-swap/scripts/launch-vllm-auto.sh, guard-large-model.sh, guard-flashnext-memory.sh; scripts/recipe_tool.py: build_block_from_sparkrun, apply_stack, cmd_import_sparkrun; scripts/recipe.sh, pin-model.sh | [R-03](../repositories/ORCHESTRATION-STACK-ANALYSIS.md)의 재점검 C에서 launcher 및 converter 확인; 나머지는 역사적 후보, 모두 DESIGN_ONLY |

공식 LiteLLM/llama-swap/SparkRun의 별도 upstream 의존성 검토와 Orchestration 프로젝트 소스 재사용은 구분한다. 이 표의 식별자는 원본 탐색 및 후속 근거 추적용이며 구현·복사 권한을 부여하지 않는다. MIT 메타데이터와 개별 파일/의존성/모델/자산의 실제 라이선스 조건 역시 구분한다. 실행 및 라이선스 전수 감사 NOT_RUN.


## 2026-12-13 P0.5 — MIT 개별 허가 확인
사용자는 Orchestration Stack 개발자가 전체 재사용을 MIT 조건으로 허가했다고 명시했다 (USER_REPORTED_AUTHOR_PERMISSION). 공개 저장소의 라이선스 metadata는 null이고 고정 revision eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd의 LICENSE 조회는 404, recursive tree 138항목/truncated=false에서 LICENSE/LICENCE/COPYING/NOTICE/COPYRIGHT 이름은 발견되지 않았다. 공개 라이선스 게시와 개별 허가를 구분한다. 기존 DESIGN_ONLY/SOURCE_COPY_BLOCKED 판정은 이 신규 근거에 따라 권리자가 소유한 코드에 한해 MIT 재사용 후보로 대체한다. 승인 원문 및 권리자 범위는 직접 검증되지 않았으므로 실제 복사·공개 배포 전 보존된 허가 원문, 저작권자와 MIT 고지, 파일별 제3자 권리 및 출처를 확인한다. 독립 구현은 선택지이며 강제하지 않는다. 기술 채택은 P0.6 이후, 제품 변경 없음. 기존 분석 및 판정 이력 보존.


2026-12-13 P0.5-1 부분 대조 A: 입력 4bb69b4cd672a5d2a56d2d019c2028a349727109, PR #6 OPEN Draft, platform-ci 49002995392 SUCCESS. 외부 고정 revision 18개 파일(각 원본 6개)의 blob/선언 행/직접 import 근거 기록. 전체 함수 및 파일별 권리 감사 아님. 0/8 유지. 다음 Studio benchmark/agent/engine 및 Orchestration launcher/guard/recipe 후보, Alzeo 기존 SA 범주 대조. 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED.
[감사 상세](../../audits/EXTERNAL-SOURCE-AUDIT.md).


2026-12-13 P0.5-1 부분 대조 B: 입력 2fe61dde642725688bc703e3a233a7d4a6d115ba, CI 49003260572 SUCCESS, PR #6 Draft. Studio 잔여 명시 후보 13개 조회 및 선언/선별 import/Blob 기록, 누적 31개(Alzeo 6/Studio 19/Orchestration 6). 사용자 지시: 각 부분 종료마다 상세 근거·잔여 파일·재개 위치를 동일 커밋에 기록. 다음 Orchestration launcher/guard/recipe 6개(정확한 목록은 감사 상세), 이후 Alzeo 범주별 SA 대조. 0/8 유지; 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED.


2026-12-13 P0.5-1 부분 대조 C: 입력 e00de22205d5b904e0147253ef7e774ecccddd0f, CI 49003725910 SUCCESS, PR #6 Draft. Orchestration 잔여 6개 고정 revision 본문/Blob/선별 선언·명령 근거 기록. 누적 명시 후보 37/37 (Alzeo 6/Studio 19/Orchestration 12), 전체 함수/권리/의존성 수용 아님. 다음 Alzeo installer/Lane/systemd/diagnostic/bench/tests 기존 SA-01/02/04/05/08/09 근거 대조 및 단계 1 수용 조건 확인. 상세 감사 문서에 재개 위치 보존. 0/8 유지, 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED.


2026-12-13 P0.5-1 부분 D 및 단계 1 수용: 입력 b9677a1ac523ffe594f70d2769519603d4dfb104, CI 49003978283 SUCCESS, PR #6 Draft. Alzeo 계승/외부 비교/프로젝트 tree 3개 대조, R-01 명시 22개 경로 기준선/프로젝트 blob 22/22 동일, 7개 SA 상세 근거 연결, 추가 5개 직접 조회(Studio hostinfo/vitals/db/sparkrun_service, Alzeo sudoers 시험). A–D 누적 42개 고유 직접 조회. 단계 1 비교 근거 범위 DONE, 1/8; 파일별 권리/전이 의존성 및 미확인 경계 유지. 다음 P0.5-2 SA-10 실제 출처·이미지·pin·라이선스 근거 누적. 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED.

## 2026-12-14 최신 분류
[단계 5 등록부](../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-5.md)를 최신 후보 분류 기준으로 사용한다. 초기 표의 역사적 판단과 사용자 보고 MIT 허가 근거는 보존한다. 신규 실제 채택/복사/배포 승인은 아니다.

## 2026-12-18 후보에서 구현 판단으로 연결
D-03 기존 후보·권리 제한 보존. [자율 개발 3절](../../workflow/AUTONOMOUS-DEVELOPMENT.md)에서 exact source/caller/시험·차이로 기능별 KEEP/REUSE/REFACTOR/EXTEND/ADAPT/ADOPT/NEW/DEFER/REJECT/BLOCKED/UNKNOWN를 선택한다. NEW/추상화는 기존 구현으로 해결하지 못한 이유·대안·최소 변경·실제 연결 필수. [5R](../../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-REASSESSMENT.md). R-03 G7/접근 UNKNOWN/B02 유지.
