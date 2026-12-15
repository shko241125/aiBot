# CAT-WIKI-2026-Bari-explosion — 세르비아 Barič, Prva Iskra 방산 화약 공장 폭발

> 최신 (2026-12-15 기준): 사망 14명(12-13 내무장관 직무대행 Ivica Dačić), 의료 지원을 받은 사람 1,700명 이상(ČTK 1,772명). 원인은 밝혀지지 않았고, 조직범죄 검찰(JTOK)이 사건을 맡아 조사 중이다(사보타주 가능성 배제 안 함).

- 분류: `disaster` / 신뢰도: `high`
- 같은 사건의 다른 id: `CAT-USGS-us7000u5tx` (USGS, `duplicate`로 닫고 이 보고서를 가리킴)
- 재현 조건: `python3 -m sentinel detect --lookback-hours 24` (live, as_of 2026-12-15T01:09Z)
- 분석 시점: 2026-12-15 01:10Z 경

## 1. 한 줄 결론

2026-12-12(토) 현지 03:30~03:40경(02:40Z, USGS 기준) 세르비아(RS) Beograd 시 Barič의 방산 화약 공장 Prva Iskra Namenska에서 대형 폭발과 연쇄 폭발이 일어났다. 보도된 피해는 사망 최소 11명, 부상 약 1,600~1,770명이다(2026-12-13 기준, AP 계열 보도). 원인은 조사 중이다. Wikipedia 문서와 USGS 폭발 기록이 같은 사건이다. RS 트래픽에서는 Maps가 6시간 동안 자기 범위를 넘었고(최대 +38%), 이는 임계치 발동보다 약한 증거다. 사건 자체는 여러 독립 보도로 장소와 시각이 확인되어 신뢰도는 high다.

## 2. 감지 내용

**카탈로그 출처 (두 개, 같은 사건).**

| 항목 | Wikipedia (이 id) | USGS (`CAT-USGS-us7000u5tx`) |
|---|---|---|
| 제목 | "2026 Barič explosion" | "M 2.8 Explosion - Prva Iskra Factory Explosion - 0 km NNE of Barič, Serbia" |
| 사실 | en.wikipedia 2026-12-12 최다 열람 68위, 41,858회 | type `explosion`, ML 2.8, 2026-12-12T02:40:36Z, 44.657N 20.2615E, 깊이 0 km, PAGER 없음 |
| tier | notable | notable |
| onset / until | 2026-12-12T00:00Z (Wikipedia 일자의 시작) / until_epoch 1797076800 (onset_epoch 1797033600) | 2026-12-12T02:40Z / until_epoch 1797086436 (onset_epoch 1797043236) |
| country | 없음 (`no-country`) | RS |
| traffic | `no-country` | `response` |
| URL | https://en.wikipedia.org/wiki/2026_Bari%C4%8D_explosion | https://earthquake.usgs.gov/earthquakes/eventpage/us7000u5tx |

**나라 판단.** Wikipedia 항목은 나라를 적지 않는다. 문서 제목의 Barič와 USGS 좌표(Serbia, Beograd 시 Obrenovac 구 일대)로 보아 나라는 RS다. 이 판단은 분석자가 한 것이다. RS 트래픽은 새로 계산하지 않았다. 같은 detect 출력 안의 USGS 이벤트(`CAT-USGS-us7000u5tx`)가 이미 RS를 판정했으므로 그 값을 그대로 옮긴다.

**RS 트래픽 (USGS 이벤트의 `traffic`, 02:40Z부터 12시간).**

| 제품 | 자기 범위를 넘은 연속 구간 | 최대 변화 | 자기 꼬리 대비 |
|---|---|---|---|
| maps | 12 bin (6시간) | +38% | 1.81배 |
| search, youtube, gmail | 2 bin 이상 연속으로 넘은 적 없음 (출력에 없음) | — | — |

