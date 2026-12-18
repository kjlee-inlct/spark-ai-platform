# P4.3 — Ollama Adapter

상태 TODO / P0.8-5.4 부분 C 계획. 입력 53bc1f7e5f7fbbaf994c18daf8b6b18ee2a5b2a4, PR #9 Draft, platform-ci 49705686324 SUCCESS(policy SUCCESS). 선행 P4.2 SOURCE_VERIFIED/통합 CI 및 READY. 예약 branch feat/p4.3-ollama-adapter, PR [P4.3] feat: Ollama Adapter, base develop. 실제 branch/제품/fixture/시험 NOT_RUN.

## 1. 목표 및 비목표
[상위 P4](../implement_plan.md), [Native Gateway](../P4.1-native-gateway/NATIVE-GATEWAY-CONTRACT.md), [OpenAI/Anthropic](../P4.2-openai-anthropic/OPENAI-ANTHROPIC-CONTRACT.md), [P3 수용](../../P3-orchestration/P3-PLAN-ACCEPTANCE.md), [Pin/TTL](../../P3-orchestration/P3.4-pin-ttl/PIN-PRIORITY-TTL-CONTRACT.md), [GATEWAY](../../../contracts/GATEWAY.md), [C-06](../../../research/comparisons/GATEWAY-COMPARISON.md), [SA-06](../../../audits/source-analysis/SA-06-GATEWAY-PROTOCOLS.md).
독립 Ollama dialect로 OpenWebUI 연결 및 명시된 chat/generate/tags/show/ps/embed/version subset을 제공하는 계획. /v1과 공통 P4.1 auth/route/lease/transport, P3 sole authority, P1 exact capability, P5 Registry read port. 실제 Ollama daemon 필수화, 외부 URL/cloud, 다운로드/모델 삭제/임의 load/unload, 운영 포트 변경, 모든 Ollama 옵션 지원은 범위 밖. P4.4 optional LiteLLM, P4.5 통합 수용, P8 migration, P9 실제 호환. P5 concrete Registry가 아직 없으므로 기존 P1 RecipeProvider와 P3 read projection의 최소 read-only port 및 synthetic contract를 사용하고 P5 실제 구현 시 동일 port로 연결한다. 가짜 Registry 상태를 운영 응답에 사용하지 않는다.

