# P2.1 체크 1 — 실제 소스 계승 및 착수 입력 검토

2026-12-19 KST / SOURCE_ONLY / 정적 검토 DONE, 구현 체크 2는 이 문서 head의 필수 CI 확인 후 READY. [계획](implement_plan.md), [착수](START-READINESS.md), [원본 근거](SOURCE-REFERENCES.md), [관측 계약](OBSERVATION-CONTRACT.md).

## 1. 입력과 선행 게이트
- 입력 head `c44dac25e78e890cfeb86a728b7f71da36aad8eb`, tree `e460041d451811cf96a6bd5584162dc01e173b41`; develop/merge-base `63c20c902e263d1190c127bb3590768b971745fa`, ahead 2/behind 0, 17 변경 Markdown, 제품/시험 변경 0. PR #14 Draft, PR #13 통합 완료 기록과 실제 develop 일치.
- 입력 [platform-ci 50480912118](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50480912118) SUCCESS, policy job 155762566818 steps 3~18 모두 SUCCESS, 선택 job 2 SKIPPED. 이전 PR의 checkout/tree exact 기록과 별개로 이번 재조회는 head 조회 및 job 결과 확인 범위다.
- 원본 pin은 [SOURCE-REFERENCES](SOURCE-REFERENCES.md)의 A=B=D 기존 검증과 현재 head의 6/6 동일 blob을 비교. 로컬 clone은 DNS 실패, 원격 contents 및 recursive tree (truncated=false)로 정적 조회. 현재 실행/새 시험 NOT_RUN.

## 2. 기능별 실제 흐름과 최소 변경 판단
| 현재 파일 / blob / 줄 | 실제 caller·기존 의미 | 판단 및 신규 요구 |
|---|---|---|
| lanes/boxmem.py / 510af274be3da0048c212d9b0c6d81d41d958f26 / 74–112, 129~ | mem_total → mem_class → fits/target_fits 및 CLI; forced static class, kB×1024 | KEEP/REUSE 단위·class 호환; RO-01/06의 available, unit/duplicate/overflow는 strict parser 신규. class는 headroom 아님 |
| lanes/engine-preflight.sh / e0087ccea2029c0754867fb1420b5a9ae82f1f67 / 35–220 | systemd/qwen38-flash.service.template (b4fc6c695ac07c0d2141a51fa8ab772beff2d928) ExecStartPre는 이름 기반 rm 다음 preflight; inspect partial, proc/cgroup substring 및 SMI PID/N/A skip, orphan 추정; 외부 GPU 작업은 허용 | KEEP 기존 호환 guard, REUSE 입력 필드/timeout 의도; RO-02/04/07/08 엄격한 coverage/identity와 explicit failure 필요. rc0 금지 증거; 실제 mutation 개선 P3 |
| lanes/flash-ats-check.sh / d9f5e43919383884d2c241ee1a70908f204ae828 / 19–32 | launch template 호출, 첫 GPU ATS/HMM/None 분기, 미보고/실패 rc0 | KEEP compatibility; EXTEND 관측에서 device별 ATS/UNKNOWN/UNSUPPORTED, 승인 아님. P2.3 실제 PLE/ATS policy |
| dashboard/cockpit.py / 5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4 / 648–667, 804–898, 4096–4164, 4169–4204, 5428–5431, 5490–5505, 8413–8418 | collect_machine/gpu → sampler → STATE(1s/3s tier); collect_gpu는 [] vs None 구별하지만 utilization 보정, raw scope 없음; boot watcher는 gpu_now wall time/foreign_procs threshold/substring·unreadable skip; cgroup current 및 io, disk statvfs | KEEP UI/diagnostic; REUSE 의미·단위만. RO-01~07의 provenance/strict bounds/typed unknown/monotonic/across sources consistency는 기존 display cache에서 안전하게 추출 불가. 실제 UI 연결 후속 P7 |
| dashboard/lifecycle.py / 39671d1ecb574593fca4513692d44f77fc282439 / 933–957, 1177~, 1262~ | cockpit이 preflight 문구 및 boot/gpu held/memory floor 진단에 소비; launch authority와 독립 typed observation 아님 | KEEP 기존 진단, 별도 read-only P2 consumer(P2.2/3), 실제 관리 P3 |
| systemd/qwen38-flash-launch.sh.template / 38440b0eabdeab14eb31db0ea190176063650d1f / 21–25, 39–41, 49–64, 110–114 | unit → launcher; ATS rc1 거부, PLE 쓰기/정리 및 96 GiB floor 대기 후 부족해도 시작, Docker 110g cap | KEEP 현재 동작; 직접 실행 금지. RO-06의 PLE logical/allocated/resident 분리, cgroup cap 아님 GPU reserve; launch/release P2.3/P3 |

NEW 제한: 기존 IO/표시 함수가 원시 상태·동일 domain·scope·identity를 보존하지 않아서 별도 **pure** typed parser/aggregate와 injected port가 필요하다. 기존 기능을 재작성하거나 제2 manager를 추가하지 않는다. 기존 provider 직접 호출/legacy import에 따른 실제 IO를 피한다. P2.2~4/P3에서 typed snapshot만 소비하고, 기존 P1 legacy observation/engine API 및 기존 파일 불변. rollback은 신규 owned source만 non-force revert; legacy 입력/호환 회귀 유지.

