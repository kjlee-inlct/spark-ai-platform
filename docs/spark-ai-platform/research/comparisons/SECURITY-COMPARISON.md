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

## P0.4-8 재점검 E — 최초 비교 기록 보존 (2026-12-12)
출처: 첨부 최초 DGX Spark 비교 분석 export 및 앞선 R/D 복원 기록. HISTORICAL_REVIEW 또는 DESIGN_PROPOSED(제안), 명시된 원본 수치는 UPSTREAM_REPORTED. 신규 상세 분석·시험·채택 결정 없음.

최초 첨부 3.7/4.9/5.4/11절의 운영 경계 보존: Studio 기본 dashboard 인증 없음 및 외부 접근 노출, Alzeo 설정/HF cache/PLE/systemd/sudoers 및 도구 설치 경로, Orchestration Docker socket 및 직접 API 경로의 우회 위험. 최초 설치 전 점검 범주(GPU/driver, GB10 addressing mode, UMA, storage, Docker, 네트워크 서비스, 기존 NVIDIA/AI 서비스, 사용자 등록 상태)는 과거 제안이며 이번 실기 점검이나 명령 실행 아님. 실제 P0.4 감사 판단은 SA 및 위험 등록부가 기준이고 본 복원은 그 상태를 바꾸지 않는다. 후속 P7/P8 보안·운영 시험 유지.