- `two_group_level` 0.0: 두 증거 그룹 일치 기준으로는 발동하지 않았다. 그래서 traffic 이벤트로는 올라오지 않았다.
- 현지 03:40은 한밤중이다. Maps가 밤에 오른 것은 사람들이 이동하거나 장소를 찾았다는 뜻이다. Barič에는 대피 명령이 내려졌고 부상자 이송도 있었으므로 이 해석과 맞는다(추론).
- 이것은 임계치 발동보다 약한 증거다. 사건 장소와 시각을 알고 본 조건부 검정이고, 아무 일 없는 12시간 창의 약 20분의 1(2026년 나라별 중앙값 4.9%)이 우연히 같은 조건을 만족한다(docs/BEHAVIOUR.md 10절).
- `quarantined`의 PY는 12-09 폭풍 사건의 격리이며 이 사건과 무관하다. `dark_countries`, `held_products`는 비어 있다.

## 3. 판정 근거

**같은 사건인가.** 두 항목은 같은 사건이다. (1) 장소: Wikipedia 문서 제목의 Barič와 USGS 제목의 "Prva Iskra Factory Explosion, 0 km NNE of Barič, Serbia"가 같다. (2) 시각: USGS 02:40:36Z는 현지(CET, UTC+1) 03:40이다. 언론은 첫 폭발을 현지 03:30경으로 적었다. Wikipedia 열람 일자 2026-12-12(UTC)와도 맞는다. (3) 보도된 2026년 Barič 폭발은 이 하나뿐이다.

**무슨 일이 있었나** (웹 검색 발췌문 기준, 4절 참조).

