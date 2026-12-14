# 외부 소스 감사 — P0.5

상태: DONE / SOURCE_ONLY, P0.5-1~3 DONE, P0.5-4 DONE_WITH_LIMITATIONS, P0.5-5~8 DONE (8/8), 단계 1 직접 조회 42개. 현재 Task의 상세 감사 인덱스. [계획](../plans/P0.5-provenance/implement_plan.md), [D-03](../research/decisions/SOURCE-REUSE-CANDIDATES.md), [출처](../SOURCE-PROVENANCE.md), [라이선스](../THIRD-PARTY-LICENSES.md).

단계 1의 A–D 근거는 아래 상세 파일에 보존한다. 단계 2 이후 신규 근거는 해당 단계의 별도 파일로 작성하고 이 인덱스의 링크/최신 상태만 갱신한다. 기존 파일을 삭제하거나 내용 요약으로 대체하지 않는다. 실제 권리·전이 의존성·모델·자산 검토는 후속 단계에서 수행하며 운영 NOT_CERTIFIED.

P0.5-2 SA-10 REVIEWED. [부분 A](source-analysis/SA-10-PROVENANCE-LICENSE-P0.5-2-A.md). [부분 B](source-analysis/SA-10-PROVENANCE-LICENSE-P0.5-2-B.md). [부분 C](source-analysis/SA-10-PROVENANCE-LICENSE-P0.5-2-C.md). 단계 3 수용 완료.  [상세 소스 분석](source-analysis/SA-10-PROVENANCE-LICENSE.md), [현재 재개 위치](../workflow/CURRENT.md), [문서 크기 규약](../workflow/DOCUMENTATION-STANDARD.md).

## 분할 원문 및 인덱스
분할 입력 commit: 3c74302f94abc302a03861528e926f242e64ba63, 원본 blob: 59fe27c5d18490e9216ee551a53d04e33a13cbf6. [분할 전 고정 원문](https://github.com/kjlee-inlct/spark-ai-platform/blob/3c74302f94abc302a03861528e926f242e64ba63/docs/spark-ai-platform/audits/EXTERNAL-SOURCE-AUDIT.md). 분할 전 원문 줄을 연속 구간으로 보존하고 분할 전 본문을 정확히 복원하여 일치 확인했다. 각 파일은 원본과 같은 디렉터리에 두어 기존 상대 링크 의미를 유지한다.

| 상세 문서 | 분할 전 원문 줄 | 파일 크기(bytes) |
|---|---|---:|
| [P0.5-1 부분 대조 A](EXTERNAL-SOURCE-AUDIT-P0.5-1-A.md) | 1–47 | 6,221 |
| [P0.5-1 부분 대조 B](EXTERNAL-SOURCE-AUDIT-P0.5-1-B.md) | 48–73 | 4,870 |
| [P0.5-1 부분 대조 C](EXTERNAL-SOURCE-AUDIT-P0.5-1-C.md) | 74–89 | 3,196 |
| [P0.5-1 부분 대조 D 및 수용](EXTERNAL-SOURCE-AUDIT-P0.5-1-D.md) | 90–132 | 6,785 |

## P0.5-3 진행
[부분 A](EXTERNAL-SOURCE-AUDIT-P0.5-3-A.md), [pin/notice Manifest](external-repository-pins.json). [부분 B](EXTERNAL-SOURCE-AUDIT-P0.5-3-B.md). [부분 C](EXTERNAL-SOURCE-AUDIT-P0.5-3-C.md). [부분 D1](EXTERNAL-SOURCE-AUDIT-P0.5-3-D1.md). [부분 D2](EXTERNAL-SOURCE-AUDIT-P0.5-3-D2.md). [부분 D3](EXTERNAL-SOURCE-AUDIT-P0.5-3-D3.md), [D3 manifest](external-dependency-pins-D3.json). [단계 3 수용](EXTERNAL-SOURCE-AUDIT-P0.5-3-ACCEPTANCE.md). 다음 P0.5-4 A.

## P0.5-4 진행
[부분 A1](EXTERNAL-SOURCE-AUDIT-P0.5-4-A1.md). [부분 A2](EXTERNAL-SOURCE-AUDIT-P0.5-4-A2.md). [부분 B1](EXTERNAL-SOURCE-AUDIT-P0.5-4-B1.md), [vendor 인벤토리](studio-vendor-inventory-B1.json). [부분 B2](EXTERNAL-SOURCE-AUDIT-P0.5-4-B2.md). [B3a](EXTERNAL-SOURCE-AUDIT-P0.5-4-B3a.md). [B3b](EXTERNAL-SOURCE-AUDIT-P0.5-4-B3b.md). [B3c](EXTERNAL-SOURCE-AUDIT-P0.5-4-B3c.md). [B3d1](EXTERNAL-SOURCE-AUDIT-P0.5-4-B3d1.md). [B3d2](EXTERNAL-SOURCE-AUDIT-P0.5-4-B3d2.md). [B3 및 Studio B 정적 수용](EXTERNAL-SOURCE-AUDIT-P0.5-4-B3-ACCEPTANCE.md). [C1](EXTERNAL-SOURCE-AUDIT-P0.5-4-C1.md), [Orchestration 인벤토리](orchestration-inventory-C1.json). [C2a](EXTERNAL-SOURCE-AUDIT-P0.5-4-C2a.md). [C2b 및 C 정적 수용](EXTERNAL-SOURCE-AUDIT-P0.5-4-C2b-ACCEPTANCE.md). [D1](EXTERNAL-SOURCE-AUDIT-P0.5-4-D1.md). [D2a](EXTERNAL-SOURCE-AUDIT-P0.5-4-D2a.md). [D2b](EXTERNAL-SOURCE-AUDIT-P0.5-4-D2b.md). [D2c](EXTERNAL-SOURCE-AUDIT-P0.5-4-D2c.md). [D3a](EXTERNAL-SOURCE-AUDIT-P0.5-4-D3a.md). [D3b](EXTERNAL-SOURCE-AUDIT-P0.5-4-D3b.md). [D3c](EXTERNAL-SOURCE-AUDIT-P0.5-4-D3c.md). [D3d](EXTERNAL-SOURCE-AUDIT-P0.5-4-D3d.md). [D3e](EXTERNAL-SOURCE-AUDIT-P0.5-4-D3e.md). [D 정적 범위 수용](EXTERNAL-SOURCE-AUDIT-P0.5-4-D-ACCEPTANCE.md). [E1a](EXTERNAL-SOURCE-AUDIT-P0.5-4-E1a.md). [E1b](EXTERNAL-SOURCE-AUDIT-P0.5-4-E1b.md). [E1c 및 E2/E3/E4 인계](EXTERNAL-SOURCE-AUDIT-P0.5-4-E1c.md). [E2~E4 종합 및 단계 4 수용](EXTERNAL-SOURCE-AUDIT-P0.5-4-ACCEPTANCE.md). 다음 P0.5-5.

## P0.5-5 수용
[재사용 경로 분류](EXTERNAL-SOURCE-AUDIT-P0.5-5.md). 다음 P0.5-6.

## P0.5-6 수용
[분기 출처 감사](EXTERNAL-SOURCE-AUDIT-P0.5-6.md). 다음 P0.5-7.

## P0.5-7 수용
[라이선스 게이트 및 통합 추적](EXTERNAL-SOURCE-AUDIT-P0.5-7.md). 다음 P0.5-8.

## P0.5-8 최종 수용
[정합성 검증 및 통합 전 종료](EXTERNAL-SOURCE-AUDIT-P0.5-8.md). 실제 채택/배포 권리는 G1~G8에 이관, 다음 P0.6.
