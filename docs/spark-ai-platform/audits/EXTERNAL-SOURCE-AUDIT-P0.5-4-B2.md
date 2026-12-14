# P0.5-4 부분 B2 — Studio vendor 공식 원문 및 버전 대조

2026-12-13 P0.5-4 부분 B2: 입력 aff0dbbf44134cf34099de1eaf0647bdc494d509, platform-ci 49068542754 SUCCESS, PR #6 Draft. 공식 release ref 7개와 비교 ref 4개, 비절단 tree 11개, root/추가 고지 13개 직접 확인. js-yaml/DOMPurify/Font Awesome CSS 동일 blob, Font Awesome 폰트 8개 불일치. xterm 고지 2개 동일, 실제 JS 버전 UNKNOWN. Monaco ThirdPartyNotices 및 Marked Markdown 고지 별도. 다음 B3 Studio Python 직접 의존성 18개. 3/8 유지, 제품/시험/운영 변경 없음.

[B1 인벤토리](studio-vendor-inventory-B1.json), [B1 상세](EXTERNAL-SOURCE-AUDIT-P0.5-4-B1.md). 7개 버전 선언을 공식 commit API에서 resolve, 4개 미확정 버전은 조회 시점 default branch 비교 commit으로 구분. 11개 비절단 recursive tree, root 11개와 추가 2개 고지 본문 직접 조회. 아래 고정 원문 근거는 설치 artifact나 전체 배포 권리 승인과 다르다.

