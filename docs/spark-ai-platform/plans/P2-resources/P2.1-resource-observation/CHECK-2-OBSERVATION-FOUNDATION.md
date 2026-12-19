# P2.1 체크 2 부분 A — 관측 자료형과 meminfo 파서

2026-12-19 KST / SOURCE_ONLY / [체크 1](CHECK-1-INPUT-REVIEW.md) / [계약](OBSERVATION-CONTRACT.md).
입력 `47d295a3467ab8af6b8a526f92b97475287e34fb`, tree `79de8bb81aae3a40956a4db915b8800155138495`; [platform-ci 50484473453](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50484473453) SUCCESS, policy job 155773426146 필수 steps 3~18 SUCCESS, 선택 2 SKIPPED. 체크 1 완료 1/5.

## 실제 구현 범위
- core/resources/observation.py: frozen ObservationStamp(소스/host/boot/collection/scope/provider 및 P1 SampleTime), ByteValue(strict bytes/EstimateState/availability, unknown None), HostMemory(6 meminfo fields; per-field stamp/coverage 및 total consistency).
- core/resources/observation_ports.py: allowlist SourceKind, ObservationRequest, RawObservationBatch(max 65536 bytes, 실패 원문 미보존, exact source/host/boot/collection/scope match), P1 Deadline/CancellationToken 주입 인터페이스. 실제 provider 없음.
- core/resources/parsers.py: strict ASCII/field units/kB→bytes, 19자리 및 signed range 제한, duplicate/invalid/missing/zero 구분, MemAvailable은 kernel estimate, partial batch 승격 금지, query failure는 diagnostic UNAVAILABLE. ResultStatus.OK는 parse diagnostic임; readiness/권한 아님. 현재 ByteValue는 bytes 전용; 일반 timed counters/other unit/typed device 등은 부분 B 이후.
- tests/unit/test_resource_observation.py: RO-01/07 대표 9 methods. CI에 해당 신규 test selector 추가. 기존 product/legacy 파일 변경 없음.

## 실행 결과
원격 pin에서 P1 core/contracts 8 Python 파일을 가져와 신규 5 Python 파일과 격리된 Windows 로컬 work tree(전체 clone 아님)에 배치했다. Git clone은 DNS 실패; Python 3.13.15. `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests/unit -p 'test_resource*.py' -v`: 9/9 PASS, exit 0, 0.001s. 정상 bytes/zero, unknown/missing, duplicate/wrong unit/overflow/negative, total mismatch, partial, failure, malformed/control/bounds, exact scope, strict values. 실제 장치/IO 접근 없음(구현 static import와 순수 synthetic bytes); 전체 side-effect spy/RO-08 아직 NOT_RUN. 신규 head CI는 별도 확인; Linux 3.12 실제 CI 결과를 이 로컬 PASS로 대체하지 않는다.

## 미완료 및 다음
체크 2 **부분 A** (공식 1/5 유지). 부분 B: SMI/device/ATS/GPU process/cgroup/filesystem/PLE 및 swap counter/고정 단위 parser, 사전상태 scripted fake provider, fixture/부정 입력; 실제 collection/freshness 및 exact OS identity join 체크 3, 합성 side-effect spies 및 P1/P2 consumer 계약/기존 회귀 체크 4. 전체 RO-01~08 원 variant/P9 추적 및 권리/위험/이전 FAIL 보존. P9 NOT_RUN, 전체 CPU SKIPPED_BY_POLICY, 운영 NOT_CERTIFIED. 체크 2 완료 선언 금지.

2026-12-19 체크 2 부분 A 검토 보완: 구현 head `478dffbf8df84c79e570dc74d2e37dd865d66696` [CI 50484756265](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50484756265) SUCCESS. 계약 대조 중 실패 조회가 diagnostic OK로 표시되는 경계를 발견하여 NOT_SUPPORTED→UNSUPPORTED, MALFORMED→INVALID, FAILED→FAILED, timeout/denied/cancelled→UNKNOWN 및 value=None으로 정정. 합성 9/9 로컬 재시험 PASS, 정정 head CI 별도 확인. 공식 1/5, 부분 B 미완료.