- 시각과 경과: 첫 폭발은 현지 03:30경이었고 작은 폭발이 이어졌다. 공장 관리자들은 첫 폭발이 화약 건조 구역에서 일어났다고 말했다. 비상관리 책임자 Luka Čaušić은 Blok A가 폭발했다고 말했다. 당국은 Barič 주민 대피를 명령했다. Barič는 인구 약 6,000명이다. ([Korea Times/AP, 2026-12-12](https://www.koreatimes.co.kr/world/20261212/a-huge-blast-at-a-serbian-explosives-factory-injures-many-forcing-evacuations), [biznis.rs](https://biznis.rs/vesti/srbija/eksplodirao-blok-a-u-prvoj-iskri-u-baricu-ima-stradalih-i-povredjenih/), [Novosti](https://www.novosti.rs/drustvo/vesti/1680015/zvanicno-oglasio-mup-eksploziji-namenskoj-prva-iskra-baric))
- 사상자 (시점별, 숫자가 계속 바뀌었다):
  - 12-12 초기: Čaušić은 부상 약 700명(어린이 약 60명 포함)이라고 말했다. ([ITV, 2026-12-12](https://www.itv.com/news/2026-12-12/huge-blast-at-a-serbian-explosives-factory-injures-many-forcing-evacuations))
  - 12-12 11:30(현지) 경찰 자료: 사망 7명. 사망자에는 비상관리 부문(Sector for Emergency Management) 대원 1명이 있다. ([N1, 2026-12-12](https://n1info.rs/english/news/seven-killed-in-prva-iskra-factory-explosion-as-police-search-baric-for-unexploded-ordnance/))
  - 12-12 AP: 경찰 관계자 Ivan Cvijović은 최소 7명 사망, 1,300명 이상 부상이라고 말했다. ([OPB/AP, 2026-12-12](https://www.opb.org/article/2026/12/12/blasts-at-serbian-explosives-factory-injure-more-than-1300-people/), [CTV](https://www.ctvnews.ca/world/article/a-serbian-police-official-says-at-least-7-dead-over-1300-injured-at-explosives-factory/))
  - 12-13 AP: 최소 11명 사망, 1,600~1,700명 이상 부상. ([1News/AP, 2026-12-13](https://www.1news.co.nz/2026/12/13/blasts-at-serbian-explosives-factory-kill-at-least-11-injure-1700/), [CTV](https://www.ctvnews.ca/world/article/huge-blast-levels-serbian-explosives-factory-killing-at-least-11-and-injuring-over-1600/))
  - ČTK: 사망 11명, 부상 1,772명. ([ČTK](https://www.ceskenoviny.cz/zpravy/po-explozich-v-srbske-tovarne-na-vybusniny-je-11-mrtvych-a-1772-zranenych/2914495), 게시 일자 미확인)
  - 사망 15명이라는 보도가 하나 있다. UNN이 RTS를 인용했고 부상은 1,770명이다. 다른 출처로 확인하지 못했다. ([UNN](https://unn.ua/en/news/in-serbia-there-are-already-15-dead-and-1770-injured-a-three-day-mourning-period-has-been-declared), 게시 일자 미확인)
- 구조: MUP는 706명을 투입했고 잔해에서 48명을 구조했다고 밝혔다. ([N1](https://n1info.rs/mup-spaseno-48-ljudi-iz-rusevina-u-baricu-na-terenu-706-pripadnika-mup-a/)) 경찰은 Barič에서 불발 폭발물을 수색했다(N1, 위 링크).
- 피해: 마을 일부가 파손됐다. 목격자는 N1에 "Barič는 더 이상 정착지로 존재하지 않는다"고 말했다. ([N1](https://n1info.rs/english/news/baric-no-longer-exists-as-a-settlement-eyewitness-recounts-horror-of-devastating-explosion/)) 피해 규모를 집계한 공식 수치는 찾지 못했다.
- 애도: 세르비아 정부는 12-13~12-15 사흘간 국가 애도 기간을 선포했다. ([N1](https://n1info.rs/english/news/serbia-declares-three-days-of-mourning-over-prva-iskra-factory-tragedy/))
- 원인: 밝혀지지 않았다. 국방장관 직무대행 Bratislav Gašić은 고의적 사보타주 가능성을 배제하지 않았다고 말했다. 조사가 진행 중이다. ([Al Jazeera, 2026-12-12](https://www.aljazeera.com/news/2026/12/12/serbia-factory-blast-what-we-know-about-the-disaster-and-its-implications), [IBTimes AU](https://www.ibtimes.com.au/serbia-baric-explosives-factory-blasts-1880357)) 이 공장에서는 1996년과 2006년에도 사망 사고가 있었다. ([Novosti](https://www.novosti.rs/drustvo/vesti/1680103/baric-namenska-industrija-eksplozija-tragedija))

**분류.** 원인이 정해지지 않은 산업 시설의 대형 폭발이다. 사상자가 많고 마을이 파손됐으며 국가 애도가 선포됐다. playbook 3b는 트래픽이 아니라 사건 자체로 분류하라고 한다. 이 사건은 대규모 인명·재산 피해를 낸 재난(산업 재난)이므로 `disaster`로 둔다. 다만 playbook의 `disaster` 예시는 자연재해다. 조사에서 고의적 행위로 밝혀지면 `shock`(돌발 사건)이 더 맞다. 이 판단은 사람이 바꿀 수 있다. 신뢰도는 `high`다. 여러 독립 언론과 USGS 기록이 장소와 시각에서 일치한다.

## 4. 남은 불확실성

- **언론 원문 미확인.** n1info.rs 등 언론 사이트는 이 세션의 network 허용 범위 밖이어서 열지 못했다(DNS 실패). 사실 서술은 모두 웹 검색 발췌문에 기댄다.
- **사상자 수.** 사망 7 → 11명, 부상 700 → 1,300 → 1,600~1,772명으로 바뀌었다. 15명 사망 보도는 한 출처뿐이다. docs/BEHAVIOUR.md 10절은 "사망 13명 이상"으로 적었지만, 이번 검색에서 13명이라는 출처는 찾지 못했다. 최종 수치는 세르비아 정부 발표로 확인해야 한다.
- **원인.** 사고인지 고의인지 알려지지 않았다. 이 보고서는 출처가 말한 것 이상을 추정하지 않는다.
- **트래픽 해석.** Maps 반응이 대피·이송 때문이라는 것은 추론이다. 우연일 확률도 약 5%다. 국가 단위 자료라 Beograd 지역의 기여만 따로 볼 수 없다.
- 분석 순서: 사건 2·4의 뉴스 검색을 각 id의 claim보다 먼저 일부 시작했다. 이 사건(1)은 분석 전에 claim했다(01:10Z).

## 5. 감지기에 대한 시사점

- 같은 사건이 USGS와 Wikipedia에서 서로 다른 id로 올라왔다(BEHAVIOUR.md 10절이 예상한 한계). 분석 단계에서 하나로 묶었다. 이름(Barič)과 날짜가 같은 항목을 detect 단계에서 묶을지는 사람이 판단할 일이다.
- Wikipedia 항목의 onset은 열람 일자의 시작(00:00Z)이고 나라가 없다. 그래서 트래픽 확인은 같은 사건의 USGS 항목이 있을 때만 가능했다. recalibration과 config 변경은 권고하지 않는다.

## 갱신 이력

### 갱신 1 (2026-12-15)

12-15에 다시 검색했다. n1info.rs, scmp.com, ibtimes.co.uk 원문은 이 세션에서 열지 못했고(DNS 실패) 웹 검색 발췌문에 기댄다. 원래 보고서(12-15 01:10Z)는 사망 최소 11명, 부상 약 1,600~1,772명, 원인 조사 중으로 적었다.

- **사망: 11명 → 13명 → 14명.**
  - 13명: 12-13에 시신 2구가 더 발견되어 11명에서 13명이 됐다. ([B92, "Two more bodies found following explosion in Barič"](https://www.b92.net/english/society/293135/two-more-bodies-found-following-explosion-in-baric/vest), [SCMP, "Death toll in Serbia explosives factory blast rises to 13"](https://scmp.com/news/world/europe/article/3377900/death-toll-serbia-explosives-factory-blast-rises-13), 두 기사 모두 게시 일자는 발췌문 기준 12-13로 보며 원문 미확인)
  - 14명: 내무장관 직무대행 Ivica Dačić가 2026-12-13에 Barič 사망자가 14명이라고 밝혔다. 이때 화재 진압은 아직 끝나지 않았다. ([Kosovo Online, 2026-12-13](https://www.kosovo-online.com/vesti/hronika/dacic-u-baricu-14-nastradalih-gasenje-pozara-jos-traje-13-12-2026), [N1](https://n1info.rs/vesti/dacic-broj-smrtno-stradalih-u-baricu-porastao-na-14/), [ČTK](https://www.ceskenoviny.cz/zpravy/mrtvych-po-explozich-v-srbsku-je-jiz-14-v-zemi-plati-statni-smutek/2914902), [IBTimes UK](https://www.ibtimes.co.uk/serbia-defence-plant-explosions-baric-death-toll-1838441))
  - 사망자 중에 소방관 1명과 경찰관 1명이 있다는 보도가 있다(IBTimes UK, 위 링크). 원래 보고서가 적은 단독 보도 "15명"(UNN)은 여전히 다른 출처로 확인하지 못했다.
- **부상: 약 1,600~1,772명 → 1,700명 이상(1,772명).** Novosti는 14명 사망, 1,700명 이상이 의료 지원을 받았다고 보도했다([Novosti](https://www.novosti.rs/hronika/nesrece/1680429/14-zrtava-eksplozije-baricu-vise-1-700-gradjana-potrazilo-lekarsku-pomoc), 게시 일자 미확인). 1,772명은 원래 보고서에 이미 있던 ČTK 수치다. 입원 중인 사람은 N1 영어판 제목 기준 118명이다([N1](https://n1info.rs/english/news/prosecutors-secure-baric-blast-site-as-118-remain-hospitalised-across-belgrade), 게시 일자 미확인).
- **대피.** 약 6,000명이 대피했고, 당국이 안전을 확인할 때까지 주민 귀가가 막혔다(IBTimes UK, 위 링크).
- **원인과 조사.** 원인은 여전히 밝혀지지 않았다. 대검찰청(Supreme Public Prosecutor's Office)이 사건을 조직범죄 검찰(JTOK)에 맡겼다. 앞서 Beograd 고등검찰청은 사건에서 손을 뗐다. JTOK 검사가 이른 아침부터 현장에 있었다. 국방장관 Bratislav Gašić은 사보타주를 배제하지 않았고 과실과 인적 오류도 살펴야 한다고 말했다. 대통령 직무대행은 원인을 추측하지 말라고 당부했다. ([Times of Oman, "Serbian prosecutors probe deadly blast"](https://timesofoman.com/article/180292-serbian-prosecutors-probe-deadly-blast-at-explosives-factory), [Kosovo Online, 2026-12-12](https://www.kosovo-online.com/en/news/politics/gasic-possibility-sabotage-prva-iskra-factory-baric-not-ruled-out-12-12-2026)) 이 보고서는 출처가 말한 것 이상을 추정하지 않는다.
- **분류.** 원인이 정해지지 않았으므로 `disaster`를 유지한다.
- **최종 여부.** 세르비아 정부가 최종 수치를 발표했다는 출처는 찾지 못했다. 12-13 시점 화재가 계속됐고 조사가 진행 중이다. 추적을 이어간다.
