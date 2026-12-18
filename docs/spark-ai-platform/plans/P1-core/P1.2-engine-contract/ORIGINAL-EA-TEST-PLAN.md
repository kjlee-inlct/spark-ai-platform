# P1.2 원 EA 시험 계획 보존

원본 adc88b76710159f027b81375f4b932c0eb1e70aa, blob 1e33e50fe13cdd900a946e4370f7fd7b33614a24의 섹션 6 원문 이동. 같은 디렉터리이므로 상대 링크 보존. [상위 계획](implement_plan.md).

## 6. 예정 시험 (NOT_RUN)
[기존 EA 명세](../../P0.7-p1-scope/P1-FIXTURE-ACCEPTANCE.md)의 12 그룹 및 관련 RC variant를 모두 유지. 양 fixture에서 각 연산 검증.
| ID | 정상/부정 및 기대 결과 |
|---|---|
| EA-01 | descriptor+presence, unknown family, missing image/error/timeout → declared/observed 분리 |
| EA-02 | distinct matrix, unsupported/unknown option → 명시 오류, silent drop 없음 |
| EA-03 | 두 정상 format, wrong family/extension, RC 부정 → typed error, mutation 0 |
| EA-04 | context/KV/slots/draft/PLE/profile, unsupported GPU mode, unknown → units/provenance/state; admission 아님 |
| EA-05 | 양 argv exact sequence, invalid flag/path/missing or corrupt artifact → blocked, immutable digest, launch 0 |
| EA-06 | matching observation, omitted/malformed/stale/wrong owner/generation → UNKNOWN/STALE, no ready |
| EA-07 | healthy/unhealthy, malformed/timeout/cancel → health evidence만 |
| EA-08 | correct bounded reply, mismatch/malformed/timeout/cancel/scripted post-launch error/health-only → explicit outcome, restart/restore 0 |
| EA-09 | current exact owner, wrong/missing/stale/unknown → stop candidate 또는 blocked, actual kill/stop 0 |
| EA-10 | valid/zero sample, missing/malformed/stale/timeout/wrong unit → typed metrics/unavailable |
| EA-11 | same alias/different digest, cross-family ext/format, missing GGUF part → distinct plan/identity, reject incompatible |
| EA-12 | 10연산 × 양 fixture × 정상/오류 spies: actual subprocess/docker/systemd/network/download/secret/write/start/stop/restore 0; temp bytes 허용 |
실행 예정: repo root isolated CPU checkout, Python 3.12 stdlib, PYTHONDONTWRITEBYTECODE=1, fake clock/transport/inventory/metrics/cancel 및 tempfile. 실제 engine/SDK/model 미설치. `python3 -m unittest discover -s tests/unit -p 'test_engine*.py' -v`, `python3 -m unittest discover -s tests/contract -p 'test_engine*.py' -v`, `python3 -m unittest discover -s tests/unit -p 'test_recipe*.py' -v`, `python3 tools/platform_ci.py`, `python3 tests/test_platform_ci.py`, `python3 tests/test_layout.py`, `python3 tests/test_patch_yarn.py`, `python3 tests/test_patch_kv.py`(각 timeout 120s), `python3 tools/platform_ci.py --syntax --base <verified-base-sha>`(SHA 치환). 기대 rc=0, 모든 지정 variant, 양 fixture별 10연산/12 그룹 및 관련 RC 유지, spies 0. 실제 count/환경/명령/exit/SHA 및 실패/skip 기록. 전체 CPU SKIPPED_BY_POLICY, GB10 NOT_RUN, 운영 NOT_CERTIFIED.

