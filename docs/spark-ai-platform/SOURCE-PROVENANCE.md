# Source provenance

| Source | Reference | Policy |
|---|---|---|
| Alzeo | https://github.com/hasso5703/alzeo/tree/d4d82c196e378133670f1c8825537845974c0ce5 | inherited base, original MIT notice retained |
| Spark Studio | https://github.com/TheAwaken1/Spark-Studio | MIT metadata observed, VERSION 0.4.0 in earlier review; pin exact commit and audit files before copying |
| Orchestration Stack | https://github.com/mARTin-B78/dgx-spark_lite-llm_llama-swap_vllm_llama-cpp_ollama | VERSION 0.19.0 observed in earlier review; license unresolved, design reference only, no source copying |
| LiteLLM / llama-swap / SparkRun / engines | official upstreams | separate dependency and license review before inclusion |

Every imported file or adapted module needs source URL, immutable commit, source path, license/notice, modifications, maintainer and test evidence. Record in this document or a machine-readable provenance manifest linked from it. Do not infer license from public visibility. External model weights, images, datasets and drafts need separate licensing and terms review.

No Spark Studio or Orchestration Stack code is imported in the initial documentation commit. Alzeo's existing docs/credits.md, docs/licenses.md and LICENSE remain intact. Existing external dependencies are not newly certified.

## 2026-12-12 외부 원본 메타데이터 추가 조회
[비교 연구 인덱스](research/README.md)의 METADATA_VERIFIED 표에 원본별 현재 default HEAD를 기록했다. Alzeo 56c3b64d7d5c8728bbc2ee8361f7553fef3658d4 (계승 기준선과 다름), Studio 6062680394b43e487a175c55c877350929fad2b6, Orchestration eb75d142ef493c19eaeecbba2f4056ee2d8b8ddd. 이번 조회값은 최초 조사 시점의 정확한 SHA를 증명하지 않는다. [재사용 후보](research/decisions/SOURCE-REUSE-CANDIDATES.md)와 P0.5 파일별 라이선스 원문 확인을 연결한다. 기존 코드 복사 금지/라이선스 정책 및 원본 이력 보존 유지.
