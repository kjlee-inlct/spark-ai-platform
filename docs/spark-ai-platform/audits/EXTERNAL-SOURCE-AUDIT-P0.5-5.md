# P0.5-5 — 재사용 경로 분류

2026-12-14 P0.5-5: 입력 b29d73b3adc413582d6cca8e80510712669a3f31, platform-ci 49199901137 SUCCESS. D-03 초기 10개 후보 그룹 및 단계 4 잔여 권리를 재사용 경로 24개 그룹으로 분류(REUSE 9, INDEPENDENT 2, DEPENDENCY 5, BLOCKED 8). 후보 분류 DONE, 실제 채택/복사/배포 승인 아님. P0.5 5/8, 다음 P0.5-6 분기 브랜치 출처 감사. 신규 시험 NOT_RUN, 운영 NOT_CERTIFIED.

## 범위 및 근거
[초기 D-03](../research/decisions/SOURCE-REUSE-CANDIDATES.md), [단계 4 수용](EXTERNAL-SOURCE-AUDIT-P0.5-4-ACCEPTANCE.md), [D 정적 수용](EXTERNAL-SOURCE-AUDIT-P0.5-4-D-ACCEPTANCE.md), [Studio B 수용](EXTERNAL-SOURCE-AUDIT-P0.5-4-B3-ACCEPTANCE.md), [Orchestration C 수용](EXTERNAL-SOURCE-AUDIT-P0.5-4-C2b-ACCEPTANCE.md), [단계 3 고정 근거](EXTERNAL-SOURCE-AUDIT-P0.5-3-ACCEPTANCE.md). 기존 원문과 파일/blob/줄 근거는 해당 문서에서 유지한다. 입력 head에서 D-03 및 B/C/D 수용, 출처/라이선스 정책을 조회하였다. 신규 외부 원문 조사나 제품 파일 변경 없음. 사용자 승인 간소화 범위 적용.

REUSE는 고지와 권리 확인을 조건으로 기존 코드 유지/수정 또는 소스 재사용을 고려할 수 있다는 경로 분류이다. INDEPENDENT는 기능 요구/공식 API 기준 신규 구현 경로, DEPENDENCY는 upstream 별도 공급 경로, BLOCKED는 미확인/제한 권리로 현재 채택 차단이다. **경로 분류와 실제 채택 승인 상태는 별개**다. REUSE/DEPENDENCY 역시 아래 조건 충족 전 신규 복사·설치·배포 승인 없음. 계승 코드의 기존 상태를 신규 인증 또는 제거 명령으로 해석하지 않는다.

## 후보 분류 등록부

