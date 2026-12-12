# SA-01 - 설치·업데이트

상태: IN_PROGRESS / SOURCE_ONLY. 관련 Task: P0.2, P0.4.
기준 분류 SHA: 2f1b2d61dba52d9a06060b902ff6f730deae79d3. 실제 소스 검토 SHA: 미확인.
[통합 인덱스](README.md) | [소스 인벤토리](../SOURCE-INVENTORY.md)

## 최신 검토 상태 — P0.4 단계 1 재점검 (2026-12-12)
SOURCE_REVIEWED (대표 범위), 전체 파트 IN_PROGRESS. 검토 입력 cb2b5ca1da40ae780598014b2ed6bef98a9b580f. 후속 상세 감사: [Installer audit](../INSTALLER-AUDIT.md) 및 [Security audit](../SECURITY-AUDIT.md). 단계 1 범위 수용은 전체 함수/분기 분석 또는 실제 안전 시험 PASS가 아니다. 운영 및 위험 재현 NOT_RUN. [재점검 근거](README.md).

아래 초기 템플릿의 미확인/NOT_RUN 문구는 작성 당시 역사적 기록이다. 최신 판정은 본 절과 날짜별 후속 근거를 따른다. 기존 기록은 보존한다.

## 목적 및 조사 범위
get.sh, install.sh, lanes/install-*.sh, dashboard/install-*.sh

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
기준 commit b9daebe61bbb82f5fbf58de06970971be5082dd0. 아래는 실제 조회한 코드의 해당 줄을 대상으로 한 부분 검토이며 전체 설치 감사가 아니다.

| 경로 및 blob SHA | 줄 | 관측된 동작 |
|---|---|---|
| get.sh / 024f799800a9d86d655a97a8b6ac6606447253a5 | 93, 184-185, 418 | 저장소 clone, 릴리스 조회, install.sh exec |
| install.sh / 392533e641cc49e04a7970b43ee2d03f89946a2a | 1099-1371, 5012-5084, 5140-5172 | 기존 unit enable 상태 관측 및 부팅 대상 변경 |
| install.sh | 4679-4755, 5498-5508, 5889-5953 | 엔진 정지/시작 및 증명 경로 존재 |
| install.sh | 5189-5190, 5633-5634 | dashboard 설치 스크립트 호출 |

호출 흐름: get.sh -> install.sh -> systemctl 및 dashboard/install-dashboard.sh. 설치는 읽기 전용이 아니며 부팅 상태와 실행 상태에 영향을 줄 수 있다. 재사용 후보 REVIEW. P0.4에서 옵션별 분기, 소유권, 실패 및 복구 계약을 확인한다. 실행 시험 NOT_RUN.

## 2026-12-11 / P0.2 설치 의존 진입점 추가
기준 134eecf46d002b3a9237d8e5dc1f67698d821288. dashboard/install-dashboard.sh (c87926af58eef482f89482a012604d51b41bd19e) 105,109: sudoers visudo 검사 및 unit enable --now; 156-157: 제거 명령 구성. 실제 권한 설치/제거 및 오류 복구는 P0.4 REVIEW. 운영 시험 NOT_RUN.

## 2026-12-11 / P0.2 분석 마감
주요 진입점 범위 완료. 기존 근거 보존, 상세 설치/권한 분석은 P0.4에서 이어간다. IN_PROGRESS, 운영 시험 NOT_RUN. [마감 검토](../P0.2-CLOSURE.md).

## 2026-12-12 / P0.4 설치 경계 부분 검토 (SOURCE_REVIEWED)
기준 commit 114e9f52b80e5e0fd44a6e5b5370b23c9cd21380. 실제 조회 소스의 아래 범위만 판정한다. 기존 기록 보존.

