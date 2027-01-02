# CAT-WIKI-2026-Bari-explosion — 세르비아 Barič, Prva Iskra 방산 화약 공장 폭발

> 최신 (2027-01-02 기준): 사망 21명(12-30 내무장관 직무대행 Ivica Dačić 발표, 병원에서 치료받던 M. M. 사망을 부검으로 확인), 부상 1,800명 이상(AP, 12-22), 점검한 건물 4,104채 중 947채(23%) 거주 불가(12-31경 Obrenovac 구청). 원인은 아직 공식 확인되지 않았고, 조직범죄 검찰(JTOK)이 Eurojust 전문가의 도움을 받아 수사 중이며 체포·기소 보도는 없다.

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

### 갱신 2 (2026-12-19)

7일 점검(12-19)에 다시 검색했다. tribuneindia.com, en.wikipedia.org는 이 세션에서 열지 못했고(DNS 실패, network 허용 범위 밖) 사실 서술은 모두 웹 검색 발췌문에 기댄다. 갱신 1(12-15)은 사망 14명, 1,700명 이상(1,772명) 의료 지원, 입원 118명(N1), 원인 조사 중으로 적었다.

- **사망: 14명 → 16명.** 세르비아 내무부(MUP)는 2026-12-18에 Barič의 "Prva iskra – namenska proizvodnja" 공장 폭발과 화재로 16명이 숨졌다고 발표했다. 14명은 신원이 확인됐고 2명은 아직 확인 중이다. MUP는 확인된 사람의 이니셜을 공개했다. 사망자 가운데 소방구조대원 1명이 있고, 나머지 15명 가운데 헌병대(Žandarmerija) 대원 1명이 있다. ([Tanjug, "MUP: U eksploziji u Bariču poginulo 16 osoba"](https://www.tanjug.rs/srbija/hronika/307708/mup-u-eksploziji-u-baricu-poginulo-16-osoba-za-dve-osobe-utvrduje-se-identitet/vest), [Insajder](https://insajder.net/drustvo/mup-identifikovano-14-od-za-sada-16-stradalih-u-pozaru-i-eksploziji-u-baricu), [Kosovo Online](https://www.kosovo-online.com/vesti/drustvo/mup-srbije-u-baricu-utvrdjeno-za-sada-da-je-stradalo-16-osoba-za-14-utvrdjen), [Naslovi.net/Newsmax Balkans, 2026-12-18](https://naslovi.net/2026-12-18/newsmax-balkans/mup-identifikovao-14-stradalih-u-eksploziji-u-baricu-potvrdjena-smrt-16-osoba/42760735), [ANI, 2026-12-19](https://www.aninews.in/news/world/middle-east/death-toll-rises-to-16-in-serbias-prva-iskra-factory-accident-48-rescued-fire-extinguished20261219045214/)) 앞서 Dačić는 마을 밖에서 숨진 2명을 부검하며 폭발과의 관련을 확인 중이라고 말했다([Novosti](https://www.novosti.rs/hronika/nesrece/1680808/dacic-baricu-moguce-ima-jos-zrtava-dve-preminule-osobe-van-naselja-na-obdukciji-utvrdjuje-veza-eksplozijom), 게시 일자 미확인). 늘어난 2명이 이들인지는 확인하지 못했다. 원래 보고서가 적은 단독 보도 "15명"(UNN)은 여전히 다른 출처로 확인되지 않았다.
- **폭발 시각(MUP).** MUP 발표를 전한 보도는 폭발과 화재가 2026-12-12 현지 03:14경 일어났다고 적었다(위 MUP 발표 보도). 원래 보고서는 언론의 "03:30경"과 USGS 폭발 기록 02:40:36Z(현지 03:40)를 적었다. USGS 기록은 연쇄 폭발 가운데 하나를 잡은 것일 수 있다(추론). 원래 보고서의 두 시각은 출처가 적은 대로이므로 정정하지 않고, MUP 시각을 함께 적는다.
- **부상과 입원.** 의료 지원을 받은 사람은 여전히 1,700명 이상(1,772명)이다. 이를 늘린 공식 집계는 찾지 못했다. 1,800명 이상이라는 보도도 있으나 공식 출처는 확인하지 못했다. 보건부는 Barič 참사 부상자 212명이 세르비아 전역에서 병원 치료를 받고 있고 그중 207명이 입원 중이라고 밝혔다([Novosti, "Oglasilo se Ministarstvo zdravlja"](https://www.novosti.rs/drustvo/vesti/1681391/oglasilo-ministarstvo-zdravlja-najnovije-informacije-stanju-povredjenih-barica), 게시 일자 미확인. 검색 발췌문은 12-16 기준, 중환자 23명이라고 적었으나 원문 미확인). 갱신 1의 118명은 N1 제목상 Beograd 내 입원 수여서 범위가 다르다. 군사의학원(VMA)은 입원 당시 14명이 생명이 위독했다고 밝혔다([Novosti](https://www.novosti.rs/drustvo/vesti/1680590/14-pacijenata-bilo-vitalno-ugrozeno-oglasili-vma-stanju-povredjenih-baricu), 게시 일자 미확인). 중화상자 2명은 사고 당일 빈 종합병원으로 옮겨졌다(Simple English Wikipedia "2026 Barič explosion" 발췌문, 일자 미확인).
- **구조와 화재.** 잔해에서 48명이 구조됐다(갱신 전과 같음). 비상관리 부문 979명이 투입됐다(ANI, 2026-12-19). 비상관리 책임자 Luka Čaušić은 Blok B 화재를 진화했고 Blok A 일부가 연기를 내고 있다고 말했다([N1](https://n1info.rs/vesti/causic-ugasen-pozar-u-bloku-b-fabrike-prva-iskra/), 게시 일자 미확인). 화재는 폭발 5일 뒤 완전히 꺼졌다는 보도가 있다([Pollar](https://pollar.news/en/event/bari-factory-blast-fire-out), 게시 일자 미확인).
- **원인과 조사.** 원인은 여전히 밝혀지지 않았다. 조직범죄 검찰(JTOK)이 현장 감식과 증거 수집을 지휘한다(위 MUP 발표 보도). 수사관들은 보안 카메라 영상과 컴퓨터 장비를 확보했다. 공장 안이 거의 다 타서 증거 수집이 어려울 수 있다는 보도가 있다([Danas](https://www.danas.rs/vesti/drustvo/istraga-eksplozija-baric-prva-iskra-pozar-dokazi/), 게시 일자 미확인). 국방장관 직무대행은 여전히 사보타주 가능성을 배제하지 않았다(ANI, 2026-12-19). 이 보고서는 출처가 말한 것 이상을 추정하지 않는다.
- **피해와 지원.** EU가 피해 지역 정리와 기반시설 복구에 6,000만 유로를 배정할 계획이라는 보도가 있다. 집계 사이트 발췌문뿐이어서 EU 원문으로 확인하지 못했다. 피해 규모를 집계한 공식 수치는 여전히 찾지 못했다.
- **분류.** 원인이 정해지지 않았으므로 `disaster`를 유지한다.
- **최종 여부.** MUP는 16명을 "현재까지(za sada)"의 수로 밝혔고 2명의 신원이 확인 중이다. 원인도 정해지지 않았다. 최종 조건이 성립하지 않으므로 추적을 이어간다.

### 갱신 3 (2026-12-26)

14일 점검(12-26)에 다시 검색했다. danas.rs, usnews.com 원문은 이 세션에서 열지 못했고(DNS 실패, network 허용 범위 밖) 사실 서술은 모두 웹 검색 발췌문에 기댄다. 갱신 2(12-19)는 사망 16명(12-18 MUP), 1,700명 이상(1,772명) 의료 지원, 병원 치료 중 212명(보건부), 원인 조사 중으로 적었다. 이번 점검에서 앞선 서술과 어긋나는 사실은 찾지 못했다.

- **사망: 16명 → 20명.** 내무장관 직무대행 Ivica Dačić는 2026-12-22에 Barič "Prva iskra" 공장 폭발 사망자가 20명이 됐다고 밝혔다. 16명이 확인된 뒤 4명은 법의학연구소(Institut za sudsku medicinu)의 확인을 기다리고 있었다. 연구소 보고서는 그중 3명이 폭발로 숨졌다고 확인했고, 1명이 Zemun 병원(KBC Zemun)에서 더 숨졌다. Dačić는 폭발 원인 규명은 검찰 소관이라고 말했다. ([Naslovi.net/Radio 021, 2026-12-22](https://naslovi.net/2026-12-22/radio-021/dacic-broj-stradalih-u-baricu-porastao-na-20/42773589), [Vreme](https://vreme.com/razno/dacic-u-baricu-potvrdjeno-20-zrtava-eksplozije/), [US News/AP, 2026-12-22](https://www.usnews.com/news/business/articles/2026-12-22/death-toll-from-serbias-explosives-factory-blasts-climbs-to-20), [Al Jazeera, 2026-12-22](https://aljazeera.com/news/2026/12/22/death-toll-in-serbia-blasts-rises-to-20-as-russia-denies-involvement)) 일부 보도는 4명 모두가 폭발과 관련됐다고 적어 세부 표현이 갈린다. 20명이 최종 수치라는 공식 발표는 찾지 못했다.
- **부상과 입원: 1,700명 이상(1,772명) → 1,800명 이상.** AP는 폭발로 1,800명 이상이 다쳤다고 보도했다(US News/AP, 2026-12-22, 위 링크). 공식 누계를 직접 밝힌 정부 발표는 찾지 못했다. UKC Srbije 응급센터(Urgentni centar)에는 Barič 환자 18명이 있고 그중 9명이 중상이다([Naslovi.net/RTV, 2026-12-23](https://naslovi.net/2026-12-23/rtv/nastavlja-se-popis-stete-i-utvrdjivanje-bezbednosti-objekata-u-baricu-od-18-pacijenata-u-urgentnom-centru-devetoro-sa-teskim-povredama/42777598), [Telegraf](https://www.telegraf.rs/vesti/srbija/4456710-u-urgentnom-centru-18-pacijenata-iz-barica-devetoro-sa-teskim-povredama), 게시 일자 미확인). 보건부가 갱신 2의 212명 이후 전국 입원 수를 새로 밝혔다는 출처는 찾지 못했다. 복구 중 지붕에서 떨어져 6명이 다쳤다는 군사의학원(VMA) 발표가 있다([N1](https://n1info.rs/vesti/vma-sestoro-ljudi-iz-barica-povredjeno-pri-padu-sa-krovova-prilikom-popravki/), 12-24경, 게시 일자 미확인). 폭발 부상자 수에는 넣지 않는다.
- **피해(새 수치).** 건물 2,426채를 점검했고, 984채는 안전, 859채는 일시 사용 불가, 583채는 완전 사용 불가로 판정됐다. 주민 신고 1,634건 가운데 874건을 위원회가 처리했다. ([Republika](https://republika.rs/vesti/drustvo/790644/baric-obrenovac-eksplozija-sanacija-objekti), [Naslovi.net, 2026-12-25](https://naslovi.net/2026-12-25/naslovi-ai/baric-posle-eksplozije-nastavlja-se-procena-stete-i-obnova-mreze/42790440), [N1 블로그](https://n1info.rs/vesti/blog-baric-eksplozija-sanacija-kua)) Šapić(보도 제목 표기, 직함은 발췌문에 없음)은 Barič에서 지금까지 평가로 손상 건물의 약 60%가 일시 또는 완전 사용 불가라고 말했다([021.rs, "Dve nedelje od tragedije u Bariču"](https://www.021.rs/info/srbija/465926/dve-nedelje-od-tragedije-u-baricu-nastavlja-se-popis-stete-oko-60-odsto-objekata-neupotrebljivo), 12-26경, [Vojvođanski reporter](https://vojvodjanskireporter.rs/sapic-u-baricu-prema-dosadasnjim-procenama-60-odsto-ostecenih-objekata-privremeno-ili-potpuno-neupotrebljivo/)). 피해 조사는 계속되고 있다. 보건기관 Batut은 복구 중 석면 노출에 대한 권고를 냈다(021.rs, 위 링크).
- **수사.** 조직범죄 검찰(JTOK)이 계속 수사를 지휘한다. 이번 점검까지 체포나 기소 보도는 찾지 못했다.
  - 국방장관 직무대행 Bratislav Gašić은 2026-12-16 검찰 지시로 대테러 부서에서 시민 자격으로 진술했고, JTOK는 그의 휴대전화를 수색·감식을 위해 압수했다고 N1에 확인했다([N1 English](https://n1info.rs/english/news/caretaker-defense-minister-questioned-over-baric-factory-blast-on-prosecutors-orders/), [Kosovo Online, 2026-12-16](https://www.kosovo-online.com/vesti/hronika/ministar-gasic-saslusan-zbog-eksplozije-u-baricu-16-12-2026), [444.hu, 2026-12-17](https://444.hu/2026/12/17/baricsi-robbanas-lefoglaltak-a-tavozo-kormany-vedelmi-miniszterenek-mobiljat)). 갱신 2 이전 일이지만 앞선 갱신에 없던 사실이어서 적는다.
  - 공장 대표 Stanoje Biočanin은 JTOK 검사 지시로 경찰(UKP)에서 진술했고, 수년간 폭발물 보관 공간이 부족하다고 당국에 경고했다고 주장했다([Novosti](https://www.novosti.rs/planeta/svet/1681130/baric-eksplozija-prva-iskra-ukp-stanoje-biocanin), [N1 English](https://n1info.rs/english/news/prva-iskra-ceo-claims-he-repeatedly-warned-of-inadequate-explosives-storage/), 게시 일자 미확인).
  - 국방장관 비서실장이자 공장 감독이사회 구성원인 준장 Nikola Matović이 JTOK에서 시민 자격으로 진술했다. 피의자 신분은 아니라고 보도됐다. ([Nova.rs, 2026-12-23](https://nova.rs/vesti/hronika/sef-kabineta-ministra-odbrane-nikola-matovic-saslusan-u-jtok-zbog-eksplozije-u-fabrici-prva-iskra-u-baricu/), [Naslovi.net/Kurir, 2026-12-23](https://naslovi.net/2026-12-23/kurir/sef-kabineta-ministra-odbrane-pozvan-na-informativni-razgovor-brigadni-general-nikola-matovic-daje-iskaz-u-jtok-u-zbog-eksplozije-u-baricu/42780722))
  - 대검찰청이 EU 사법협력기구 Eurojust에 도움을 요청했고 Eurojust 전문가들이 세르비아에 왔다([Al Jazeera, 2026-12-21](https://aljazeera.com/news/2026/12/21/russia-rejects-links-to-serbia-blast-as-eu-investigators-launch-probe)). 검사 Goran Ilić은 외국 검사는 수사에 참여하지 않고 국내 기관이 수사를 맡는다고 말했다([Mondo](https://mondo.rs/Info/Drustvo/a2331999/tuzilac-goran-ilic-o-istrazi-eksplozije-u-baricu.html), 게시 일자 미확인).
- **원인.** 공식 원인은 여전히 정해지지 않았다. 사보타주, 과실, 안전 규정 위반이 모두 검토 대상이라고 보도됐다([Novaya Gazeta Europe, 2026-12-22](https://novayagazeta.eu/articles/2026/12/22/kremlin-denies-it-was-involved-in-explosion-at-serbian-defence-plant-that-killed-20-en-news)). 미국 정보기관의 예비 평가가 러시아 군 정보기관(GRU)을 지목한다는 보도가 있고(AP 소식통 인용, [RFE/RL](https://rferl.org/a/kremlin-serbia-explosives-plant-blast-denial/33925757.html), Novaya Gazeta Europe, 2026-12-22), 크렘린 대변인 Dmitry Peskov은 관여를 "단호히" 부인했다([Anadolu](https://aa.com.tr/en/europe/kremlin-denies-reported-russian-involvement-in-deadly-serbian-factory-blasts/4167438), [Moscow Times, 2026-12-22](https://themoscowtimes.com/2026/12/22/kremlin-denies-role-in-serbia-explosives-blast-as-death-toll-rises-to-20-a812595)). 이것은 보도된 정보기관 평가이며 세르비아 수사기관의 결론이 아니다. 이 보고서는 출처가 말한 것 이상을 추정하지 않는다.
- **분류.** 원인이 정해지지 않았으므로 `disaster`를 유지한다.
- **최종 여부.** 사망자가 12-22에 다시 늘었고, 20명을 최종 수치로 밝힌 발표는 없으며, 원인도 정해지지 않았다. 최종 조건이 성립하지 않으므로 추적을 이어간다(다음 주 점검).

### 갱신 4 (2027-01-02)

21일 점검(01-02)에 다시 검색했다. 언론 원문은 이 세션의 network 허용 범위 밖이어서 사실 서술은 모두 웹 검색 발췌문에 기댄다. 갱신 3(12-26)은 사망 20명, 부상 1,800명 이상, 건물 2,426채 점검에 583채 완전 사용 불가·859채 일시 사용 불가, 원인 미확정으로 적었다. 이번 점검에서 앞선 서술과 어긋나는 사실은 찾지 못했다.

- **사망: 20명 → 21명.** 내무장관 직무대행 Ivica Dačić는 2026-12-30에 부검 결과 21번째 희생자가 확인됐다고 밝혔다. 이니셜 M. M.인 사람으로, 공장 화재와 폭발에서 입은 부상으로 병원에서 숨졌다. ([Nova.rs/Naslovi.net, 2026-12-30](https://naslovi.net/2026-12-30/nova/dacic-potvrdjena-21-zrtva-tragedije-u-baricu-preminula-u-bolnici-nakon-eksplozije-u-prvoj-iskri/42811407), [N1](https://n1info.rs/vesti/broj-zrtava-u-eksploziji-u-baricu/), [Novosti](https://www.novosti.rs/drustvo/vesti/1685898/potvrdjena-21-zrtva-tragedije-baricu-preminula-bolnici-nakon-eksplozije-prvoj-iskri), [Euronews, 2026-12-31](https://euronews.com/2026/12/31/death-toll-from-serbia-munitions-factory-blasts-climbs-to-21-interior-minister-says), [The Hill/AP](https://thehill.com/homenews/ap/ap-international/ap-death-toll-from-serbias-factory-blasts-climbs-to-21)) 22번째 희생자 보도는 찾지 못했다. 21명이 최종 수치라는 공식 발표도 없다.
- **부상과 입원: 새 집계 없음.** Euronews(12-31)는 1,700명 이상으로 적었다. 갱신 3의 1,800명 이상(AP, 12-22)을 바꿀 정부 발표는 찾지 못했다. 입원 수는 12-23의 응급센터 18명(중상 9명) 이후 새 수치가 없다.
- **건물 피해: 2,426채 점검 → 4,104채 점검, 947채(23%) 거주 불가.** Obrenovac 구청 집계를 전한 021.rs에 따르면 30%는 큰 구조 보강, 47%는 작은 수리가 필요하다([021.rs](https://www.021.rs/info/srbija/466354/u-zoni-barica-947-objekata-neupotrebljivo-za-stanovanje-pregledano-vise-od-4100), 12-31경, 게시 일자 미확인). RTS는 4,200채 점검에 약 4분의 1이 1차 평가로 사용 불가라고 전했다([RTS/Naslovi.net, 2026-12-31](https://naslovi.net/2026-12-31/rts/potvrdjena-jos-jedna-zrtva-tragedije-u-baricu-cetvrtina-od-4-200-pregledanih-objekata-neupotrebljiva/42811656), [Vreme](https://vreme.com/vesti/baric-21-zrtva/)). Novosti(12-31)는 2,429채로 적었는데([Novosti](https://www.novosti.rs/drustvo/vesti/1685945/baric-darko-glavas-najnviji-izvestaj-31-decembar-pregled-objekata-crvena-zona-najnovije-vesti)) 집계 주체나 범위가 다른 수로 보인다(추론). 분류 기준이 갱신 3의 "완전/일시 사용 불가"와 같은지 확인하지 못했으므로 583채가 947채로 늘었다고 읽지 않는다. 구청 수치는 1차 평가다.
- **이재민과 지원.** 주민을 받던 Beograd 박람회장(Sajam) 수용소는 12-30에 문을 닫았다(Vreme·RTS 보도의 검색 발췌문). 주민들이 지원금을 받기 시작했다는 보도가 있다([Euronews Srbija/Naslovi.net, 2026-12-30](https://naslovi.net/2026-12-30/euronews/zavrseni-pregledi-4-200-objekata-u-baricu-cetvrtina-neupotrebljiva-mestani-preuzimaju-novcanu-pomoc/42810944)). 세르비아는 새해맞이 공개 행사를 대부분 취소했다([Informat.ro](https://informat.ro/en/international/serbia-cancels-new-years-eve-events-after-baric-explosion-154388)).
- **원인과 수사.** 공식 원인은 여전히 정해지지 않았다. Dačić는 현장 감식과 증거 수집이 JTOK 소관이며 경위를 아직 밝히는 중이라고 했고, 당국은 사보타주를 배제하지 않는다(Euronews, 위 링크). Eurojust 전문가가 돕고 있다. AP가 전한 미국과 동맹국 정보기관의 의심(러시아의 사보타주)은 보도된 평가일 뿐이며 러시아는 부인한다. 체포나 기소 보도는 찾지 못했다. 이 보고서는 출처가 말한 것 이상을 추정하지 않는다.
- **분류.** 원인이 정해지지 않았으므로 `disaster`를 유지한다.
- **최종 여부.** 사망자가 12-30에 또 늘었고 원인도 정해지지 않아 `--final` 조건은 성립하지 않는다. 다만 다음 주 점검 시각이 발생 후 28일 한도(2027-01-09 00:00Z)를 넘으므로 예정된 점검은 이번이 마지막이다. 이 뒤의 변화는 자동으로 확인되지 않는다.