| ID | 후보 그룹 | 경로 | 기존 근거 | 실제 채택 전 조건 |
|---|---|---|---|---|
| R01 | Alzeo Lane/installer/systemd | REUSE | 계승 MIT 원문 및 기존 SA-01/02/05 | 고지 유지; 기존 안전 경계 및 설치/제거 회귀 |
| R02 | Alzeo lifecycle/keepalive proxy | REUSE | D-03 및 기존 SA-04/06 | 상태·인증·SSE·소유권 계약/회귀 |
| R03 | Alzeo ckpt-fetch/gguf-fetch/preflight/ATS | REUSE | D-03 및 SA-01/02/08 | revision/hash/PLE 검증, SA08-F05 수정·실패 이력 보존 |
| R04 | Alzeo cockpit/diagnostics/bench/tests 자체 코드 | REUSE | D-03, A1/A2 | 별도 vendor/데이터 분리 및 안전 검증 |
| R05 | Studio forge/registry/recipe_guard | REUSE | Studio 고정 MIT 및 단계 1 선별 파일 | 실제 파일 출처·고지 및 registry/recipe 계약 검증 |
| R06 | Studio bench/benchy/tooleval/taskbench 자체 코드 | REUSE | D-03, B3 수용 | 외부 도구/fixture/데이터 제외, 실행 격리 |
| R07 | Studio agents/recipe_brain/agentlab 자체 코드 | REUSE | D-03 및 B3 수용 | terminal/CLI/log 권한 및 의존성 별도 검증 |
| R08 | Studio oomguard/recovery/doctor 자체 코드 | REUSE | D-03 및 B3 수용 | 소유권·복구·삭제 경계 검증, 무조건 복사 금지 |
| R09 | Orchestration admission/hooks/launcher/recipe converter 자체 코드 | REUSE | USER_REPORTED_AUTHOR_PERMISSION; C 수용 | 권리자 및 허가 원문, MIT 고지, 외부 파생부 분리 전 복사 BLOCKED |
| I01 | 플랫폼 통합 Recipe/Adapter 및 공통 소유권 계약 | INDEPENDENT | 기존 기능 요구와 P0.6 설계 결정 예정 | 독립 작성 근거, 기존 코드 재사용 부분은 R01~R09 별도 |
| I02 | 권리 불명 기능의 대체 구현 | INDEPENDENT | 기존 기능 요구/공식 API 문서 | 고유 표현·테스트·자산 복제 금지; 특허/계약 검토 별도 |
| D01 | LiteLLM 공개 허용 범위 및 llama-swap/SparkRun | DEPENDENCY | 단계 3 고지 manifest 및 D 수용 | 실제 버전/배포 범위·고지·호환, Enterprise 제외 |
| D02 | vLLM/SGLang/llama.cpp/Ollama/TensorFold 및 engine 확장 | DEPENDENCY | D1~D3e 고정 비교 근거 | 실제 package/image source binding, native/CUDA 계약 및 SBOM |
| D03 | Studio Python 17개 원문 비교 후보 | DEPENDENCY | B3 수용 17/18 원문 | resolved version/전이/native/extras 및 배포 고지 |
| D04 | gum/tool-eval-bench/llama-benchy 및 기타 원문 확인 도구 | DEPENDENCY | D3c, B3d2, D3d | 실제 artifact·버전/데이터/폰트 조건 분리 |
| D05 | 별도 공개 라이선스 확인된 vendor/patch 부분 | DEPENDENCY | A1/A2/B2/D2/D3b | 원본 blob/실제 artifact 연결, 조건·변경 고지; 불일치 부분 제외 |
| B01 | LiteLLM Enterprise 및 계약 미확인 proprietary 구성 | BLOCKED | D2c/D3e 및 기존 정책 | 별도 계약 또는 제외 확인 전 사용/배포 금지 |
| B02 | Orchestration 외부 recipe/patch 및 미조회 파일 | BLOCKED | C2b/D3b; 권리자 허가 범위 밖 가능 | 개별 출처/허가/파생 권리 확인 전 복사 금지 |
| B03 | 모델 20개 및 추가 checkpoint/drafter/tokenizer/PLE | BLOCKED | 단계 4 E2 종합 | 원문 라이선스/정확 revision/파생 및 실제 hash 검증 |
| B04 | 모델·데이터 제한 및 미확인 fixture/benchmark 데이터 | BLOCKED | 단계 4 E3; GigaChat 37B 비상업 보고, tiny fixture 미표기 | 권리 및 목적 적합성, 원본/변환 검증; Typed Decisions 조건 충족 후 재분류 |
| B05 | Font Awesome 불일치 8개·이미지·avatar·상표·미확인 vendor/폰트 | BLOCKED | 단계 4 E4 및 B2 | 원본/버전/고지 및 상표·이미지 허가 |
| B06 | openpyxl/ruamel.yaml 등 원문 미확인 후보 | BLOCKED | B3/D3d metadata only | 원문 및 artifact 확인 전 채택/배포 차단 |
| B07 | Spark Arena CLI 배포 및 자동 외부 업로드 | BLOCKED | D3c GPLv2, 대응 소스 미확인 | GPL 준수/대응 소스, 로그인·업로드 별도 승인 |
| B08 | 미확인 실제 이미지/바이너리/전이 의존성 및 floating artifact | BLOCKED | D 수용 및 단계 4 이관 | immutable artifact/source/SBOM/권리 확인; 신규 후보 기본 차단 |

## 정합성 및 수용
D-03 초기 표 10행 중 Alzeo 4행→R01~R04, Studio 4행→R05~R08, Orchestration 1행→R09, 공식 upstream 1행→D01/D02로 연결하였다. 상세 후보 경로는 D-03 원문과 단계 1~4 감사에 보존한다. 단계 4 E2~E4 및 D 잔여 권리는 B01~B08과 D03~D05에 연결한다. 표는 24개 그룹이며 파일/모델 수가 아니다. 그룹 교차 범위에서는 BLOCKED가 우선하며 미등록 후보도 기본 차단한다. 같은 그룹의 일부 허용 근거를 다른 파일·모델·자산·배포 artifact까지 확대하지 않는다.

P0.5-5 DONE (사용자 승인 정적 분류 범위). P0.6은 기술 선정 책임을 가지며 P0.5-7에서 권리 게이트와 통합 매트릭스에 본 ID를 연결한다. 실제 채택 전 출처/권리자/notice/immutable revision/path/blob/변경 내용/의존성/SBOM 및 관련 시험을 기록한다. 기존 사용자 보고 MIT 허가를 공개 라이선스 또는 제3자 권리로 승격하지 않는다. 신규 코드·시험·운영 변경 없음. 다음 P0.5-6: 분기된 브랜치의 ref, 공통 조상, 변경 출처를 확인하고 merge 없이 판정 기록.
