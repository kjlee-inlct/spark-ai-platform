# P0.5-1 부분 대조 C

상태: HISTORICAL_RECORD / 원문 보존. 원본 문서 [EXTERNAL-SOURCE-AUDIT.md](EXTERNAL-SOURCE-AUDIT.md), 분할 입력 commit 3c74302f94abc302a03861528e926f242e64ba63, 원본 blob 59fe27c5d18490e9216ee551a53d04e33a13cbf6, 원래 줄 74–89. 아래 본문은 해당 범위 원문이며 현재 지시/최신 판정은 상위 문서를 따른다.

---

## 2026-12-13 P0.5-1 부분 대조 C — Orchestration 잔여 명시 후보
입력 프로젝트 SHA e00de22205d5b904e0147253ef7e774ecccddd0f, PR #6 Draft, platform-ci 49003725910 SUCCESS. 원본 고정 revision eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd. 6개 파일 본문 직접 조회 성공. 선언 시작 행과 선별 명령/직접 import를 기록한다. 6개 반환 본문에서 SPDX-License/copyright/licensed under 문자열 검색 결과 없음; 개별 권리 예외 부재의 증명은 아니다. 사용자 보고 MIT 개별 허가 정책 및 실제 복사/배포 전 원문·고지 확인 유지.

| 경로 | Blob SHA | 선언/줄 근거 | 직접 의존성 및 확인 경계 |
|---|---|---|---|
| llama-swap/scripts/launch-vllm-auto.sh | 59fc57b56de991d621ef7a046221bd71f2273620 | 84 메모리 안정화 helper source, 123 extract, 173 compute_gmem, 174–180 meminfo | lib-wait-mem-stable.sh, awk/sed/find, Docker; 메모리 추정 및 실행 인자 안전성 |
| llama-swap/scripts/guard-large-model.sh | 531d51f4b07d970850c44b638f91d9332a16d0e0 | 11–13 flock/meminfo, 30 stop_owned, 39 cleanup, 49 docker run, 58 watcher loop | flock/awk/Docker/kill; CID 및 실제 소유권·정리 안전성 |
| llama-swap/scripts/guard-flashnext-memory.sh | 5d5faddb908e014a94f3a12edf96c48b42eeaea2 | 9 check_memory, 15 main, 17–18 flock, 24 MemAvailable | flock/awk; 전역 잠금 경계와 실행 수명 |
| scripts/recipe_tool.py | 814b1bf46c471aed36862f85a9b45036e7b7587c | 96 preview_or_apply, 159 build_block_from_sparkrun, 268 Docker argv 구성, 284 apply_stack, 315 cmd_import_sparkrun, 352 디스크 저장/별도 활성화 안내 | ruamel.yaml/argparse/tempfile/shlex/shutil; 입력 검증·저장·활성화 및 SparkRun 출처 |
| scripts/recipe.sh | cdde30e5bca8af82317b2975f7da35f869fae57f | 8 exec python3 recipe_tool.py | Python 및 동일 경로 helper; 명령 전달 |
| scripts/pin-model.sh | e725327822f410db0f4862137686ba363f1b5b17 | 본문 조회 13 split-lines, 선택 선언/명령 패턴 미검출 | 실제 pin 저장/읽기 흐름 후속 확인; 안전 동작 추정 금지 |

### 누적 상태 및 다음 정확한 재개 위치
37개 고유 명시 후보 본문 조회 (Alzeo 6, Studio 19, Orchestration 12); 명시 목록 37/37, 선별 선언/직접 의존성 관측 범위. 전체 함수·전이 의존성·파일별 권리·자산·모델 감사 미완료. P0.5-1 다음은 Alzeo 범주별 기존 근거 대조: audits/source-analysis/README.md에서 SA-01/02/04/05/08/09 실제 파일명과 기준 SHA 확인, installer/Lane/systemd/diagnostic/bench/tests 관련 근거 및 R-01의 비교 revision을 구분하여 연결. 이후 R-01~03/D-03의 누락 및 단계 1 수용 조건 재대조. 신규 하위 Task 없음. 0/8 유지, 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED.

