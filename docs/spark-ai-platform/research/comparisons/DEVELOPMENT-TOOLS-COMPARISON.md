# C-08 - 개발 도구·AI Lab·UI 비교

- 상태: ACTIVE (초기 비교 기록 복원; 외부 소스 재감사 미완료)
- 관련 Task: P6, P7
- 복원 기준: 2026-12-12, 최초 프로젝트 선정 대화의 보존된 분석 기록. 정확한 당시 외부 revision/줄 범위가 없는 내용은 HISTORICAL_REVIEW로 한정한다. 신규 실행 시험 NOT_RUN, 운영 NOT_CERTIFIED.

Alzeo: 운영 Cockpit, lifecycle/diagnostics, bench, agent/relay 및 클라이언트 연결. Spark Studio: Forge, Registry, Auto-Fix(CLI 300줄/3회 재시도 관측), Optimize(10% 목표, 느려지면 rollback), Tool Eval 12개, Hermes PTY, Doctor, watchdog, snapshot 20개 관측. Orchestration Stack: API/Compose와 recipe import, admission/자원 관측 중심; 동등한 Lab 기능은 미확인.
개발 기능은 native Runtime/Registry와 분리, proposal-only Auto-Fix, redacted logs, 격리 실행, 변경 전후 동일 benchmark, 품질/오류율/메모리 검증, 승인 및 rollback. 터미널/Agent tool은 임의 호스트 명령 권한을 얻지 않는다. Cockpit은 운영/개발/관리자 역할과 CLI, Minimal/Standard/Multi-Model/Developer/AI Lab/Full/Custom profile을 단계적으로 제공. 
[R-01](../repositories/ALZEO-ANALYSIS.md), [R-02](../repositories/SPARK-STUDIO-ANALYSIS.md), [R-03](../repositories/ORCHESTRATION-STACK-ANALYSIS.md).
