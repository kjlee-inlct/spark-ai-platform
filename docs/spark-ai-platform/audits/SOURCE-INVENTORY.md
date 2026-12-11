# P0.2 소스 인벤토리

2026-12-11 / SOURCE_ONLY / 부분 검증.

- 입력 Commit: 4f28c319bbb99d0d4b53984b3989f6851591208f
- Git Tree: ecca3b75762c09362eb730b8a8031dfc541bf355
- Alzeo 기준: d4d82c196e378133670f1c8825537845974c0ce5
- GitHub recursive tree: truncated=false, 885 entries, 828 blobs, 57 trees, gitlink 0, symlink 0.
- 기준선 비교: {"UNCHANGED":767,"CHANGED":5,"ADDED":56}, 삭제 0개.
- [파일별 인벤토리](source-inventory.json)는 입력 SHA의 스냅샷이며 후속 감사 문서 자체는 포함하지 않는다.
- 생성 과정에서 전체 경로 집합의 유일성, 파일 수, blob 유형 및 SHA 존재를 검사했다. 별도 독립 검증기와 회귀시험은 미완료.
- 모든 분류는 PATH_ONLY이며 실제 동작 또는 라이선스 검증을 뜻하지 않는다. KEEP은 보존 후보, REVIEW는 추가 검토 대상이다.
- 전체 Git tag/LFS/fsck는 미검증. 운영 시험 없음.

## 영역별 파일 수

| 영역 | 개수 |
|---|---:|
| .github | 11 |
| root | 18 |
| bench | 11 |
| clients | 19 |
| dashboard | 202 |
| docs | 78 |
| platform-docs | 47 |
| images | 17 |
| lanes | 49 |
| servers | 15 |
| systemd | 27 |
| tests | 311 |
| tools | 23 |

다음: [재사용 매트릭스](REUSE-REFACTOR-MATRIX.md) 보강 및 실행 경로 실제 소스 검토.

실제 소스 분석은 [소스 분석 통합 인덱스](source-analysis/README.md) 아래 기능별 상세 문서에서 관리한다.

## 2026-12-11 독립 원격 재조회 대조
기존 입력 SHA의 Git tree를 재조회하여 저장된 JSON과 경로, blob SHA, mode, type, size를 비교했다. 828개 일치, 누락/중복/불일치 0. 독립 비교 로직에 누락, 중복, SHA 변조, mode 변조를 주입한 4개 부정 사례 모두 거부했다. 실행 환경: GitHub connector 및 JavaScript; 로컬 Git fsck 및 영구 검증기 실행은 미완료.

## 영구 검증기
`python3 tools/source_inventory.py`는 저장된 input_commit 및 baseline_commit의 로컬 Git 객체를 읽어 tree SHA, 경로, mode/type/size, 기준선 분류 및 수량을 검증한다. HEAD 변경은 기준 스냅샷을 바꾸지 않는다. `python3 tests/test_source_inventory.py`는 fixture 및 변조 사례를 검사한다. platform-ci에 연결했으며 신규 실행 결과는 아직 미확인이다. 전체 이력/LFS/fsck 검증과는 별개다.

## 영구 검증기 CI 결과
기준 134eecf46d002b3a9237d8e5dc1f67698d821288, platform-ci run 48753745357 SUCCESS. 신규 단위시험과 고정 인벤토리 검증이 포함된 workflow 성공을 확인했다. 개별 job log/시험 수는 별도 확인하지 않았다. 전체 tag/LFS/fsck와는 별개다.
