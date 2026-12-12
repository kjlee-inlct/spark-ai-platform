# P4 — Gateway and protocols

Status: TODO. Dependencies: P3. Scope: SOURCE_ONLY unless separate approval.

## Goal
Stable gateway with explicit protocol capabilities.

## Read first
contracts/GATEWAY.md; servers/keepalive-proxy.py.

## Implementation checklist
- [ ] [Gateway 비교](../../research/comparisons/GATEWAY-COMPARISON.md)를 인증/프로토콜/SSE/cancel/lease 시험에 연결한다.
- [ ] 소스 분석 체크포인트 (SA-06): 각 프로토콜 child Task 구현 전, [파트별 분석 인덱스](../../audits/source-analysis/README.md)의 기존 근거를 확인하고 필요한 소스만 검토하여 상세 문서에 누적한다. 범위: Proxy, API 및 오류 경로.
- [ ] Preserve native keepalive and auth semantics.
- [ ] Define OpenAI, Anthropic and Ollama endpoint coverage.
- [ ] Bind request lease and cancel/release exactly once; test streams and errors.
- [ ] Evaluate optional LiteLLM without bypassing lifecycle authority.

- [ ] 소스 분석 마감: 검증 후 신규 근거와 변경 영향을 상세 문서에 누적하고 인덱스를 갱신한다. 이전 분석, 실패 결과 및 원래 수용 조건을 보존한다.

## Deliverables
Protocol adapters, conformance tests and capability matrix.

## Acceptance and rollback
Every unchecked item requires evidence before DONE. Verify exact input SHA, diff and appropriate negative/regression checks; preserve inherited behavior and unrelated files. Revert only owned changes through non-force commit if needed. Record actual test commands, exit code and unresolved checks. For future phases expand concrete subtasks and test cases before implementing.

## Evidence / blockers
Draft; no full API compatibility claim.

## Resume
Start at first unchecked item after dependency verification. Update [master checklist](../../../../task.md), [CURRENT](../../workflow/CURRENT.md), [status](../../IMPLEMENTATION-STATUS.md) and [session log](../../workflow/SESSION-LOG.md) with each checkpoint.
