# SA-02 — 초기 진입점 및 공통 Helper

상태: HISTORICAL_EVIDENCE / 원문 보존. 대표 문서 [SA-02](SA-02-LIFECYCLE-CLEANUP.md), 분할 입력 commit 7ca443b84b2c367e53882e583151c978a1cd6322, 원본 blob 052bc305f877504cec6d07d4aa4718e6420e633f, 원래 줄 1–60. 아래 원문에 있는 이전 상태 및 위/아래 절 참조는 분할 전 범위이며 최신 수용 판정과 전체 순서는 대표 문서를 따른다.

---

# SA-02 - 실행·정지·전환·정리

상태: REVIEWED / SOURCE_ONLY (합의된 P0.4-1 분석 범위, 잔여 경계 명시). 관련 Task: P0.2, P0.4.
기준 분류 SHA: 2f1b2d61dba52d9a06060b902ff6f730deae79d3. 실제 소스 검토 SHA: 아래 날짜별 근거 및 H 종합 참조(초기 미확인 기록 보존).
[통합 인덱스](README.md) | [소스 인벤토리](../SOURCE-INVENTORY.md)

## 최신 검토 상태 (2026-12-13)
P0.4-1 DONE / REVIEWED (합의 범위, 사용자 승인). 기존 실제 근거와 F/G/H의 미확인 범위는 유지하며 전수 검토나 실제 안전성 인증으로 해석하지 않는다. [최종 수용 정정](README.md). 아래는 이전 검토 기록이다.

## 이전 검토 상태 — P0.4 단계 1 재점검 (2026-12-12)
SOURCE_REVIEWED (대표 범위), 전체 파트 IN_PROGRESS. 검토 입력 cb2b5ca1da40ae780598014b2ed6bef98a9b580f. 후속 상세 감사: [Runtime audit](../RUNTIME-OWNERSHIP-AUDIT.md). 단계 1 범위 수용은 전체 함수/분기 분석 또는 실제 안전 시험 PASS가 아니다. 운영 및 위험 재현 NOT_RUN. [재점검 근거](README.md).

아래 초기 템플릿의 미확인/NOT_RUN 문구는 작성 당시 역사적 기록이다. 최신 판정은 본 절과 날짜별 후속 근거를 따른다. 기존 기록은 보존한다.

## 목적 및 조사 범위
switch-model.sh, uninstall.sh, lanes/prepare-lane.sh, lanes/run.sh, dashboard/lifecycle.py

위 범위는 후보 목록이며 실제 소스 검토는 아직 수행하지 않았다.

## 실제 소스 근거 및 기능
미확인. 파일 경로, blob SHA 또는 commit SHA, 줄 범위, 함수/클래스, 역할을 기록한다.

## 호출 관계 및 데이터 흐름
미확인. 진입점, 입력/출력, 의존성, 상태 및 오류 경로를 기록한다.

## 안전성·소유권·재사용 판단
미확인. 위험, 부작용, 권한, 실패 처리, 재사용 후보 및 판단 근거를 기록한다.

## 검증 및 미완료 사항
소스 검토 및 시험 NOT_RUN. 관련 Task에서 실제 근거, 시험 명령과 결과, 결함 및 후속 작업을 갱신한다.

## 2026-12-11 / P0.2 진입점 검토 (SOURCE_REVIEWED)
기준 commit b9daebe61bbb82f5fbf58de06970971be5082dd0. 부분 소스 검토, 운영 시험 NOT_RUN.

| 경로 및 blob SHA | 줄 | 관측된 동작 |
|---|---|---|
| switch-model.sh / 2bc44c0102b505e117d60dc056b3b7416575848f | 85, 226, 304-346, 383-384 | 대상 허용 목록, fetch 컨테이너, unit 변경 및 enable/disable, 수동 엔진 전환 안내, opencode 재시작 |
| lanes/prepare-lane.sh / a788acea32b383f0d2af3d0e6ec357466a3862dd | 66-73, 157, 271, 281-306 | 이미지 pull, switch-model --fetch, lane installer --prepare 분기 |
| lanes/run.sh / 78b89624a493a9bf4d19780db0be6f27c0b77b2f | 123-150 | SGLang 서비스/컨테이너 확인 후 foreground docker run |
| uninstall.sh / 87f22390a8bd451334c28477e94a1115a32b0cac | 61-68, 250-251, 277-309, 395, 414-459 | 목록 모드, 서비스 disable/stop, 이름 기반 컨테이너 제거, 설정 제거 및 추가 reclaim 명령 표시 |
| dashboard/cockpit.py / 5e7ee0bdce4a603dc0d515fc786fcfd2c3e931f4 | 5609, 5679, 5689, 5743, 8099, 8421, 8534, 8924, 9088-9124 | switch/fetch/clients/prepare argv, 삭제 작업 함수, action 진입점 및 차단 판단 호출 |
| dashboard/lifecycle.py / 39671d1ecb574593fca4513692d44f77fc282439 | 547, 654-690 | 상태 도출 및 action 차단 판단 함수 |

호출 경계: Cockpit action -> switch-model 또는 prepare-lane -> lane installer/fetch; CLI run은 별도의 foreground 경로; uninstall은 별도 삭제 진입점. 단일 Runtime Manager 목표와의 합치 여부는 P0.4/P3에서 조사한다. 이름 기반 삭제 및 foreground 실행은 소유권 검토 후보이며 확인된 결함으로 단정하지 않는다. 모든 분기 및 동시 실행 안전성은 미검증. REVIEW 유지.

## 2026-12-11 / P0.2 엔진별 공통 helper 진입점 추가
기준 134eecf46d002b3a9237d8e5dc1f67698d821288. 실제 소스에서 다음 진입점 확인.

| 경로 / blob | 줄 | 역할 |
|---|---|---|
| lanes/vllm-lane.sh / 52c3ba9a792b9bd2194064e2a727e225669dfe6a | 51-57,146-150,215,339-347,362-387,444-448 | unit 제거, runtime 제거, unit 설치 helper, fetch, 증명 start/restart, 기존 lane 복구 |
| lanes/sglang-lane.sh / 2168737865e247b8d1fe946211b8799081131cc7 | 22,28,47,61-63 | vLLM 공통 helper source, service/start 파일, runtime 제거 |
| lanes/llamacpp-lane.sh / ba299950062bf26e24872190610983a634eb3315 | 21,51,64,77,88-92 | 공통 helper source, fetch, template, service 파일, runtime 제거 |
| lanes/tensorfold-lane.sh / 4d1eb15a7150aca97403fdeea413c456ddee2949 | 24,78,97-135,148,180,189,201-203 | 공통 helper source, fetch/view, unit render, runtime 제거 |

공통 vLLM helper에 세 엔진 helper가 의존하는 구조다. 각 installer의 실제 호출 분기, engine-secrets, sglang-start, speech launcher 내부와 전체 안전성은 REVIEW로 남긴다. [서비스 진입점](SA-05-SERVICES-OWNERSHIP.md) 참조. 운영 시험 NOT_RUN.

## 2026-12-11 / P0.2 분석 마감
주요 진입점 범위 완료. 기존 근거 보존, 상세 호출/정리/복구 분석은 P0.4에서 이어간다. IN_PROGRESS, 운영 시험 NOT_RUN. [마감 검토](../P0.2-CLOSURE.md).
