# P2 → P3 실제 입력 기반 계획 평가

2026-12-27 KST / SOURCE_ONLY / P2.4 PR #17. 입력 `16744e3707597e39438046f01705eaffc9cb82a3`, tree `42d258defc5a7e25f12f06938f92530da17f04ab`. P2.4 check 4까지 source 범위 완료, exact 이관 CI 52053851795 SUCCESS 36/36, 최종 통합 전. [P2.3 범위 처분](../P2.3-ple-storage/SOURCE-SCOPE-DISPOSITION.md), [P2.4 이관](CHECK-4-P9-HANDOFF.md), [P3 기존 계획](../../P3-orchestration/implement_plan.md), [P3.1 계획](../../P3-orchestration/P3.1-runtime-journal/implement_plan.md).

## 실제 P2.4 입력과 P3 기존 계획의 차이

P2.4 diff는 시험/문서/CI만 해당. 기존 Alzeo 제품 경로는 유지. P3.1의 이전 7개 fixed source rows를 현재 Git blob과 실제 지정 구간에서 대조: 2 SAME/5 CHANGED. 기존 원본 blob/줄 번호는 역사적 근거이며 current caller evidence로 덮어쓰지 않는다.

| 기존 경로 / 현 blob | 현재 확인 / 판단 |
|---|---|
| dashboard/lifecycle.py `2961937f14f705d81efedcb80027a41c24d34a10` CHANGED | derive_state L547–595 및 blocked_reasons L654, 상태 및 orphan/failed/starting/health 판단; stopped 표시를 authority release로 승격 금지 |
| dashboard/cockpit.py `73e9a8d5d3e069337ce0866b845849925b88f82b` CHANGED | LIFE_LOCK L310/JOB_LOCK L6068, start_action L9197–9270, 기존 enum 검증, gate/argv/Thread dispatch 순서 유지; process-local lock은 cross-process durable fence 아님 |
| lanes/lanes.sh `419b14aa4a039cf9966b7c3f5d6a894e39ea7cb5` CHANGED | L1360–1430 install-running PID/start marker와 stale/부모 탐색; 기존 marker 호환 우선, durable lease와 동일시 금지 |
| systemd/qwen38-sglang.service.template `8def25df64d5b5d9a3f0b2c32ed69de98c0a6305` SAME | L10–23/81–82 Conflicts/After/preflight, docker rm/stop 이름 기반, Restart=always; 실제 전환·권한 변경 금지 |
| lanes/run.sh `78b89624a493a9bf4d19780db0be6f27c0b77b2f` SAME | L120–151 직접 CLI GPU/포트 검사와 실행, SMI 실패 빈 결과 가능; 기존 직접 진입점의 실제 경합 검토 필요 |
| dashboard/registry.py `18aa490595fb779b499d956a4e1372e7853600f7` CHANGED | L312 scan_hf_cache, L503/640 삭제 계획, L778 apply_repo_deletion, 변경된 unknown/partial 경계 보존; artifact writer/reader/ref 책임 P5/P8 및 단일 authority와 대조 |
| lanes/engine-preflight.sh `0c094bf43729ae76a727399c3b5fa450aec2233d` CHANGED | L152–241 holder/unknown/invalid 회계 및 driver refusal; 기존 반환 및 gate 보존, rc0≠stable durable settlement |

위 7 경로는 P3.1의 최초 review 선택 범위이며 전체 caller/모든 lane/참고 repo 감사 완료가 아니다. 기존 [P3 원본 게이트](../../P3-orchestration/SOURCE-REFERENCES.md), [P3 소유권 위험](../../P3-orchestration/P3-RISK-TRACE.md)와 연계. R01/R02 현재 Task 체크 1의 실제 제한 확인과 R03 404/UNKNOWN을 보존; P3 actual 첫 체크에서 R01~03 해당 구간/실제 호출·시험 재대조, 미검증 참고 코드 편입 금지.

## 최소 실제 소비 포트 / 계획 보강

- **존재:** `core/resources/observation_ports.py`, `collection.py`, `ownership.py`, `freshness.py`, `memory_estimate.py`, `memory_types.py` 등 read-only/synthetic evidence 계약; 기존 legacy preflight/registry/lifecycle/marker를 보존. typed ResourceEstimate/ResourceSnapshot은 실제 reservation authority가 아니다.
- **미존재:** P3.1 계획의 P2 예정 `core/resources/admission_ports.py`, `reservation.py`, `release.py` 및 actual composed decision/CAS/settlement; P2.2 D1~D5 HOLD. 파일명 선결/임의 신규 독립 P2 manager 구현을 금지한다. 소스 및 기존 caller 차이를 먼저 대조해 실제 필요한 최소 계약·기존 구현 확장/명시 NEW 근거를 P3.1~3.3에서 결정.
- P3.1: single durable authority/identity/revision/intent/lease가 실제 기존 UI·CLI·unit path를 어떻게 조정하는지 review. RL-01/02/04, RA-03/04/06/07 및 협력 PS-08/RL-03/05; 설계 결과 전 기존 운영 권한 불변, 별도 writer 금지.
- P3.2: P3.1의 승인/authority 계약 기반 existing preflight/drain/stop/health/unknown path 대조; stable distinct observation/reassessment/settlement 및 RA-05/07을 실제 필요한 좁은 계약으로, P3.3 concrete import 없이 설계. no blind retry/foreign stop.
- P3.3: 기존 proxy/queue/lifecycle gate와 P2.2 HOLD 재검토; RA-01/02 composed admission 및 PS-01/02/08 해결 조건 검토. P3.1 단일 writer를 확장하며 독립 queue writer 금지.
- P3.4 pin/TTL은 release 권한 아님; P3.5 복구·경합 수용은 실제 선행 구현/검증 바탕. P5/P8 artifact/reader/root/quota/recovery 권리 및 P9 actual proof는 앞당기지 않음.

## 판정

계획 **CHANGE_REQUIRED → 계획 보강 기록 완료(실제 구현은 별도)**: 신규 module 후보를 실제 선행 구현으로 취급했던 부분 정정 및 각 child 처음 actual source/caller/참고 대조에서 구현 책임·최소 port·HOLD 해소를 명시 판단하도록 상위/child 계획 연결. 현 P2.4 기준 제품 코드 착수 권한 부여 없음. P3.1의 첫 source review 자체는 P2 소스 통합/정확 develop CI 및 Gate 평가 후에만 READY로 판정; P3의 상세 제품 구현은 child source-first review/권리/안전 gate 전 BLOCKED. 원 Task ID/브랜치/시험/RJ12/LM14/AQ14/PT12/OA10 및 합격 조건 불변. R03 UNKNOWN 및 G7/R09/B02 미해소, 실제 P9 NOT_RUN.