## 2. 근거 및 차이
| 고정 source/test blob | 지정 줄 / 관찰 |
|---|---|
| servers/keepalive-proxy.py / bc2de50ed1c94f623475da4e550037740924ba8d | 1583–1591 legacy route, 3420–3423 generation alias guard, 4497–4500 model route; 5595–5604 Ollama는 SSE hold 제외, 8024–8084 whole-line read/stop 및 incomplete transfer; 5982 regex done 후보는 관리형에서 top-level typed parsing으로 보강. 1425–1443, 6498–6507, 9699–9723 legacy internal marker/error 분리 설계 참고(검색으로 지정 줄 확인, 전체 분기 검토는 구현 전). |
| tests/test_proxy_keepalive.py / 07b06d25414fb2786e43de60495058e591bbb046 | 1–55 scripted fake, silent prefill/midstream cut/환경 복원; Ollama 전용 coverage를 입증하지 않음. |
| tests/test_proxy_abort.py / def241ffedf1e0b482a138bf0f30ca4fd887f327 | 1–54 abort-before-close/rid/환경 격리 원리; NDJSON 실제 abort 검증 아님. |
2026-12-16 공식 문서 읽기 전용 확인: [chat](https://docs.ollama.com/api/chat), [generate](https://docs.ollama.com/api/generate), [embed](https://docs.ollama.com/api/embed), [streaming](https://docs.ollama.com/api/streaming), [FAQ](https://docs.ollama.com/faq), [OpenWebUI 연결 점검](https://docs.openwebui.com/troubleshooting/connection-error/), [OpenWebUI completions](https://docs.openwebui.com/reference/api/completions/). 확인된 차이: version 연결 검증, tags discovery, chat 실제 실행은 서로 별개. NDJSON 기본/JSON nonstream 및 embed batch, truncate, dimensions 필드 존재. 이 URL은 rolling 문서로 immutable version 아님; 구현 전 Ollama 및 OpenWebUI 정확 릴리스/commit, 공식 route schema와 실제 client 호출 목록을 고정해 차이 재평가. 기존 source 전체 또는 SDK 호환성 PASS 아님.

## 3. 예정 파일 및 체크리스트
| 예정 경로 | 책임 |
|---|---|
| gateway/adapters/ollama.py, ollama_schema.py | route, typed payload/metadata/embedding/keep_alive mapping |
| gateway/adapters/ollama_stream.py | incremental NDJSON state machine, error/terminal handling |
| gateway/adapters/ports.py, capabilities.py (확장) | exact immutable target/capability, metadata read port, P3 residency intent port |
| tests/unit/test_ollama_adapter.py, test_ollama_stream.py, test_ollama_residency.py | typed input, framing, lease, policy and no-effect tests |
| tests/contract/test_ollama_contract.py, tests/fixtures/p4/ollama/ | synthetic endpoint/NDJSON/OpenWebUI-like call sequences |
파일명 후보, 기존 P4.1/2 실제 package/API 대조 후 확정. 신규 SDK/외부 의존성 없음. [상세 계약](OLLAMA-ADAPTER-CONTRACT.md).
- [ ] P4.2 integrated/READY, F05/SA-06/rights, exact external spec/client version, actual adapter and P3 interfaces 확인.
- [ ] endpoint/role/capability map + read-only metadata/version, managed auth/limits, unsupported routes deny.
- [ ] chat/generate/embed typed mapping and P3 admission/lease, preserve exact payload semantics.
- [ ] bounded NDJSON/nonstream, typed error, scoped cancel/terminal evidence, no SSE/false done or hidden replay.
- [ ] keep_alive finite policy and explicit load/unload intent separation; pin/idle CAS and Registry management deny.
- [ ] minimum checks/affected legacy regressions/CI/review/SA and P9 ledger; P4.4 handoff.

## 4. 원 시험 명세 (NOT_RUN)
OL-01~18 신규 계획 그룹, NG16/PA18 유지. P9.1/2 full synthetic/contract, P9.3 actual pinned engine/client separately approved, P9.4 load/long stream/pressure, P9.5 migration. 아래 모든 최소 대표 및 변경 관련 안전 검사 필수.
| ID | 원 조건 및 합격 | 최소 대표 |
|---|---|---|
| OL-01 | exact route/method/auth/roles/body limits, bypass, version | unknown route deny before body/backend |
| OL-02 | tags authorized visible recipes, aliases/digests/revision, unavailable/empty/unknown | no load, stale list not fabricated |
| OL-03 | show supported fields, model info/template redaction, alias change | read-only exact recipe, unknown 404 |
| OL-04 | ps actual observed READY/residency vs desired/unknown, scope | no invented loaded model/expiry/size |
| OL-05 | chat roles/history/tools/images/format/think/options | unsupported semantic fields reject, tool never executed |
| OL-06 | generate prompt/system/raw/suffix/context/options/format | unsupported raw/template or legacy context reject |
| OL-07 | embed text/batch/truncate/dimensions/order/finite numbers | bounded exact embedding, no generate fallback |
| OL-08 | exact model capability, revision and route; P3 queue/dispatch/lease | stale alias cannot dispatch, one-use lease |
| OL-09 | NDJSON split UTF8/CRLF/line limit/partial final, duplicate keys | bounded top-level parse, no partial success |
| OL-10 | nested done/error, terminal once, extra records and usage | nested done ignored, second terminal rejected |
| OL-11 | silent prefill, slow client/backpressure/deadline | no SSE/blank fake JSON, bounded cancel |
| OL-12 | pre/post-header errors, EOF, abort/ack vs terminal | no fabricated done, ambiguous backend held |
| OL-13 | stream:false JSON, response size, timing/count fields | correct envelope and no fake metrics |
| OL-14 | keep_alive absent/finite/zero/negative/unit/overflow/malformed | negative unlimited rejected unless future explicit contract; no direct stop |
| OL-15 | scoped retention hint/pin grant/idle expiry and completion anchor | request cannot override manual policy or others' pin |
| OL-16 | empty load/unload intent, busy/pin/foreign/unknown, stale CAS | deny or authorized P3 intent, no fake load/unload |
| OL-17 | pull/create/copy/delete/push/unload/blobs and arbitrary URL/credential | deny, zero registry or lifecycle effects |
| OL-18 | OpenWebUI-like version→tags→show/chat/embed, auth + client cancellation, legacy /v1 independent | synthetic client parses NDJSON/JSON, no live app |
예정: repo root Python 3.12 stdlib, isolated tempdir/fake authority/clock and bounded localhost fake only; PYTHONDONTWRITEBYTECODE=1, 120s/명령. `python3 -m unittest discover -s tests/unit -p 'test_ollama*.py' -v`, `python3 -m unittest discover -s tests/contract -p 'test_ollama_contract.py' -v`, 관련 P3/P4.1 lease/cancel/auth 및 기존 `python3 tests/test_proxy_keepalive.py`, `python3 tests/test_proxy_abort.py`, 안전한 selector/path 재확인 후 실행. `python3 tests/test_layout.py`, `python3 tests/test_platform_ci.py`, `python3 tools/platform_ci.py`, `python3 tools/platform_ci.py --syntax --base <verified-base-sha>`. ID/variant/command/SHA/rc/env/expected/actual/evidence/이관 destination 기록, nonempty PASS 및 forbidden-effect spies zero. 실제 구현 전 경로/명령 재확인; 현재 모두 NOT_RUN.

## 5. 위험·권리·수용
[위험 이관](../../../audits/P0.8-RISK-RIGHTS-HANDOFF.md), [등록부](../../../audits/RISK-REGISTER.md), [권리](../../../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [차단](../../../audits/P0.8-BLOCKER-DISPOSITION.md), [기능](../../../research/decisions/FEATURE-ADOPTION-MATRIX.md). F05/R02/I02 G1/G6; SA06-F01/F02/F05→OL01/02/04/17/18, F03/F04→OL09~12/18, F07/SA02-F12→OL08/12/15/16. P08-C01→OL05/06/09/10 structural mapping only, R01-DELTA-04→OL09~12 bounded terminal; SA01-F10/SA09-F05→OL01/17/18 no external bypass. F06/optional LiteLLM P4.4, P4.5 all original risk trace; B01/B08/R09 G7/R-03 restore UNKNOWN 유지. 새로운 외부 코드 복사/라이브러리 도입/운영 없음.
수용: version+endpoint/capability/roles, read-only state vs lifecycle, finite retention, NDJSON/JSON/error/cancel/lease and no-bypass, affected regression, exact mandatory CI/review/SA/P9 trace. [정책](../../../workflow/IMPLEMENTATION-VALIDATION-POLICY.md), [시험](../../../workflow/TESTING-STANDARD.md), [검증](../../../workflow/VERIFICATION-GATES.md), [Git](../../../workflow/GIT-WORKFLOW.md). Git owned non-force revert; P8 actual listener/credential/service migration and rollback, P9 pinned client/engine evidence. 다음 P0.8-5.4 부분 D P4.4 선택적 LiteLLM, P4 계획 3/5(52 그룹), P0.8 7/16, NOT_CERTIFIED.

[원본 코드·분석 근거](SOURCE-REFERENCES.md)

## 5R-2B2 구체 인계 (2026-12-18, 계획)
[원본 계승 검토](../../P1-core/P1.2-engine-contract/SOURCE-FIRST-5R2B2-P4-GATEWAY.md): 기존 chat/generate NDJSON pass-through 및 tags/show route 근거 유지. version/ps/embed 등 실제 지원 미검증; exact client/backend pin 이후 부족한 facade만 보강, bounded typed terminal/error, keep_alive는 P3.4 opt-in proposal, 자동 unload/daemon/pull 금지. OL18 유지. 실제 TODO, 선행 조건/기존 체크박스/수용 기준 불변.
