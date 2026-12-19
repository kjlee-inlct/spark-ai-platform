# P2.1 체크 2 부분 B2 — host/storage typed metadata

2026-12-19 KST / SOURCE_ONLY. [계약](OBSERVATION-CONTRACT.md), [부분 A](CHECK-2-OBSERVATION-FOUNDATION.md), [부분 B1](CHECK-2-GPU-AND-READER.md).
입력 `e9cde91bb515be638cb57131b94eafb6122b9747`, tree `30a468d891336ff3c9a5acaf20b396e42334acc6`; [CI 50497282490](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50497282490) SUCCESS, policy 155812635302, 신규 resource 및 syntax 단계 SUCCESS, 선택 2 SKIPPED. PR #14 Draft, 1/5.

## 실제 구현 및 한계
- `host_observation.py`: frozen CountValue, SwapCounters, CgroupObservation/MemoryLimit, StorageObservation, PleObservation, CacheObservation. `host_parsers.py`: fixed synthetic normalized ASCII key=value, known keys only, duplicates/unknown/control/overflow/identity mismatch 거부, missing/unsupported/invalid 구별. RawBatch upper bound 65536, per-source keys 및 128 char value 제한. 실제 /proc/sysfs/cgroup/statvfs/파일 접근 없음.
- swap: page_size, pswpin, pswpout 누적 pages 및 explicit page size × pages bytes, 0/missing/overflow 구별. 시간 차분/reset/rollover는 체크 3; pressure hint는 raw 관측 기반 admission으로 아직 사용하지 않음.
- cgroup: cgroup_id 및 scope exact, version=2, memory.current / memory.max / io.read_bytes / io.write_bytes. version 1 UNSUPPORTED; max sentinel LimitKind.UNLIMITED (숫자 없음, numeric field non-applicable reason UNLIMITED), numeric 0과 UNKNOWN 별도. io counters는 provider의 해당 cgroup scope 정규화 누적 bytes; parent/child 합산 없음. cap≠GPU allocation/승인.
- filesystem: root_scope/fs_id/mount_id 정확한 선언 identity, f_frsize × f_blocks/f_bavail, f_favail(가용 inode count). 곱 overflow/0 size/avail>total 거부. 같은 fs_id 여러 root 식별 정보 보존, 합산 없음. actual mount/file identity 확인 P2.3.
- PLE: path_ref/file_id 및 expected_manifest, logical/allocated/resident bytes independent. 미보고 residency None, digest는 기대값 구문 증거일 뿐 actual file integrity 아님. 별도 검증/actual reservation P2.3.
- Cache: artifact_ref scope exact, DECLARED/RESOLVED/UNKNOWN, resolved reported digest 구문 검증. artifact hash/외부 source/ownership/삭제 판정 아님.
- 원본 cockpit.py L659 statvfs, L4115 io.stat, L4120 memory.current, L8415 disk_free, preflight 및 PLE launch/SA04/05 기존 의미와 단위 비교, 기존 코드 변경 없음. Fake provider schema 정규화 이후 실제 adapter는 미활성/별도 승인. PROC_IDENTITY 및 generation evidence는 체크 3 exact join 단계 구현; device platform/실제 headroom UNKNOWN, P1 estimates와 분리. RO-01/05/06/07 대표 입력 검증, 전체 RO-08/회귀·P9 이관 후속.

## 시험
- 신규 fixture 4개(swap/cgroup/filesystem/PLE) 및 `tests/unit/test_resource_host_observation.py` 9 methods, 기존 selector 사용.
- Windows Python 3.13.15, 격리 synthetic tree. `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests/unit -p 'test_resource*.py' -v`. 첫 실행 29 methods, exit 1, 1 ERROR: missing inode fixture 생성 시 제거한 key 뒤에 추가 빈 줄이 있어 (strict schema상 malformed) parser non-OK; test가 value 바로 참조하여 AttributeError. 제품 parser 변경 없이 실제 누락 fixture가 완전한 line을 제거하도록 정정; double blank/malformed 부정 경계 유지. 재실행 **29/29 PASS**, exit 0, 0.006s. 합성 9 신규 + 기존 20. exact Linux CI 별도 확인.
- 체크 2 B2 제출, 공식 1/5, exact PR CI와 수용 검토 후 체크 2 완료 판정. 체크 3 freshness/collection consistency, swap reset delta, exact process/container/service/cgroup ownership, expected authority 및 protected external. 실제 GPU/운영 실행 없음. P9 NOT_RUN, CPU 전체 SKIPPED_BY_POLICY, NOT_CERTIFIED.

## 체크 2 수용 판정
2026-12-19 최신: P2.1 체크 2 DONE(typed source fields/units·bounded parser/scope·scripted synthetic reader 범위), 2/5, PR #14 Draft. 구현 head `2c75dd1d3ac2c77ae7498f812126220821ce61e1`, tree `a350297a81b469c9bc8c9492220719435c95e04c`, [CI 50497628429](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/50497628429) SUCCESS; policy job 155813693835 실제 checkout a7fa5b15(merge 2c75dd1d3ac2c77ae7498f812126220821ce61e1 into develop), 필수 steps 3~19 SUCCESS, resource 29 methods PASS, 선택 2 SKIPPED. 로컬 29/29 PASS, 최초 fixture ERROR 및 정정 이력 보존. 다음 체크 3 freshness/collection/swap delta 및 exact identity join·protected external 한정 READY(마감 head exact CI 이후). P2.1 전체 수용 아님, P9 NOT_RUN, 전체 CPU SKIPPED_BY_POLICY, 운영 NOT_CERTIFIED.
- 실제 구현된 8 source kinds(MEMINFO, SWAP_COUNTERS, DEVICE, GPU_PROCESSES, CGROUP, FILESYSTEM, PLE_META, CACHE_META)의 bounded typed parser 및 scripted fake input 검증. PROC_IDENTITY raw schema와 exact join은 체크 3의 ownership 책임에 속함. pressure/idle/headroom/platform actual proof와 multi-source freshness/ownership은 관측 증거가 없으므로 승인/판정하지 않는다. 원본 plans의 실제 요구 및 전체 RO/P9 variant 유지.
