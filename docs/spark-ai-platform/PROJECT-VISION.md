# Project vision

Spark AI Platform은 Alzeo의 Git 이력을 계승하는 독립 GB10 추론 운영 플랫폼이다. 기존 OrcaRouter 등 별도 프로젝트의 후속 버전이 아니다.

## 목표
**Alzeo의 누적 패치 형태로 세 프로젝트의 장점을 융합한 플랫폼**이 최상위 제품 목표다. Alzeo 강점 보존에 더해 Spark Studio와 Orchestration Stack의 유용한 강점을 실제 제품에 융합하여 최초 비교 9축 전체의 외곽선을 확대한다. 단순 재작성·참고 문서 작성·원본 기능만의 정리로 목표를 대체하지 않는다. [필수 Phase 종료 융합 수용 기준](workflow/PHASE-FUSION-ACCEPTANCE.md)을 적용한다.

- Alzeo의 검증된 Lane, 설치·서비스 관리, Cockpit, API 보호, 모델/이미지 고정 방식을 보존한다.
- 요청 기반 모델 선택, 자동 전환, 우선순위, admission, pinning, TTL을 단일 제어권 아래 구현한다.
- Spark Studio의 레시피 생성, 커뮤니티 레시피, 벤치마크, Tool Eval, Agent Lab, Auto-Fix 및 성능 최적화 경험을 통합한다.
- OpenAI, Anthropic, Ollama 프로토콜을 명시적인 기능 계약으로 제공한다. OpenWebUI, Pi, OpenCode 등 클라이언트에 안정적인 접속점을 제공한다.
- 단일 GB10 128GB를 최초 검증 대상으로 삼고 64GB와 멀티노드는 별도 검증 이후 확장한다.
- vLLM, SGLang, llama.cpp, Ollama, TensorFold 및 사용자 정의 엔진을 단계적으로 지원한다. 기존 이미지·레시피 재사용을 고려한다.

## 제품 원칙
모델·엔진·레시피·검증 이력은 별개 객체다. 모든 모델을 동일한 메모리 공식으로 실행하지 않는다. API 성공과 실제 추론 정상성, CPU 시험과 하드웨어 인증을 구분한다. 자동화가 기존 작업이나 외부 컨테이너를 임의 삭제하지 않는다.

## 초기 비목표
새 CUDA 엔진 자체 개발, 모든 모델 동시 실행 보장, 무조건적인 upstream 병합, 자동 Agent의 무제한 호스트 명령 실행, 전체 Lane 일괄 다운로드, 운영 서버의 무인 변경은 초기 범위가 아니다.

## 배포 방향
Minimal, Standard, Multi-Model, Developer, AI Lab, Full, Custom 프로파일을 설계한다. Native Gateway를 기본으로 두고 LiteLLM은 선택적 통합으로 검토한다. 초기 기본 동작은 기존 Alzeo 호환 모드 및 수동 단일 모델 운용이며 자동 전환은 별도 수용 이후 활성화한다.

## 개발 출발점 (2026-12-18)
독립 저장소는 별도 거버넌스이며 greenfield 구축이 아니다. Alzeo 기존 제품 기능과 소스를 우선 계승·개선·확장하고 Spark Studio/Orchestration Stack의 적합한 기능을 권리/안전 경계 안에서 반영한다. 신규 구현은 기존으로 충족하지 못한 차이만 대상으로 한다. [ADR-0001](adr/ADR-0001-ALZEO-BASE.md), [자율 개발 3절](workflow/AUTONOMOUS-DEVELOPMENT.md).