| 경로 / blob SHA | 줄 | 관측 및 위험 후보 |
|---|---|---|
| get.sh / 024f799800a9d86d655a97a8b6ac6606447253a5 | 48, 93, 156-202, 250-278, 292-326, 345-409 | Alzeo origin 고정, fetch/tag 선택, tracked 변경 거부 또는 stash, 충돌 파일 복사, branch backup 및 hard reset. SA01-F01/F02: 플랫폼 origin 분리 및 충돌/복사 실패 검증 필요. |
| install.sh / 392533e641cc49e04a7970b43ee2d03f89946a2a | 13, 24-25, 65-71, 1099-1371, 2342-2344 | ERR 안내, 임시 파일 교체, root 직접 실행 제한, boot 상태 읽기 및 shell eval. SA01-F03/F07/F08: 재실행 안내는 트랜잭션 보증이 아니며 입력 신뢰 및 권한 경계 검토 필요. |
| uninstall.sh / 87f22390a8bd451334c28477e94a1115a32b0cac | 277-309, 318-355, 376-399 | sudo 확인 후 unit 정지/disable, 고정 이름 docker rm -f, unit/sudoers 제거; 일부 실패 무시; 설정 삭제 별도 질의. SA01-F04/F05/F06: 이름만의 소유권, 정지 실패 후 진행 및 부분 제거 위험 후보. |

재사용 판단 REVIEW: 다운로드/설치/정리 권한을 분리하고 소유권 및 실패 후 상태 검증을 우선한다. 위험 후보는 P0.4 단계 4/6에서 확정/분류하고 P3/P8 계약에 연결한다. 실행 시험 NOT_RUN; lane installer와 dashboard installer의 상세 분기는 미완료. 실제 시스템 변경 없음.

## 2026-12-12 / P0.4 설치 모드 및 실패 경계 보완
기준 commit c9ac08724f60703a3c9d765bb5c038caf5b65c11. install.sh / 392533e641cc49e04a7970b43ee2d03f89946a2a: 2406-2422 side_mode의 --no-smoke/--units-only 선택 및 --no-service 제한; 2616-2645 절대 경로/문자 제한, fstab 미마운트 검사, GPU/도구 검사; 4679-4709 prepare/switch/stop/prove 및 실패 시 이전 lane 복원 시도(일부 오류 무시); 5012-5038 boot lane disable. 설치 모드의 부작용과 복구 성공 여부를 구분한다. SA01-F03/F08 보완 근거, SA-02/04/05 교차 참조. 실행 시험 NOT_RUN.

## 2026-12-12 / P0.4 단계 2 fetch 경로 초안
기준 6d21afdf792bc1007697ddb6d61c43c5d21196d8. prepare/switch/공통 vLLM/llama.cpp/TensorFold helper 및 ckpt-fetch/gguf-fetch의 실제 호출 근거를 [Installer audit](../INSTALLER-AUDIT.md)에 기록했다. blob/줄 및 권한, 변경 경계, 미검토 내부 분기 명시. 실제 다운로드 NOT_RUN.

P0.4 단계 2 추가: 20개 lane installer의 모드/변경 호출 행과 blob SHA를 [Installer audit](../INSTALLER-AUDIT.md)에 기록. tools/mirror-pins.sh 외부 쓰기 경계 SA01-F09 후보는 [Runtime audit](../RUNTIME-OWNERSHIP-AUDIT.md) 참조. 실행 NOT_RUN.

P0.4 단계 3 보완: gguf-fetch.py 114-151의 최초 HF_ENDPOINT 및 credential 전달, redirect scheme/hostname/port 동일 조건을 [Security audit](../SECURITY-AUDIT.md)에 연결. SA01-F10 후보(P4/P5/P8). 외부 요청 및 재현 NOT_RUN.

## P0.4 필수 마감 범위 (2026-12-12 사용자 지시)
상태: IN_PROGRESS / 마감 미충족. 전체 P0.4 설치·업데이트 분석 종료가 필요하다. 4개 root 진입점 중 설치/업데이트/제거 경계, 20개 lane installer의 모드별 분기, dashboard installer, 공통 fetch/build/patch/helper 및 독립 extras, 외부 bootstrap/update/mirror의 호출·파일 변경·권한·실패/복구. 공유 호출은 SA-02/04/05/08/09의 실제 근거를 연결한다. 이름/Blob 대조만으로 종료하지 않는다. P8 구현/실기 시험과 분석 완료는 분리한다. [범위 및 검증 기준](README.md). 기존 분석 근거 유지. 위험 등록부와 단계 7 확인 전 REVIEWED로 전환하지 않는다.