| 구성 | 원본 | release/ref | commit | 고지 (blob) | 권리 | tree 항목 |
|---|---|---|---|---|---|---:|
| Chart.js | chartjs/Chart.js | v4.4.6 | 47245a7f36ea581ff996f454b72859437715b2a8 | [LICENSE.md](https://github.com/chartjs/Chart.js/blob/47245a7f36ea581ff996f454b72859437715b2a8/LICENSE.md) (f216610fd7edadc57a11668b3ca5b7a400e5b96e) | MIT | 1915 |
| Font Awesome | FortAwesome/Font-Awesome | 6.5.2 | c0f460dca7f7688761120415ff3c9cf7f73119be | [LICENSE.txt](https://github.com/FortAwesome/Font-Awesome/blob/c0f460dca7f7688761120415ff3c9cf7f73119be/LICENSE.txt) (e69c5e39a30ce8d112e012cac36289e77691a9b7) | CC-BY-4.0 / OFL-1.1 / MIT | 9820 |
| Highlight.js | highlightjs/highlight.js | 11.10.0 | 366a8bd012f33a8f56edfceb9f244fa1f672732f | [LICENSE](https://github.com/highlightjs/highlight.js/blob/366a8bd012f33a8f56edfceb9f244fa1f672732f/LICENSE) (2250cc7eca9bfe58df2f7e0b5db32e00baadfad3) | BSD-3-Clause | 2266 |
| js-yaml | nodeca/js-yaml | 4.1.0 | 2cef47bebf60da141b78b085f3dea3b5733dcc12 | [LICENSE](https://github.com/nodeca/js-yaml/blob/2cef47bebf60da141b78b085f3dea3b5733dcc12/LICENSE) (09d3a29e93d1239edf737a58fb1cd893808abc82) | MIT | 736 |
| Marked | markedjs/marked | v12.0.2 | c6a98ea66c36d12255543e2fabd8f8236dbc5276 | [LICENSE.md](https://github.com/markedjs/marked/blob/c6a98ea66c36d12255543e2fabd8f8236dbc5276/LICENSE.md) (4bd2d4a084987ab634893a29f72ff6d1a67bf658) | MIT + Markdown BSD-style notice | 396 |
| Monaco | microsoft/monaco-editor | v0.52.0 | f6dc0eb8fce67e57f6036f4769d92c1666cdf546 | [LICENSE.txt](https://github.com/microsoft/monaco-editor/blob/f6dc0eb8fce67e57f6036f4769d92c1666cdf546/LICENSE.txt) (76fdc58a0d7f76d050f6098fb19e53ee86231b3e) | MIT + third-party notices | 998 |
| DOMPurify | cure53/DOMPurify | 3.1.6 | 4083a9096be35cfe5b569abd21e500f43b39e294 | [LICENSE](https://github.com/cure53/DOMPurify/blob/4083a9096be35cfe5b569abd21e500f43b39e294/LICENSE) (aed61cbb21ecaa2cb1b9ea7617d760c6829952f5) | Apache-2.0 OR MPL-2.0 | 75 |
| xterm | xtermjs/xterm.js | comparison only | 196f7bca6f8c60137c8ee7dbfdbb7859c5b2fe7b | [LICENSE](https://github.com/xtermjs/xterm.js/blob/196f7bca6f8c60137c8ee7dbfdbb7859c5b2fe7b/LICENSE) (4472336c9f3dee53c82f951cff3d9ddbadc65614) | MIT | 902 |
| Inter | rsms/inter | comparison only | 353b61b9f4430d5f420d56605a6e7993e0941470 | [LICENSE.txt](https://github.com/rsms/inter/blob/353b61b9f4430d5f420d56605a6e7993e0941470/LICENSE.txt) (9b2ca37b3ffc77391d8b2ebef4a974ef32bf46ea) | OFL-1.1 | 6270 |
| JetBrains Mono | JetBrains/JetBrainsMono | comparison only | 19371302b95d218af43299bce79ddbddd0bc364d | [OFL.txt](https://github.com/JetBrains/JetBrainsMono/blob/19371302b95d218af43299bce79ddbddd0bc364d/OFL.txt) (5ceee0025da23d2cd5fd14b28569708a8db4db2b) | OFL-1.1 | 183 |
| QR Code Generator | kazuhikoarase/qrcode-generator | comparison only | 83b7e8fe3fddd3b0368dbafd6ce56995bd25e3c8 | [LICENSE](https://github.com/kazuhikoarase/qrcode-generator/blob/83b7e8fe3fddd3b0368dbafd6ce56995bd25e3c8/LICENSE) (150770c0fc2994865ccdbef6662735cc083e780d) | MIT | 211 |

## 직접 파일 대조
- js-yaml dist/js-yaml.min.js 및 Studio bdd8eef542b332e118cbe97bbac011b446723c1c 동일 tree blob. 원문 MIT Vitaly Puzrin 2011–2015 유지.
- DOMPurify dist/purify.min.js 및 Studio a30c02bf51487ebd21a280e6483879c958bd8af8 동일 tree blob. 원문은 Apache-2.0 또는 MPL-2.0 중 선택 가능; 실제 채택 라이선스 결정은 단계 5, 고지 유지.
- Font Awesome 6.5.2 CSS 동일; 8개 폰트 blob 불일치. 실제 version/source 차이, 변환 또는 다른 원인은 미확인. 아래 불일치를 권리 침해로 단정하지 않는다. font binary/metadata 검사 및 재해시 없음.

| Studio 경로 | Studio blob | 공식 6.5.2 blob | 동일 |
|---|---|---|---|
| web/vendor/fontawesome/css/all.min.css | 45072b309e1482071b68c33d4ba7203bfa837499 | 45072b309e1482071b68c33d4ba7203bfa837499 | YES |
| web/vendor/fontawesome/webfonts/fa-brands-400.ttf | 1fbb1f7c32d46f5dcb89a50e10d00878ed43f1a1 | 8c8a402329635864ed6ece2b50f4bbcbd158b839 | NO |
| web/vendor/fontawesome/webfonts/fa-brands-400.woff2 | 5d28021697ff1f32507b1bcbcbf9e6a41d0ac99f | 64bf1ea454dd543dc8ef4be7720190edd7d7a7fb | NO |
| web/vendor/fontawesome/webfonts/fa-regular-400.ttf | 549d68dc023ff6e31b8774d784c2cfcc231e7976 | 3d041f4d4ad08d8b5f0ea1df1954c5392ba9ec39 | NO |
| web/vendor/fontawesome/webfonts/fa-regular-400.woff2 | 18400d7fad27fc52cfbabbda495b871bd912d045 | ed14925f29677750a66d06d056a0b5d9dbb07e58 | NO |
| web/vendor/fontawesome/webfonts/fa-solid-900.ttf | bb2a8695653cd2839e3e52266c124c5dba1ca995 | 19a4d2bb1a6f7997137789bcfd0ea00a4bead440 | NO |
| web/vendor/fontawesome/webfonts/fa-solid-900.woff2 | 758dd4f6070c7cb399334ae997ae9ff6523d3b55 | 1acf070801b8630a7bd78565b3e46235d6d65526 | NO |
| web/vendor/fontawesome/webfonts/fa-v4compatibility.ttf | 8c5864c42fa295c7620ac149b478e66b668affe6 | 0b7ac89fb7cc4aab0837e7165ac968c150843a86 | NO |
| web/vendor/fontawesome/webfonts/fa-v4compatibility.woff2 | f94bec22756c48039ad405859f0d0e542033c1b2 | e7a938178691ff6a9ab01e170fc211dbf38372b0 | NO |

Font Awesome 원문은 SVG/JS 아이콘 CC BY 4.0, 폰트 OFL-1.1(Reserved Font Name Font Awesome), 코드 MIT를 분리. 실제 폰트의 권리/고지 결합 미검증. MIT만으로 일괄 재배포 금지.
- Chart.js, Highlight.js 및 Marked의 관측 버전 root 원문 확인. 배포 minified artifact의 동일성 미확인. Highlight CSS 테마 별도. Marked LICENSE.md에는 Marked MIT 외 John Gruber Markdown BSD-style 고지가 포함되어 이를 보존해야 한다.
- Monaco 0.52.0 loader 헤더 commit과 공식 resolve 일치. [ThirdPartyNotices.txt](https://github.com/microsoft/monaco-editor/blob/f6dc0eb8fce67e57f6036f4769d92c1666cdf546/ThirdPartyNotices.txt) d188d7a5a528c93ead412485e32b37df81b64fbb 직접 조회: TypeScript 4.4.4 Apache-2.0, DefinitelyTyped MIT, Unicode, W3C 등 원문에 별도 고지. 해당 notice의 구성 목록이 Studio 실제 103개 payload에 모두 포함된다는 증명 아님. codicon font/worker/번들 고지 및 package binding 미확정. 전체 notice 보존 필요.
- xterm 비교 commit의 root LICENSE 및 [addons/addon-fit/LICENSE](https://github.com/xtermjs/xterm.js/blob/196f7bca6f8c60137c8ee7dbfdbb7859c5b2fe7b/addons/addon-fit/LICENSE) 8f17892587d52dd56778621115c26675cc7f8971 둘 다 Studio 고지 blob 동일. 실제 xterm/addon-fit 버전은 UNKNOWN.
- Inter/JetBrains Mono 공식 비교 OFL-1.1 원문 확인. Fontsource 배포 subset 8개 실제 버전/변환/고지 결합 미확인. QR Code Generator 공식 비교 MIT, 원본 버전 및 bundle 일치 미확인. 상표권 별도.

## 판정 및 다음
공식 원문 및 관측 버전 대조 기록 완료, 권리 수용 아님. B1 133개 파일 인벤토리 보존; source-to-artifact 미확인 및 고지 누락 가능성은 실제 채택/배포 전 차단 조건. 실제 다운로드, 설치, 실행, 복사 없음. B3: Studio requirements.txt 18개 직접 선언 공식 upstream 권리 근거 조사, 버전 범위와 transitive lock 미확인 명시. 3/8 유지.
