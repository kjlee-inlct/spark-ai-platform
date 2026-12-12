# C-10 - 보안·권한·운영 비교

- 상태: ACTIVE (초기 비교 기록 복원; 외부 소스 재감사 미완료)
- 관련 Task: P0.4, P7, P8
- 복원 기준: 2026-12-12, 최초 프로젝트 선정 대화의 보존된 분석 기록. 정확한 당시 외부 revision/줄 범위가 없는 내용은 HISTORICAL_REVIEW로 한정한다. 신규 실행 시험 NOT_RUN, 운영 NOT_CERTIFIED.

| 경계 | Alzeo | Spark Studio | Orchestration Stack |
|---|---|---|---|
| API | auth, loopback engine | dashboard 기본 auth 없음 | LiteLLM 구성/검증 필요 |
| host 권한 | systemd, sudoers, docker group | 사용자 shell/agent | Docker socket, host IPC |
| 모델 무결성 | image digest/checkpoint revision | Registry/heuristic/snapshot | import/compose config |
| cleanup/recovery | Lane/service inventory | prefix/confirmation | container lifecycle |
| 외부 요청 | 다운로드/업데이트/relay | 모델 검색, 외부 Agent CLI | upstream/recipe/LLM routes |

신규: local bind 기본, 별도 auth/role/CSRF, structured commands/allowlist, journal/ownership proof, 보호 자원, stale fail-closed, minimal secret access, immutable revision, signed/verified receipt 검토. prefix/port/name은 소유권 증명이 아니다. Docker socket이나 sudo가 있는 서비스를 외부 공개하지 않는다. Agent 로그는 redaction, 외부 CLI/명령/권한은 별도 승인. 모델·이미지·데이터 라이선스 별도 검토.
실제 P0.4 위험 목록과 수정 여부는 [SA 인덱스](../../audits/source-analysis/README.md) 및 현재 Task 근거가 기준이며 이 비교 기록이 그 판정을 대체하지 않는다. 운영 승인 없음.
