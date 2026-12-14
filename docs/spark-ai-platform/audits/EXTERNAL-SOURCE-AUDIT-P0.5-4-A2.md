# P0.5-4 부분 A2 — Lobe Icons 및 simple-evals

2026-12-13 P0.5-4 부분 A2: 입력 f8240048dcd2e0eb428162907f429058ece325e9, platform-ci 49065193135 SUCCESS, PR #6 Draft. Lobe package tag 3개 package.json 및 LICENSE 확인, SVG 8/8 정규화 일치(6개 선언 tag, 2개 비교 SHA). simple-evals 고정 비교 LICENSE 계승 동일 blob. tag→commit 및 npm artifact 무결성 미확인, 상표/데이터 권리 별도. A 범위 정적 대조 기록 완료; 다음 B Studio xterm/직접 의존성. 3/8 유지, 제품/시험/운영 변경 없음.

[A1](EXTERNAL-SOURCE-AUDIT-P0.5-4-A1.md). Lobe의 단순 v/숫자 tag 6개 조회는 404, 실제 scoped tag의 REST ref URL은 connector 제한으로 거부. fetch_file은 scoped tag를 지원하여 packages/static-svg/package.json 3개 직접 조회 및 선언 version/name/MIT 확인. npm 공식 [버전 목록](https://www.npmjs.com/package/%40lobehub/icons-static-svg?activeTab=versions)에서도 세 버전 확인. registry version endpoint 조회 실패; tarball/gitHead/integrity 및 tag→commit은 UNVERIFIED. tag를 immutable commit으로 취급하지 않는다.

| version | package.json blob |
|---|---|
| 1.95.1 | e5ae4db9056240a6c9d0287e0be539538712fd51 |
| 1.102.0 | 471fbcfb4ea0820b76a97cb3a24474ad150fc5c7 |
| 1.106.0 | 8e66c967d8da60de3981d9e33fe6af971b12ef62 |

3개 scoped tag 및 master 비교 commit c71762f85b4eb965f369de91a1063cd5cebbd623의 root LICENSE 직접 조회, 모두 1dd53d2a9d99e5f91113831a850276ef530cb9d2, MIT LobeHub 2023, 계승 고지 동일. 원본 SVG와 계승 SVG 각각 직접 조회. JavaScript로 시작 svg 태그의 width/height/style 큰따옴표 속성만 제거하고 trim 후 문자열 일치 검사. 아래 8/8 동일; raw byte/SHA256 또는 package tarball 대조 아님.

| 계승 SVG | 원본 ref | packages/static-svg/icons/ 경로 | 원본 blob | 계승 blob |
|---|---|---|---|---|
| minimax | @lobehub/icons-static-svg@1.95.1 | minimax-color.svg | beb7adb86ec70eb994e17e95fbae1a08ef70c31d | 51ec9a643f653bde99aec6f4b0f63db9d2647dad |
| qwen | @lobehub/icons-static-svg@1.102.0 | qwen-color.svg | 93d3311ac9caa6ab8d1887921922e0883daeec1c | 382cef0519a3c46d0a0aec8ea29af38004a5988d |
| unsloth | @lobehub/icons-static-svg@1.102.0 | unsloth-color.svg | d4603a7083abadea14831494c9ffc5e8e3507b13 | 383eb5651d5202429a7a494ecb71f0ef2adefcc3 |
| liquid | @lobehub/icons-static-svg@1.102.0 | liquid.svg | 5e698b89cfb732a3fe9975b4238bc7b21f1f12a6 | f849e6054eabe4329d220ceb896a6c42991457dd |
| perplexity | @lobehub/icons-static-svg@1.106.0 | perplexity-color.svg | 5f5a5ab5c1011b896455dab1876c2ee98318e69b | cd107807eb3560227dc01b5f378d2444105468d3 |
| mistral | @lobehub/icons-static-svg@1.106.0 | mistral-color.svg | 8e03e244bf1035d2d4ea81e1c226a4c8c4ebd3c4 | a388dee23565b5094b39e6df10f2f0d841606244 |
| alephalpha | c71762f85b4eb965f369de91a1063cd5cebbd623 | alephalpha.svg | f7055245e8e20fe6745f408f5eac510b155966c8 | 9df85cb0d6fb5a03d9ac5bcc7c3821c148142403 |
| nvidia | c71762f85b4eb965f369de91a1063cd5cebbd623 | nvidia-color.svg | a9683c2e00dda9d92ce91ead02aab068919c22cc | 8191ba1916ef06b34c161e334b0057e51fd09199 |

원본 repo https://github.com/lobehub/lobe-icons ; 계승 ref d4d82c196e378133670f1c8825537845974c0ce5의 dashboard/static/img/logos/. alephalpha/nvidia 최초 version UNKNOWN, 현재 비교 일치만 확인. MIT 고지 유지, 상표권/실제 배포 범위 별도.

## simple-evals
공식 main 조회 시점 commit 652c89d0ca9df547706735883097e9537d40dc47. [LICENSE](https://github.com/openai/simple-evals/blob/652c89d0ca9df547706735883097e9537d40dc47/LICENSE) blob 91ba98f3a21392ddd8c0e375f1f01e6d85d9e623, MIT OpenAI 2024, 계승 LICENSE-SIMPLE-EVALS 동일. mmlu_eval.py dea7bee57e49d8290ed59fc2d312eb20a56428bb 및 README 21b60433d366a8862afd76059fc3c6d590317324 직접 조회. 현재 비교 구현은 multilingual helper 등을 포함하며 SGLang 과거 적응 원본의 exact SHA 증명 아님. 최초 source revision UNKNOWN. MMLU CSV/HumanEval dataset 별도 E. A1의 생성물/아바타 차단 유지.

## 다음
A 정적 근거 수집 범위 기록 완료(권리 수용 아님). B: Studio 고정 ref 6062680394b43e487a175c55c877350929fad2b6의 web/vendor/xterm 두 LICENSE 및 JS/CSS/버전 근거, requirements.txt 직접 의존성 검토. 미확인 권리 차단 유지. 3/8.
