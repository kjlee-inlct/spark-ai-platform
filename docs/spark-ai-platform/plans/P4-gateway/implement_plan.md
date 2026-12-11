# P4 — Gateway and protocols

Status: TODO. Dependencies: P3. Scope: SOURCE_ONLY unless separate approval.

## Goal
Stable gateway with explicit protocol capabilities.

## Read first
contracts/GATEWAY.md; servers/keepalive-proxy.py.

## Implementation checklist
- [ ] Preserve native keepalive and auth semantics.
- [ ] Define OpenAI, Anthropic and Ollama endpoint coverage.
- [ ] Bind request lease and cancel/release exactly once; test streams and errors.
- [ ] Evaluate optional LiteLLM without bypassing lifecycle authority.

## Deliverables
Protocol adapters, conformance tests and capability matrix.

## Acceptance and rollback
Every unchecked item requires evidence before DONE. Verify exact input SHA, diff and appropriate negative/regression checks; preserve inherited behavior and unrelated files. Revert only owned changes through non-force commit if needed. Record actual test commands, exit code and unresolved checks. For future phases expand concrete subtasks and test cases before implementing.

## Evidence / blockers
Draft; no full API compatibility claim.

## Resume
Start at first unchecked item after dependency verification. Update [master checklist](../../../../task.md), [CURRENT](../../workflow/CURRENT.md), [status](../../IMPLEMENTATION-STATUS.md) and [session log](../../workflow/SESSION-LOG.md) with each checkpoint.
