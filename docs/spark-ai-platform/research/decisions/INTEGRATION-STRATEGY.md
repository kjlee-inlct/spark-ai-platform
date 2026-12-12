# D-04 - 점진 통합 전략 및 검증 로드맵

- 상태: ACTIVE (초기 비교 기록 복원; 외부 소스 재감사 미완료)
- 관련 Task: P0.6, P0.7, P1~P8
- 복원 기준: 2026-12-12, 최초 프로젝트 선정 대화의 보존된 분석 기록. 정확한 당시 외부 revision/줄 범위가 없는 내용은 HISTORICAL_REVIEW로 한정한다. 신규 실행 시험 NOT_RUN, 운영 NOT_CERTIFIED.

## 경계
단일 Runtime Manager; Registry/Recipe, Engine Adapter, Resource Manager, Scheduler/Journal/Lease, Gateway 및 개발/UI/운영 모듈 분리. Manual exclusive 기본, 자동 기능은 별도 수용 후 활성화. native gateway 기본, 선택적 LiteLLM, llama-swap은 통제된 adapter만. 기존 Lane/서비스 경로와 신규 core/engines/gateway/registry/development/integrations/deploy/tests 구조는 점진 migration(실제 디렉터리 생성 계획, 현재 존재 보장 아님).

## 단계 및 수용
| Phase | 목표 | 증거 |
|---|---|---|
| P0 | 인벤토리/CI/권한/출처·비교/ADR/범위 | 소스 감사, 위험, 추적성 |
| P1 | universal recipe + engine adapter | schema/digest/두 fixture |
| P2 | resource/storage/PLE/ATS | fake stale/pressure/release |
| P3 | lifecycle/orchestration | journal/lease/crash/race |
| P4 | gateway/protocol | auth/SSE/cancel/guard |
| P5 | registry/Forge/import | provenance/atomic/negative |
| P6 | bench/AI lab | workload/품질/격리·rollback |
| P7 | cockpit/CLI/profile | role/CSRF/UI |
| P8 | installer/release/운영 수용 | 안전 migration/backup/restore 및 승인된 GB10 시험 |

초기 단일 GB10 128GB, 64GB/멀티노드 별도 검증. 설치 profile Minimal/Standard/Multi-Model/Developer/AI Lab/Full/Custom 제안. 운영 실기와 전체 CPU 회귀는 일반 PR Merge와 구분하고 실제 인증 범위만 주장한다.
실행 전환 preflight/drain/stop/release/start/health/generation/ready, failure rollback or BLOCKED. 각 모듈의 재사용/대체는 원본 기능 회귀와 소유권 테스트로 확인한다. [채택 추적표](FEATURE-ADOPTION-MATRIX.md), [기존 로드맵](../../PROJECT-ROADMAP.md), [아키텍처](../../ARCHITECTURE.md).
