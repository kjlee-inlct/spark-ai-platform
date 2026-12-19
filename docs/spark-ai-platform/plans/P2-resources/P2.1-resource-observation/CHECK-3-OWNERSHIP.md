# P2.1 체크 3 부분 B — GPU workload exact identity 및 소유권

2026-12-20 KST / SOURCE_ONLY / PR #14 Draft. [관측 계약](OBSERVATION-CONTRACT.md), [부분 A](CHECK-3-FRESHNESS-COLLECTION.md).
입력 `2d87ae550b4e833db80c118fb18a4c8d6387cee0`, tree `f727fbdb07688d2c576a53c48844c09dc29b3811`; [CI 50503851346](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50503851346) SUCCESS.

## 구현 및 검토
- `ownership.py`: PROC_IDENTITY synthetic CSV의 device UUID·PID·start ticks·boot(원 stamp)·PID namespace·full 64자리 container ID 또는 명시 NONE·service·cgroup·P1 ExpectedIdentity(4 digest, workload/owner/generation) 검증. 빈 성공과 partial/실패 구분, 중복 PID·unknown identity·잘못된 encoding/format/범위 거부. 실제 proc/SMI/Docker/systemd 조회 없음.
- GPU query 전후 동일 PID의 전체 ProcessRow exact equality, 동일 source/provider·host/boot/collection/domain, 각 요청 source/scope 일치, monotonic freshness 및 bracket/skew(2s 상한), GPU/PROC/authority 모두 complete. 원 GPU stamp와 identity/authority stamps 보존. 생성 및 authority snapshot은 명시 주입 synthetic, P1 match_generation 재사용. PID만 같거나 이름/port/substring이 같은 것은 증거 아님. 명시 external 및 no observed generation이면 EXTERNAL, 그 외 mismatch/없음/partial/실패는 UNKNOWN; 두 상태 보호. 전체 requested GPU compute scope만 complete empty 인정.
- `collection.py`: parser registry에 PROC_IDENTITY 등록 및 `classify_snapshot_ownership` 추가. current_complete 재검증 후 정확한 GPU/before/after scope 및 요청에 바인딩. 이 조합은 diagnostic evidence-only, stop/cleanup/lease/admission/실제 workload 부재 증명에 사용할 수 없음. 신뢰 source ID와 normalized OS identity/authority는 caller가 주입하는 범위; 실제 P3 durable authority 및 실제 운영 검증 미구현/NOT_RUN.
- SA04-F02/F09 및 SA05-F03/F04의 legacy PID/cgroup 기반 추정과 분리. 기존 caller 변경 없음. API의 보호 플래그는 unknown/external에 대한 diagnostic 보호만 의미하며 False도 실행 권한 아님.

## 검증
격리 Windows Python 3.13.15, `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests/unit -p 'test_resource*.py' -q`: 49/49 PASS (신규 9 methods + 기존 40), exit 0, 0.071s. RO-04/07, exact generation/OS identity 필드 단위 mismatch, PID reuse, explicit external/unknown, stale/boot/provider/bracket/scope, complete/partial empty, parser duplicate/malformed 및 full synthetic collection join. 최초 1 ERROR는 실패 fixture raw=b"" 사용이 기존 RawObservationBatch의 raw=None 계약에 어긋난 시험 오류; 수정 후 전체 재실행 PASS. Linux exact head CI 별도 확인.

체크 3 구현 완료 후보, 공식 2/5(검증 및 문서 수용 후 3/5). 체크 4 consumer/contract/no-side-effect 및 관련 회귀 별도. 실제 GB10/운영 NOT_RUN/NOT_CERTIFIED, P9 NOT_RUN, 전체 CPU SKIPPED_BY_POLICY.

2026-12-20 최신: P2.1 체크 3 DONE(합성 freshness/collection·swap delta·GPU exact identity join 및 external/unknown 보호), 3/5, PR #14 Draft. 구현 head `acf538611ec46e25ade0dad9eafa0c891b76ef9f`, tree `d78a32945b90af203f7be7aa092752bc6a8e0edd`, [CI 50504456830](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50504456830) SUCCESS; policy job 155834770935 실제 checkout 543bdc84(merge acf538611ec46e25ade0dad9eafa0c891b76ef9f into develop 63c20c902e263d1190c127bb3590768b971745fa), 필수 steps 3~19 SUCCESS, Resource 49 methods PASS, 선택 2 SKIPPED. 로컬 49/49 PASS, 최초 시험 입력 ERROR 정정 이력 보존. 다음 체크 4 estimate/observation 분리·P2.2/2.3 consumer contract·side-effect spies 및 변경 관련 회귀(마감 head exact CI 확인 후). P2.1 전체 수용 아님, P9 NOT_RUN, 전체 CPU SKIPPED_BY_POLICY, GB10 NOT_RUN, 운영 NOT_CERTIFIED.
