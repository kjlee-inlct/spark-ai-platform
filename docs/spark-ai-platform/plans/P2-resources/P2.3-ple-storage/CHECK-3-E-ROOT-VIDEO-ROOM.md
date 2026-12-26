# 체크 3-E 준비 — Root installer·Video Switch의 공통 디스크 회계 소비

2026-12-26 KST / SOURCE_ONLY. 입력 `fcec43f08d143c2eea0cfaf2255c654e27c40fa2`, PR #16. 상태 SOURCE_REVIEWED / RED 재현(격리) / 구현 미착수. [3-C2](CHECK-3-C2-INSTALLER-DISK-ROOM.md), [3-D1/D2](CHECK-3-D1-HF-CACHE-CREDIT.md), [두 결함 한정 pin 처분](PIN-DISPOSITION-D-P23-08-10.md). 이번 D-P23-08/10 승인 해석은 이전 두 exact source blob에만 한정; root 및 추가 Video Switch pin 변경은 별도 처분 범위.

## 실제 기존 경로 및 재현

- R01 root `install.sh` blob `392533e641cc49e04a7970b43ee2d03f89946a2a`, L2774/2821/2839 df -BG pipefail 무시, `tr -dc '0-9'`; HF partial apparent du L2806, PLE 존재/장치 및 Docker/HF 합산 L2813~2860. 기존 원본 보존. 실제 L2774 assignment만 tempdir에서 fake df로 재실행: 1 GiB 미만 올림 값 `1G`, 음수 `-1G`, 실패 stdout `1G`/exit1 세 가지 모두 rc0 및 `FREE_DISK_GB=1`. 진짜 1 GiB 아님. PLE/Docker도 같은 패턴. 성공 경로의 0 수요/기존 cached checkpoint 및 image peak는 유지해야 함.
- Switch `de8614875cf897ff9fa8b84fd5981b9406627025`, L1371~1410 Video block. 원래 repo du apparent, 직접 dev_of 및 첫 경로 free 사용; shared free_gb_at으로의 wrapper 변경만으로 경로별 same device minimum/UNKNOWN을 보장하지 않음. 기존 block+wrapper를 tempdir에서 실행, 빈 fake HF와 HOME runtime cache, stat=1(동일 장치), fake df -B1 HF 200 GiB/HOME 1 GiB. 기존 `ROOM-OK need=152` rc0; 같은 요구 135+17 GiB에 기존 `room_per_disk`는 1 GiB로 rc1. 실제 장치·다운로드·운영 변경 없음. 이 fixture는 장치 관측 변동/경로 quota 등의 보수적 최소 선택을 검증하는 합성 사례이며 실제 quota proof가 아님.
- R01 현재 shared `lanes/lanes.sh::hf_repo_bytes/free_gb_at/room_per_disk/video_first_start_caches` 및 install-video 소비를 실제 원문으로 대조. R02/R03 검증 가능 원문 및 권리 판단은 [3-C2](CHECK-3-C2-INSTALLER-DISK-ROOM.md)/[체크 1](CHECK-1-INPUT-REVIEW.md) 동일 FS 경계 재사용. 새 외부 코드/관리자 없음.

## 다음 최소 구현 및 수용 조건

1. Root checkpoint/HF/Docker/PLE 가용량·cache credit를 기존 helper에 정합화한다. 단위 FLOOR, 실패/음수/overflow/unknown, 필요 양수 경로의 device 식별/중복·최소, units-only 및 whole cache 호환, 기존 PLE sparse 존재가 exact physical/resident 증거가 아님을 구분. 설치 메시지·image pending/peak·서비스/권한 경로 유지. 기존 `tests/test_install_disk_need.py`, `test_install_docker_room.py`, actual block isolated negative test, 관련 회귀 우선.
2. Video Switch의 기존 partition/floor/first-start cache 데이터를 유지한 채 `hf_repo_bytes` 및 `room_per_disk`로 관측·합산을 일원화한다. 기존 messages/fetch-only/resume, 각 device/같은 device minimum/UNKNOWN, partial/alias credit, malformed device를 actual block fixture로 검증. 기존 `test_switch_room.py` 등 회귀.
3. Root 변경은 LegacyCatalog 및 공통 source profile pin에 영향. Switch 변경도 exact oracle에 영향. 실제 새 source snapshot Git 객체를 검증한 이후 기존 provenance의 역사 보존, 변경 source blob만 갱신, common commit identity의 fixture 동등성 및 보호 규칙 유지; 기존 P2.2 3개 합성 blob/HOLD와 신규 경로 금지 유지. 자기 자신을 참조하는 commit hash나 임의 old commit에 새 blob을 붙여 provenance를 위조하지 않는다. 승인 전에는 source/fixture/pin 변경하지 않음.

미완료: 두 제품 경로의 실제 결함 및 pin 변경, 그 외 exact FS quota/reader/physical claim 및 P3 authority. 현재 RED 관측만 수행, PASS로 기록하지 않음. 실제 서비스, GPU, 모델, 삭제, 릴리스, 운영 인증 NOT_RUN.
