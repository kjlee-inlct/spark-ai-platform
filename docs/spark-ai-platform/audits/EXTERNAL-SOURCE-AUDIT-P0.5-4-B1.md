# P0.5-4 부분 B1 — Spark Studio vendor 파일 인벤토리와 고지

2026-12-13 P0.5-4 부분 B1: 입력 674a28d1d9f8cdc1f199347f492d06fcfe4a6c7c, platform-ci 49065598014 SUCCESS, PR #6 Draft. Studio 0.4.0 고정 tree 329항목, vendor 133개/10그룹 경로·blob manifest, xterm 고지 2개 및 JS/CSS 3개, 기타 vendor 대표 헤더 10개 직접 조회. xterm 실제 버전 미확정; Monaco/폰트/Font Awesome 등 별도 권리와 고지 누락 가능성 기록. 다음 B2 공식 vendor 원문 및 버전 대조, B3 Python 18개 선언 검토. 3/8 유지, 제품/시험/운영 변경 없음.

[A2](EXTERNAL-SOURCE-AUDIT-P0.5-4-A2.md). Studio TheAwaken1/Spark-Studio@6062680394b43e487a175c55c877350929fad2b6, VERSION 0.4.0 (1d0ba9ea182b0f7354f3daf12120744ec5e0c2f8), root MIT (e596bcb9325a9c4a1c76f3b431002fa615e14872). 비절단 tree 329항목. [133개 vendor 경로/Blob manifest](studio-vendor-inventory-B1.json). 신규 파일 복사 없음; 이 인벤토리는 본문/권리 전수 판정이 아니다.

| 그룹 | 파일 수 | 버전 관측 | 고지 관측 |
|---|---:|---|---|
| chart.umd.min.js | 1 | 4.4.6 | MIT |
| fontawesome | 9 | 6.5.2 | CC-BY-4.0 icons / OFL-1.1 fonts / MIT code |
| fonts | 9 | UNKNOWN | UNKNOWN; Fontsource attribution only |
| highlight | 2 | 11.10.0 | BSD-3-Clause JS; theme separately |
| js-yaml.min.js | 1 | 4.1.0 | MIT |
| marked.min.js | 1 | 12.0.2 | MIT |
| monaco | 103 | 0.52.0 loader | MIT loader; bundled notices unresolved |
| purify.min.js | 1 | 3.1.6 | Apache-2.0 / MPL-2.0 header |
| qrcode.js | 1 | UNKNOWN | MIT header |
| xterm | 5 | UNKNOWN | MIT local notices |

## xterm 5개 실제 본문
| 경로 (web/vendor/xterm/) | blob | 관측 |
|---|---|---|
| LICENSE.xterm | 4472336c9f3dee53c82f951cff3d9ddbadc65614 | MIT, xterm authors 2017–2019, SourceLair 2014–2016, Christopher Jeffrey 2012–2013 |
| LICENSE.addon-fit | 8f17892587d52dd56778621115c26675cc7f8971 | MIT, xterm authors 2019 |
| addon-fit.js | 9b25be35bbc0a6826b769e9bbc09f0d8ea1816e4 | minified, sourceMappingURL, 명시 버전 헤더 없음 |
| xterm.css | 819654e4537eeb7b64364249e52274b7197b9c8a | MIT 헤더, Christopher Jeffrey 및 Fabrice Bellard 원래 fork 고지 |
| xterm.js | e47e2ddd2c3d71e006008a9a948aacf64cade1d6 | minified; 조회한 시작 헤더에는 버전 없음 |

전체 xterm JS의 버전 미존재를 단정하지 않는다. source ref/npm artifact 및 버전 결합 UNVERIFIED. web/index.html 6ee1bed09d2c2bea2b6c343482fdd0db6b0f93dc L14/947–948은 로컬 CSS/JS 로드, hermes_terminal.py 927860caff536f6d8f8c8ee21240e9c014933957 L4/11–30은 PTY/stdlib/agentlab 연결; 기술 및 권리 분리. 실행하지 않음.

## 다른 vendor 대표 파일 직접 조회
| 파일 | blob | 근거 |
|---|---|---|
| chart.umd.min.js | 4c59ad2f9a978966de767e52406a8621e4bdb167 | Chart.js 4.4.6 MIT, jsDelivr 가공 주석 |
| fontawesome/css/all.min.css | 45072b309e1482071b68c33d4ba7203bfa837499 | 6.5.2, Fonticons 2024, 아이콘/폰트/코드 별도 조건 |
| fonts/fonts.css | 42cbf51a001a561fca5c1d47625661a3e37b7209 | Fontsource Inter/JetBrains Mono latin 400/500/600/700; 버전 없음 |
| highlight/atom-one-dark.min.css | 5344ee38193d6636b4538bd44ff1042bedaca4d5 | 헤더 없음, 테마 출처 별도 |
| highlight/highlight.min.js | 5442f21b9492aef97232208676ed3855a96a767b | 11.10.0, git 366a8bd012, BSD-3-Clause |
| js-yaml.min.js | bdd8eef542b332e118cbe97bbac011b446723c1c | 4.1.0 MIT |
| marked.min.js | a91afe795f791efdc9d2d925656944f51f0b3b79 | 12.0.2 MIT |
| monaco/vs/loader.js | cccabaeb00dc1ab1efc5911b641c85b6c41d1170 | 0.52.0, f6dc0eb8fce67e57f6036f4769d92c1666cdf546 헤더, Microsoft MIT; 103개 전체에 확대 금지 |
| purify.min.js | a30c02bf51487ebd21a280e6483879c958bd8af8 | DOMPurify 3.1.6 Apache-2.0/MPL-2.0 헤더 |
| qrcode.js | 76889b589ec831dd9b791601f6592793356ce9cd | Kazuhiko Arase 2009 MIT, DENSO WAVE 상표 고지 |

README L1016–1018의 vendor 개별 라이선스 정책 및 L54 offline 설명 확인. 이름 기반 LICENSE/NOTICE 검색에서 vendor 독립 LICENSE는 xterm 2개만 관측; inline/바이너리 고지 부재 증명 아님. web/index.html L10–14/941–957 로컬 asset 참조 확인. 전체 배포에 필요한 license/notice 및 artifact binding은 미확정, 신규 복사/배포 차단 유지. requirements.txt ce58058c8c2de11561368a74fac3e77e0fc758df 18개 직접 선언 재조회; 정확한 해결 버전/전이 lock 없음. install.sh 497ed734a07a9b6b62f83523f514be86d2bced10 및 README는 설치 맥락이며 실행하지 않음.

## 다음 정확한 재개 위치
B2: 위 10그룹의 공식 upstream license/notice 및 버전 근거 대조(특히 xterm, Monaco, Font Awesome/Fontsource, 나머지 JS). 확인 불가능한 artifact/source 결합은 명시적 UNKNOWN으로 유지. B3: requirements.txt 18개 직접 의존성의 공식 권리 근거 및 미해결 전이 범위; 이후 C Orchestration. 3/8 유지.
