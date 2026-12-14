# P0.5-8 — 최종 정합성 검증 및 통합 전 종료

상태: DONE (SOURCE_ONLY 정적 감사 산출물). 2026-12-14 P0.5-8: 입력 f13ca8fa7091ee46131eafc2d8781343d0de84ba, platform-ci 49202488501 SUCCESS. PR #6은 develop 기준 53 commits ahead/0 behind, 105개 변경(Markdown 99/감사 JSON 6), 삭제 및 제품 변경 없음. manifest 6/6 JSON parse, pin 16개/고지 85개/구조 오류 0, 후보 ID 24/24 및 게이트 8개, 선별 문서 상대 링크 160/160 유효. SA-10 및 감사 인덱스·인수인계 최신화. P0.5 DONE 8/8 (단계 4 제한 수용 포함), 실제 채택 권리 게이트 미통과 및 운영 NOT_CERTIFIED. 신규 제품 시험 NOT_RUN. 최종 종료 commit의 CI/검토 후 PR #6 통합; 이후 P0.6 첫 체크리스트.

## 검증 대상 및 실제 결과

- 입력 branch docs/p0.5-source-provenance / PR #6 OPEN Draft, head f13ca8fa7091ee46131eafc2d8781343d0de84ba, develop 5c5bfa09c519ea8690ab0dab507be0e5300f8426. mergeable=true, 리뷰/인라인 thread 각각 0. GitHub compare ahead 53/behind 0, 변경 105개(99 Markdown, 6 감사 JSON), removed 0. 신규 소스/시험/운영 변경 없음.
- GitHub API recursive tree: 1026 항목, truncated=false. 감사 인덱스/계획/단계 3 수용/단계 5/단계 7/SA 통합 인덱스의 상대 링크 160개를 tree 경로와 대조: 누락 0(앵커/외부 URL 재검증은 제외).
- JavaScript JSON.parse 6/6. 4개 pin manifest의 repository/revision 고유 16/16, tree_entries 합계 83517, 고지 후보 85개, SHA 형식·중복·비절단·root 및 직접 조회 경로 연결 오류 0. Studio vendor 133/133, Orchestration 120/120 고유 path, 비절단. 저장 인벤토리 재검사이며 외부 권리 원문 전수 재조회나 artifact 검증이 아니다.
- 단계 5 후보 ID 24개(9 REUSE, 2 INDEPENDENT, 5 DEPENDENCY, 8 BLOCKED), 단계 7 연결 24개, 중복/누락/추가 0, G1~G8 존재. [단계 5](EXTERNAL-SOURCE-AUDIT-P0.5-5.md), [단계 7](EXTERNAL-SOURCE-AUDIT-P0.5-7.md), [기능 추적](../research/decisions/FEATURE-ADOPTION-MATRIX.md).
- [platform-ci 49202488501](https://github.com/kjlee-inlct/spark-ai-platform/actions/runs/49202488501) SUCCESS. policy job SUCCESS: 문서/경로, 정책 회귀, 구조/링크, 인벤토리 검증기, 고정 소스 인벤토리, 명시적 모델 revision 안전 회귀, 변경 소스 문법 검사 모두 success. history-evidence, p03-runner-probe SKIPPED. 로컬 명령/exit code는 미실행, API/JavaScript 검사 결과는 위와 같음. 전체 CPU SKIPPED_BY_POLICY, 신규 제품 시험 NOT_RUN, 운영 NOT_CERTIFIED.

## 단계 수용 및 정정

1~3, 5~7의 기존 근거 및 [단계 4 제한 수용](EXTERNAL-SOURCE-AUDIT-P0.5-4-ACCEPTANCE.md)을 유지한다. SA-10 최신 인덱스가 2/8, 인수인계가 P0.4 종료 시점으로 남아 있던 요약을 같은 Task PR에서 최신화한다. 과거 근거 및 CI FAIL 이력을 유지한다. 최종 기록 변경은 문서만이며 독립 승인으로 간주하지 않는 범위별 자기 검토다. 전체 105개 파일의 본문 전수 재검토는 하지 않았으며 변경 경로, 기존 단계별 수용 근거, 선별 본문과 필수 CI를 확인했다.

## 남은 권리 및 후속 검증

Orchestration 허가 원문과 권리자/제3자 범위, LiteLLM Enterprise 제외, GPL 대응 소스, 실제 artifact binding/SBOM 및 모델·데이터·자산 권리 미확정은 [G1~G8](EXTERNAL-SOURCE-AUDIT-P0.5-7.md)에 따라 채택 전 차단 유지. P0.6 기술 선정 및 P0.7 시험 추적에서 기존 후보·게이트를 연결하고 실제 복사/설치/배포 승인은 별개로 수행한다. 최종 head의 필수 CI 및 Git 검토/충돌 확인 후 PR #6을 merge commit으로 통합한다. 아직 발생하지 않은 최종 SHA/merge 결과는 기록하지 않는다. 롤백은 해당 문서 변경의 non-force revert. [계획](../plans/P0.5-provenance/implement_plan.md), [CURRENT](../workflow/CURRENT.md).
