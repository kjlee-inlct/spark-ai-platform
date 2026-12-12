# D-03 - 소스 재사용 후보 및 허용 경계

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
