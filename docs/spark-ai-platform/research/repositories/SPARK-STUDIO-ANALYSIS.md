# R-02 - Spark Studio 상세 분석

- 상태: ACTIVE (초기 비교 기록 복원; 외부 소스 재감사 미완료)
- 관련 Task: P0.5, P5, P6, P7
- 복원 기준: 2026-12-12, 최초 프로젝트 선정 대화의 보존된 분석 기록. 정확한 당시 외부 revision/줄 범위가 없는 내용은 HISTORICAL_REVIEW로 한정한다. 신규 실행 시험 NOT_RUN, 운영 NOT_CERTIFIED.

## 출처 및 조사 범위
[원본](https://github.com/TheAwaken1/Spark-Studio). 최초 v0.4.0, 72 stars/13 forks, 2026-10-26 마지막 push 관측, MIT metadata. 최신 metadata SHA는 [인덱스](../README.md). 라이선스 원문 및 exact source binding은 P0.5에서 확인.

## 플랫폼 구조
Python 3.11 + JS dashboard 기본 7860, SQLite. vLLM, SGLang, llama.cpp, WebGPU, SparkRun 연계. 설치된 엔진/이미지, 레시피, 모델 검색 및 실행 제어를 UI에 연결. 기본 모든 인터페이스 바인딩, 자체 인증 없음으로 초기 검토 기록; Hermes shell을 사용자 권한으로 HTTPS/Caddy 통해 제공하는 경로가 있어 로컬 바인딩/SSH tunnel 및 인증 경계를 별도 검토해야 한다.

## Forge 및 Registry
HF 모델 ID, Arena 링크, 커뮤니티 Registry를 바탕으로 레시피 가져오기. proven 레시피와 추정(heuristic) 구분, 엔진 호환성 및 제안. 실제 엔진 실행 전 schema, pin, 메모리/권한 검증 필요. `recipe_guard.py` 최초 관측 204줄: snapshot 20개, lint/복원. 원본의 snapshot 수를 신규 요구로 고정하지 않는다.

## 개발 도구 및 자동화
- Auto-Fix: Claude/Codex 구독 CLI를 통한 오류 로그 검토, 마지막 300줄, 최대 3회 retry 관측. 외부 전송/명령 실행 위험. 신규 플랫폼은 redacted evidence, proposal-only, 별도 승인 및 격리 fixture로 제한.
- Optimize Speed: benchmark를 기준으로 성능이 낮아지면 rollback, 기본 목표 10% 관측. 품질/정확도 보증 아님. 동일 workload와 오류율, memory, TTFT 검증 필요.
- Tool Eval 12개 사례 관측, Agent Lab의 Hermes PTY, 안정적 엔진 endpoint /api/engine/v1. 신규 플랫폼은 구조화 tool contract, 부작용 없는 fixture, 권한 별도 관리.
- Doctor, 프로세스 reconciliation, /v1/models watchdog, prelaunch 메모리 guard(기존 엔진 stop/wait/override). Override를 운영 안전 장치의 우회로 재사용하지 않는다.
- `oomguard.py` 최초 67줄, 자기 OOM score -500/engine 900. OS 정책과 운영자 승인 검토. `recovery.py` 최초 156줄, spark-vllm-/sparkrun_ prefix 및 DB wipe confirmation. prefix만으로 소유권 입증 불가.

## 검토 파일 지도
| 경로 후보 | 책임 |
|---|---|
| `server.py`, `runners.py`, `docker_recipe.py`, `engine_images.py` | UI/backend 및 엔진/컨테이너 실행 |
| `forge.py`, `recipe_brain.py`, `registry.py`, `recommend.py` | 모델·레시피 제안/registry |
| `hostinfo.py`, `vitals.py`, `oomguard.py`, `recipe_guard.py`, `recovery.py` | host 상태, guard, 복구 |
| `agents.py`, `agentlab.py`, `hermes_terminal.py` | Agent 기능 및 terminal |
| `bench.py`, `benchy.py`, `tooleval.py`, `taskbench.py` | benchmark 및 평가 |
| `db.py`, `sparkrun_service.py`, `tests/` | 영속 데이터 및 SparkRun/검증 |

파일 경로는 최초 조사 기록에 따른 후보이며 exact 함수/줄/의존성은 재확인 대상. `doctor.py`도 기존 통합 매트릭스에 후보로 기록되어 있다.

## 장단점 및 채택
장점: 모델 발견·레시피 제작·실험·개발자 평가·복구 UX를 빠르게 제공. 제약: 기본 인증/노출, terminal 및 agent 자동 명령, 엔진 직접 제어권 중복, heuristic recipe/성능 개선의 품질 검증 부족. UI 및 개발 기능의 참고 대상으로 채택하며 운영 제어 기반 전체 병합은 하지 않는다. MIT가 확인된 파일만 notice 유지 및 별도 검증 후 재사용 가능. 운영/실기 미검증.

## P0.4-8 재점검 C — 기존 관측 근거 복원 (2026-12-12)
이번 대조 revision: 6062680394b43e487a175c55c877350929fad2b6. 최초 export 3절의 기능 및 제약 선별 대조.

| 원본 경로 | Blob SHA | 대조 범위 |
|---|---|---|
| [README.md](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/README.md) | d6c58b18aa4417d32d9e89285ffbc652cb5caef4 | L5,23,52~81,498,557,931~932: 엔진, 인증 경계, UI, optimizer, cluster |
| [recovery.py](https://github.com/TheAwaken1/Spark-Studio/blob/6062680394b43e487a175c55c877350929fad2b6/recovery.py) | 1cef4272cabe854cbb494272448a587ec3d10f4c | 156줄, L29,32,53,72,89~111,125,138~143 |

UPSTREAM_REPORTED: Zero-CDN UI는 web/vendor의 로컬 라이브러리를 사용하며 브라우저 WebGPU 추론은 서버 엔진과 별개. Cluster Manager는 SparkRun 다중 노드 상태·CPU/UMA/GPU 온도/전력 관측, readiness 및 노드 수 감소 재시도 기능을 설명한다. Optimize Speed의 10% 기본 목표와 성능 저하 시 복원은 품질 보증이 아니다. 기본 dashboard 인증 없음 및 전체 인터페이스 bind 위험 기록을 유지한다.
SOURCE_REVIEWED(선별 선언/근거): recovery.py의 clear_finished_runs L32, _docker_containers L53, clean_containers L72, reset_registry L125, wipe_db L138. L29 prefix 기반 후보, L89~111 활성 job 확인 및 불명확한 running job skip, L142~143 DB 초기화 확인 조건. 실제 정리 실행/소유권 완전성은 검증하지 않았다.
최초 Auto-Fix 분석에서 CLI 오류·attention backend·context 설정은 레시피 조정 후보였으나 CUDA kernel, PLE 내부 결함 및 엔진 소스 변경은 별도 개발 영역으로 판단했다. Optimize Speed의 context/batch 축소, KV 양자화, draft/parser 변경, memory utilization 증가에 따른 품질 및 안전 trade-off 역시 기존 판단으로 보존한다. 원본 기능의 자동 실행 또는 직접 통합 승인 아님. 후속 P5/P6/P7 상세 분석 유지.