## 3. P1 실제 API 및 계약 차이
- `core/contracts/engine.py` blob 4c1ebd2c09766c35509cada2519e3687eb940986 L153–207: ExpectedIdentity runtime triplet all-or-none + plan digest, match_generation exact, SampleTime timezone UTC/strict uint, freshness future/domain mismatch UNKNOWN, age>limit STALE. L210–237 EstimateState/ResourceEstimate strict signed range 및 unavailable None. L385–420 Observation/current_owned는 PRESENT와 exact generation/age만 확인, PID/start/boot/namespace/container/service/cgroup의 실제 join/권한 발급 아님.
- `core/contracts/engine_ports.py` blob 354dc50b92df5e41e8ce68c296f0ae0852aeb31e: Deadline(start/end/domain, 최대 5s, end exclusive), Clock/CancellationToken 및 교차 호출 전후 확인. P2 raw 요청에 Deadline 객체 전달, 1s per-read/5s total, collection skew 2s, provider가 bounded 반환해야 함(순수 caller가 악성 blocking provider를 강제 종료한다고 주장하지 않음).
- `core/contracts/recipe.py` blob a0de8c3830f0fee984a8b154c1ff9b84dbaca785: Result/ResultStatus/ValidationIssue 재사용; timeout/partial/cancel은 domain reason/status, 공통 enum 확장 금지. 새 error에는 raw/source path/secret 미포함.
- `core/compatibility/legacy_observation.py` blob 744f1020d6f9fd305647961f2684f3daec6d7e83: TextSample/read state 및 _text strict bounded decoding; read_snapshot은 합성 lane marker/port/health projection이고 외부 resource collection 아님. 기존 read-only 의미/상태는 KEEP; P2는 필요 최소 독립 byte format validation과 공통 clock/identity 재사용. resource snapshot을 기존 estimate로 승격하거나 그 반대로 하지 않는다.
- [RESOURCE](../../../contracts/RESOURCE.md), [RUNTIME](../../../contracts/RUNTIME.md), [ENGINE](../../../contracts/ENGINE.md), [ADR-0002](../../../adr/ADR-0002-SINGLE-RUNTIME-AUTHORITY.md) 대조: single UMA accounting은 P2.2, lease/journal/stop 권한은 P3; unknown/stale/external 관측 보호. 신규 root/systemd/proc/GPU 실행 경로 0.

## 4. 참고·권리·위험
- R-02 고정 6062680394b43e487a175c55c877350929fad2b6: hostinfo.py blob 25597ffc87aa8ea5b8a352f4e248d8efd6577c2a, vitals.py c45328b8bfada16e54db0249f006029f3b9485ff 다시 조회. N/A/fallback/rounded GiB/wall time는 비교 의미뿐. INDEPENDENT/I02; 새로운 psutil/SMI/외부 source 채택 없음. R-03 고정 launch-vllm-auto.sh 재조회 404, UNKNOWN/G7/B02 그대로. 과거 adaptive 수치 적용 안 함.
- F02 R03/R09/I02/D02/B02/B03, F11 R04/R08/I02; [F 추적](../../../research/decisions/FEATURE-ADOPTION-MATRIX.md), [G1~8](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [위험](../../../audits/RISK-REGISTER.md). 신규 권리 승인/포팅/설치/복원 없음. SA04-F01/F06(RO-01/06), F02/F09(RO-02/03/04/07), F03(RO-06), F11/F15(RO-06/07), SA05-F03/F04(RO-04/08); 기존 23 P2 risk와 87 REVIEW/NOT_RUN, 제한 SA08-F05 CLOSED/PASS_SOURCE_ONLY 및 과거 FAIL 유지. 신규 위험 ID 불필요: 관측 누락/부정확한 ownership/부분 응답은 위 기존 risk에 포함; 실제 해결은 후속 검증 필요.

## 5. 시험 및 다음 구현
- tests/test_boxmem.py 30e983112362a83ecba16fbd06410c4d9ffa145c L32–118: fake meminfo/DMI/environment, CLI subprocess 및 Linux temp cleanup; tests/test_layout.py e4321dba6700a331eaa44cc0f079d1c669e613da L85–213: Git tracked/layout, remote-only 로컬 clone 없이 실행 불가. 선행 CI 두 항목 성공, 신규 head에서 재확인.
- tests/test_engine_preflight.py 48ed04f2f1f38b72fa238d58294a668814686121 L110–118: fixture PROC/MEMINFO/SMI/DOCKER env injection, 테스트가 기존 rc0/외부 허용을 의도적으로 검증. L131–310/332–471 후보(직접 production script 호출 금지, fixture 범위 전체 확인 후 선별). dashboard/tests/test_lifecycle.py 7e4e2aac846c6e3f840e41a4d4afa75cc58703e7: 순수 lifecycle function/fixture 회귀 검토, 실제 cockpit import/ops 여부 확인 후 선택. 신규 실행 NOT_RUN.
- 체크 2: observation.py/frozen fields, raw schema/allowlist & bounded parser, scripted synthetic reader. 필수 RO-01 정상/zero/missing/duplicate/overflow/unit; RO-02 empty/N/A/partial/malformed; RO-06 cgroup/max/statvfs/ATS/PLE; RO-07 bounds/source mismatch, RO-08 no IO. 이후 체크 3 freshness/identity, 체크 4 cross-contract 및 관련 회귀, 체크 5 수용/CI. 원 8그룹/variant 조건, P9 전수 실행 이관 보존. 체크 1은 정적 READY만, 제품/시험 NOT_RUN. 마감 head CI가 실패하면 체크 2 보류/정정.
