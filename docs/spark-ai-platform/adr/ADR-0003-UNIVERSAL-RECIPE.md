# ADR-0003 — 범용 immutable Recipe 및 Engine Adapter

상태: ACCEPTED_DESIGN / P0.6-5 (목표 설계 결정, 실제 구현·권리·운영 미승인). 결정 입력: 79dc365b641989690529f921fbfa1d48bf37af33, platform-ci 49235531259 SUCCESS. 이전 P0.6-1 입력 초안은 아래 이력으로 보존.
입력: cf8ab420f515d6fdd97f05a75ffa29dffa1731f5; 비교 C-02/C-03/C-04/C-07/C-08/C-09, D-02/D-03/D-04; 기능 F01/F02/F07/F08/F09.

## P0.6-1 비교 및 결정 입력 (이력)
Recipe와 engine/model identity, resource policy, 검증 증거를 분리하고 구조화 계획만 허용한다. 원본 모델·recipe의 권리 및 실제 artifact는 별도 검증.

## 연결 근거
[통합 매트릭스](../INTEGRATION-MATRIX.md), [비교 인덱스](../research/README.md), [기능 추적표](../research/decisions/FEATURE-ADOPTION-MATRIX.md), [P0.5 권리 게이트](../audits/EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [RECIPE 계약](../contracts/RECIPE.md), [P0.6 계획](../plans/P0.6-lane-mapping/implement_plan.md).

## P0.6-1 후속 검토 (이력)
SA-03/07/11 및 Lane·제어 경로 매핑 결과를 대조한 후 대안, 결정 이유, 결과, 호환/검증 조건을 구체화한다. Migration 및 rollback 순서는 P0.6-6에서 확정한다. 권리 G1~G8 및 기존 위험/실패 상태 유지. 신규 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED.


## 결정 (2026-12-14, P0.6-5)
범용 Recipe는 engine 독립적인 immutable identity/정책/검증 계약과 엔진별 검증된 extension으로 구성한다. 한 번 활성화된 revision을 수정하지 않으며 변경은 새 revision 및 canonical digest를 만든다. 기존 22 Lane/29 target의 공개 이름과 model/engine identity는 별도로 resolve한다. 같은 alias 또는 동일 repo라도 variant/revision/quant/draft/tokenizer/PLE/image가 다르면 별도 identity로 취급한다. Adapter CA01~08은 구조화된 계획을 반환하고 Runtime Manager만 실제 실행한다.

### 대안과 선택 이유
| 대안 | 판정 및 근거 |
|---|---|
| 공통 envelope + typed engine extensions | 채택. SGLang/vLLM/llama.cpp/TensorFold 및 native/CPU 서비스의 서로 다른 자원·실행 의미 보존 |
| 모든 엔진 플래그/자원을 동일 schema 값으로 강제 | 미채택. GMU/static fraction/context/slots/parallel/cgroup cap은 의미가 다름 |
| 기존 shell/설치 스크립트를 Recipe 자체로 실행 | 미채택. 임의 실행·secret/경로/소유권 우회 및 digest 불안정 |
| mutable registry 또는 alias만으로 활성 identity 관리 | 미채택. pending/rollback 및 검증 evidence의 대상 불명확 |

### 계약 및 활성화 경계
| 영역 | 필수 의미 (schema 상세는 P1/P5) |
|---|---|
| Identity | schema version, immutable revision, canonical digest, trust class, provenance, model format/quant/repo 또는 canonical owned path/revision/file hashes |
| Engine / inputs | adapter version, platform, image digest 또는 native runtime/venv identity, draft/tokenizer/mmproj/PLE/view generation, typed capability |
| Settings | context/concurrency, structured argv/env/mount/ports, secret reference만 허용; engine extension validate, 미지원 항목을 조용히 삭제 금지 |
| Resources | engine별 weights/KV/recurrent/draft/graph/PLE/ATS 및 transient/OS/disk margin; fixed/adaptive/profiled; estimated/measured/unavailable 구분 |
| Activation | import → schema/권리·compatibility 검토 → dry-run/승인 → staged preparation 및 digest 확인 → journaled activation; 실제 launch와 serving readiness는 ADR-0002 |
| Evidence | V0~V8은 [RECIPE](../contracts/RECIPE.md)의 기존 정의 유지. recipe/engine/model/hardware/test identity와 증거 연결, 영향 변경 시 해당 검증 무효화; upstream-reported는 로컬 PASS 아님 |

미등록/UNKNOWN 또는 권리 BLOCKED인 component를 자동 채택하지 않는다. 임의 shell/hooks, 무제한 mounts/credential template, secret 원문, 검증 없는 remote code 및 경로 탈출을 거부한다. 외부 Forge/Registry/SparkRun/Orchestration recipe 가져오기는 조건부이며 import 자체에 실행권한 없음. 기존 root installer 9개 MODEL_CHOICE와 전체 29 target을 같은 입력으로 가정하지 않는다. 공유 artifact 삭제는 실제 참조/owner 재확인과 별도 승인에 종속된다. Auto-Fix/Optimizer는 proposal/revision 후보만 만들고 실제 activation은 동일 게이트 적용.

### 영향 및 검증 계획
| 책임 | 수용 입력 (NOT_RUN) |
|---|---|
| P1 | canonicalization/digest, unknown fields/unsupported extensions, arbitrary shell/secret/path escape 거부, 기존 Lane·variant 호환 |
| P2 | 엔진별 resource estimate/UNKNOWN, PLE/ATS·disk/headroom 및 공유 artifact 안전 |
| P3/P5 | pending/base mismatch, staged 실패·중단, activation/rollback 및 generation identity, immutable registry와 import negative cases |
| P6 | 동일 workload·품질·환경 evidence, digest 변경 시 영향 수준 무효화, upstream 수치와 로컬 검증 분리 |

기존 V 수준은 증거 수용 기준이지 현재 제품의 검증 완료 수준이 아니다. G1~G8 개별 게이트 및 B 차단을 유지한다.

## 결정 근거 및 제한
[Lane 실행·자원 지도](../audits/LANE-CONTRACT-MAP-P0.6-3-EXECUTION.md), [호환 Adapter/제어권 지도](../audits/LANE-CONTRACT-MAP-P0.6-4-AUTHORITY.md), [SA-11](../audits/source-analysis/SA-11-DOCUMENTATION-CONTRACTS.md), [위험 등록부](../audits/RISK-REGISTER.md). 기존 C/D 비교 원문, P0.5 후보/게이트 및 실패 상태 보존. 실제 코드·fixture·DGX 실행 없음. P0.6-5 설계 산출물 수용, 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED.

## P0.6-6 migration 연결
[Migration/rollback 설계](../plans/P0.6-lane-mapping/MIGRATION-ROLLBACK.md): MG00~08 개발·검증 순서, RC00~06 운영 전환 후보 게이트 및 복귀 조건. 이 ADR의 ACCEPTED_DESIGN 및 기존 승인/제약을 변경하지 않는다. 실제 전환 NOT_RUN.

## P1.2 확장성 보강 (2026-12-18)
[ADR-0005](ADR-0005-ENGINE-EXTENSIBILITY.md)는 본 ADR의 immutable Recipe/typed extension/단일 Runtime 권한을 유지하면서 명시적 plugin 등록/버전/지원 종료/format 확장 및 검증 경계를 구체화한다. 기존 ADR을 대체하지 않으며 실제 외부 plugin 채택 또는 활성화 승인 아님.

## 2026-12-18 원본 연결 재평가
immutable Recipe/typed extension 결정 유지. 기존 lane_registry.py, recipes/설정·pin·모델 검증 경로의 실제 의미와 중복 책임을 [5R](../plans/P1-core/P1.2-engine-contract/SOURCE-FIRST-REASSESSMENT.md)에서 대조한다. 합성 구현을 원본 전체 기능 연결로 간주하지 않는다. 공통 계약 변화는 실제 차이/버전/호환/안전 근거 필요. P1.1 통합 이력 보존.
