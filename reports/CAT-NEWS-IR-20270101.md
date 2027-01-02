# CAT-NEWS-IR-20270101 — 미국·이스라엘의 이란(IR) 공습 재개와 이란 인터넷 전국 두절 (2027-01-02 새벽, 현지)

- 분류: `shock` / 신뢰도: `high` (공습). 함께 일어난 인터넷 두절은 별도로 적는다: 의도적 차단(`shutdown`) 정황이 강하지만 이란 정부의 발표는 없다.
- 재현 조건: `python3 -m sentinel detect` (live, as_of 2027-01-02T07:09Z; 호출자가 실행한 출력 사용, 재실행하지 않음)
- 분석 시점: 2027-01-02 07:20~08:00Z 경
- 이란 현지 시각은 UTC+3:30, 이스라엘은 UTC+2, 미 동부(ET)는 UTC−5로 계산했다.

## 1. 한 줄 결론

2027-01-02(토) 새벽 현지 01:30~02:30 사이(2027-01-01 22:00~23:00Z, 출처마다 다름) 미국과 이스라엘이 Tehran, Mashhad를 비롯한 이란 전역을 공습하기 시작했고, 이란은 같은 새벽 이스라엘과 걸프·요르단의 미군 주둔지를 향해 미사일과 드론을 쏘았다. 이란 쪽 사망은 이란 국영·준국영 매체 집계로 최소 20명(CNN, 01-02)에서 약 25명(01-02 새벽 보도)이며 확정된 전국 집계는 없다. 이란의 인터넷은 이란 매체가 적은 첫 폭발(22:00~22:40Z)보다 약 40~80분 **뒤인** 23:20Z(현지 02:50)에 무너져 10분 단위로 응답 주소 블록의 약 90%가 사라졌다. 사람들이 화면을 떠난 것이 아니라 연결이 끊긴 것이다. NetBlocks는 당국이 남은 망까지 내리고 있다고 했으나, 이란 정부가 차단을 명령했다는 공식 발표는 찾지 못했다.

## 2. 감지 내용

| 항목 | 값 |
|---|---|
| 출처 / 종류 | GDELT 기사 제목, `news burst` |
| tier | notable |
| 사실 | 6시간 창의 무력 공격 관련 제목 133건 중 61건(46%)이 이란, 앞 창은 0% |
| onset / until | 2027-01-01T20:45Z (onset_epoch 1798836300) / 1798879500 |
| 예시 제목 | "US, Israel launch new airstrikes against Iran after months-long lull in fighting", "Trump Announces U.S. Airstrikes Against Iran in New Operation" |
| country | IR |

**onset은 공습 시각이 아니다.** 20:45Z는 규칙에 맞은 첫 제목의 시각이다. GDELT 원자료를 직접 읽어 보니 20:45Z 파일에서 규칙에 맞는 이란 제목은 "… as more Iran bombings loom"(Daily Mail)으로, 공습을 예상하는 기사다. 이란에서 폭발이 들렸다는 제목은 23:15Z 파일부터 나온다(23:00Z 파일에는 Khamenei가 "targeted building" 안에 있었다는 Mirror 실시간 기사 제목이 하나 있다).

**IR 트래픽 (detector, 20:45Z부터 12시간 중 9시간 확인): `dark`.**

| 제품 | 자기 범위를 넘은 연속 구간 | 최대 변화 | 자기 꼬리 대비 |
|---|---|---|---|
| search | 11 bin (5.5시간) | −83% | 2.82배 |
| maps | 11 bin | −89% | 3.29배 |
| gmail | 11 bin | −84% | 2.98배 |

이란은 01-02T01:00Z부터 `dark_countries`(출력 시점 4.5시간)이고 `quarantined`다. youtube는 이 목록에 없다(3절 참조).

## 3. 판정 근거

기사 내용은 모두 웹 검색 발췌문 기준이다(4절). IODA, RIPEstat, GDELT 수치는 이 분석에서 직접 읽은 원자료다.

### 3.1 무슨 일이 있었나

**누가, 어디를.**
- Trump 대통령은 미국이 "missile, aerial, and drone attack"으로 이란을 쳤다고 발표했고 이스라엘과의 합동 작전이라고 했다. CENTCOM은 IRGC를 상대로 "major combat operations"를 시작했다고 했다. ([CNN](https://www.cnn.com/2027/01/01/world/live-news/us-iran-strikes), [CBS](https://www.cbsnews.com/live-updates/us-airstrikes-iran-trump-tehran/), [Middle East Eye](https://www.middleeasteye.net/live-blog/live-blog-update/centcom-says-major-combat-operations-against-irgc-underway)) 그보다 앞서 백악관과 CENTCOM이 공습을 부인했다는 보도가 있었다([Times of Israel 01-01](https://www.timesofisrael.com/liveblog-january-1-2027/), [NewsBytes](https://www.newsbytesapp.com/news/world/us-denies-strikes-amid-iran-explosions/story)).
- 이스라엘군은 첫 공습이 이란 서부·중부의 군 지휘관, 미사일 발사대, 방공망을 겨눴다고 했다([ABC Australia](https://www.abc.net.au/news/2027-01-02/explosions-heard-iran-tehran-mashhad-donald-trump-us/107551110)).
- 폭발이 보도된 곳: Tehran, Mashhad, Tabriz, Sanandaj, Karaj, Isfahan, Hamadan, Ahwaz, Abadan, Dezful, Qazvin, Ilam 등([Al-Monitor](https://www.al-monitor.com/originals/2027/01/us-israel-launch-new-strikes-against-iran-explosions-heard-nationwide)). 이란 적신월사 총재는 31개 주 가운데 27개가 넘는 주가 공격받았다고 했다([UrduPoint](https://www.urdupoint.com/en/pakistan/iran-attacks-bandar-abbas-civilians-killed-2325285.html)).
- 이란 원자력청은 Fordow 핵시설이 공격받았다고 했다([CNN](https://www.cnn.com/2027/01/01/world/live-news/us-iran-strikes)). CENTCOM은 GBU-43(MOAB) 폭탄을 이란의 섬 하나에 떨어뜨렸다고 확인했다([Al-Monitor](https://www.al-monitor.com/originals/2027/01/us-israel-launch-new-strikes-against-iran-explosions-heard-nationwide)).

**언제.** 분 단위 시작 시각은 확정하지 못했다.

| UTC (01-01) | 이란 현지 (01-02) | 근거 |
|---|---|---|
| 약 22:00 | 약 01:30 | 작전 시작(Al-Monitor, "17:00 ET"); IRIB 통신의 Mashhad Javadiyeh 폭발 3건 보도([iribnews](https://www.iribnews.ir/fa/news/6009110/%D8%B4%D9%86%DB%8C%D8%AF%D9%87-%D8%B4%D8%AF%D9%86-%D8%B5%D8%AF%D8%A7%DB%8C-3-%D8%A7%D9%86%D9%81%D8%AC%D8%A7%D8%B1-%D8%AF%D8%B1-%D9%85%D8%B4%D9%87%D8%AF)) |
| 약 22:30 | 약 02:00 | 공습 시작([Fararu](https://fararu.com/fa/news/1028385/%D8%AC%D8%B2%D8%A6%DB%8C%D8%A7%D8%AA-%D8%A7%D9%86%D9%81%D8%AC%D8%A7%D8%B1-%D8%B4%D9%87%D8%B1%D9%87%D8%A7%DB%8C-%D9%85%D8%AE%D8%AA%D9%84%D9%81-%DA%A9%D8%B4%D9%88%D8%B1)) |
| 22:37 | 02:07 | Tehran 동부·남동부 폭발(Tasnim, 검색 발췌문) |
| 약 23:00 | 약 02:30 | 폭격 재개([net4people #697](https://github.com/net4people/bbs/issues/697)) |
| 23:04 | 02:34 | CNN 첫 속보(6:04 p.m. ET); 이스라엘 구급대(MDA) 부상 집계의 시작 시각(01:04 현지, Fox News) |
| 23:10 | 02:40 | RFE/RL 첫 기록(00:10 CET) |
| 23:43 | 03:13 | Trump의 확인을 전한 CNN 속보(6:43 p.m. ET) |

**이란의 대응.** IRGC는 작전명 "Manifest Triumph"(Wikipedia 표기 "Fath al-Mobin"과 같은 작전으로 보임)의 첫 파상 공격으로 이스라엘 국방부와 Palmachim·Haifa 기지, Qatar Al Udeid, Kuwait Ali Al Salem, UAE Al Minhad, Saudi Arabia Al-Kharj 등을 쳤다고 주장했다. 피해 주장은 독립적으로 확인되지 않았다. ([Press TV](https://www.presstv.co.uk/Detail/2027/01/02/784622/irgc-pummels-us-israeli-sources-of-aggression-israeli-war-ministry-in-sweeping-missile-drone-strikes), [Arab Times](https://www.arabtimesonline.com/news/iran-claims-missile-and-drone-strikes-hit-israeli-and-us-military-installations-across-gulf-claims-unverified/)) Saudi Arabia는 탄도미사일 5발, Jordan은 7발을 요격했다고 했고, 이스라엘에는 수십 발이 날아왔다([Gulf News](https://gulfnews.com/world/gulf/iran-attacks-gulf-states-and-israel-as-jordan-shoots-down-seven-missiles-1.500802968), [Times of Israel](https://www.timesofisrael.com/liveblog-january-2-2027/)).

**인명 피해 (모두 01-02 보도, 초기 수치. 서로 겹칠 수 있어 합치지 않는다).**

| 어디 | 수치 | 누가 말했나 |
|---|---|---|
| 이란 전국 | 최소 20명 사망 | 이란 국영 계열 매체 집계, [CNN](https://www.cnn.com/2027/01/01/world/live-news/us-iran-strikes) |
| 이란 전국 | 약 25명 사망 | 당국·국영 매체 발표를 모은 새벽 보도(검색 발췌문, 원 매체 특정 못 함) |
| Fars주 | 13명 사망, 20명 이상 부상 | 부지사 Ahmad Ahmadzadeh, IRNA·ISNA ([1news.az](https://1news.az/en/news/20270102095008148-Thirteen-people-killed-and-20-injured-in-Iran-s-Fars-province-due-to-U-S-and-Israeli-strikes), [Channels TV](https://www.channelstv.com/2027/01/02/13-killed-20-injured-as-us-israel-rekindle-war-against-iran/)) |
| Bandar Abbas | 4명 사망(여성 2, 10대 소년 1, 한 살 여아 1) | 이란 국영 TV |
| Tabriz | 민간인 3명 사망 | IRNA, CNN 인용 |
| Mashhad | 2명 사망, 20명 부상 | Fars 통신 ([Sputnik](https://sputnikglobe.com/20270102/two-people-killed-20-others-injured-in-us-israeli-strikes-on-irans-mashhad---fars-1125339087.html)) |
| Khuzestan주 | 1명 사망, 5명 부상 | ISNA, CNN 인용 |
| Jajarm | 25명 부상 | IRNA, CNN 인용 |
| 이스라엘 | 직접 피격 사상자 보고 없음. 대피 중 경상 108명(67명 병원) | MDA, 현지 08:00까지 ([Times of Israel](https://www.timesofisrael.com/liveblog_entry/mda-calls-for-blood-donations-says-108-lightly-hurt-so-far-while-rushing-to-shelter)) |
| UAE | 인도인 1명 사망, 2명 부상(Dubai Nad Al Sheba, 요격 파편) | Dubai 공보처 ([BNO](https://bnonews.com/index.php/2027/01/1-killed-2-injured-as-debris-hits-building-in-dubai-during-iranian-missile-attack/)) |
| Iraq | PMF 대원 10명 사망, 10명 부상. 공격 주체는 밝혀지지 않음 | PMF ([KIPRINFORM](https://www.kiprinform.com/en/news/iraqi-militia-alliance-says-strikes-across-iraq-killed-10-of-its-members-and-wounded-10/), [Rudaw](https://rudaw.net/english/categories/iraq/1080875/iraqi-pm-condemns-deadly-strikes-vows-iraq-will-not-become-battleground-for-settling)) |
| 미군 | 사상자 발표를 찾지 못함 | — |

- 지도부: 이란 국영 매체는 전 핵협상 대표 Saeed Jalili의 사망을 확인했다([Arab News](https://www.arabnews.com/middle-east/iran-ex-nuclear-negotiator-saeed-jalili-killed-in-us-israel-strikes-state-media-3018547)). Ali Bagheri Kani도 숨졌다는 이란 매체 보도가 있다([Siasat](https://www.siasat.com/senior-iranian-official-ali-bagheri-kani-killed-in-us-israeli-strikes-3612041/)).
- **최고지도자 Mojtaba Khamenei의 생사는 확인되지 않았다.** 이스라엘은 그가 Mashhad에서 숨졌다고 본다고 미국에 알렸고(Axios, [BNO](https://bnonews.com/index.php/2027/01/israel-tells-u-s-it-believes-irans-supreme-leader-mojtaba-khamenei-was-killed-axios/)), Trump는 가능성을 "50-50, maybe 70-30"이라고 했다(NYT 인터뷰). 이란의 공식 발표는 없다.

### 3.2 인터넷은 언제 어떻게 끊겼나

**IODA, 이란 국가 신호 (직접 읽음).**

| UTC | ping-slash24 (응답 /24) | merit-nt (고유 주소) |
|---|---|---|
| 01-01 22:00~23:10 | 11,465~11,536 (평소 수준) | 18.6~25.2 |
| 23:20 | 6,969 (−39%) | 17.0 |
| 23:30 | 1,470 (−87%) | 5.2 |
| 01-02 00:00 | 1,204 (−90%) | 5.2 |
| 01:00~03:40 | 1,131~1,171 | 3.6~7.8 |
| 03:50 → 04:00 | 841 → 510 (−96%) | 4.8 → 1.6 |
| 04:10~07:00 | 498~519 | 1.6~4.2 |

- 두 단계로 떨어졌다: 23:20Z(현지 02:50)의 붕괴와 03:50Z(현지 07:20)의 추가 하락.
- IODA의 `bgp`는 01-01 20:00Z 이후 값이 없다. 이란만이 아니라 DE, US, IQ, IL도 같은 시각에 멈췄으므로 IODA 쪽 수집 지연이다. 그래서 경로는 RIPEstat으로 보았다: IPv4 prefix는 22:15Z 8,448 → 01-02T01:50Z 8,398로 거의 그대로이고(−0.6%), IPv6 prefix는 435 → 23:30Z 285 → 23:55Z 222 → 211로 절반이 철회됐다(−51%).
- 같은 시각 IL, IQ, KW, BH, QA, AE, JO, LB의 ping-slash24는 평탄했다.
- 다른 관측도 같은 시각을 가리킨다. Cloudflare Radar는 MCCI(AS197207), Mobinnet(AS50810), Irancell(AS44244), TCI(AS58224)의 HTTP 트래픽이 "23:15 UTC부터" 떨어졌다고 했다([net4people #697](https://github.com/net4people/bbs/issues/697)의 인용). Blackout Map 자료로는 감시 서버의 응답률이 현지 02:50에 약 99%, 03:00에 40% 미만이다([Digiato](https://digiato.com/iran-technology-news/iran-is-in-the-midst-of-a-near-total-internet-blackout) 또는 이를 옮긴 매체의 검색 발췌문). NetBlocks는 연결 수준이 평소의 8%, 이후 2%로 떨어졌다고 했다([Iran International](https://www.iranintl.com/en/202701015485), [NetBlocks](https://mastodon.social/@netblocks/117890444697068786)).

**순서.** 첫 폭발 보도(22:00~22:40Z) → 영어권 첫 속보(약 23:00Z) → 인터넷 붕괴(23:15~23:30Z) → Trump의 확인(23:43Z 이전). 트래픽은 첫 폭발 **뒤에** 떨어졌다. 간격은 이란 매체의 시각으로 약 40~80분이고, 가장 늦은 추정(약 23:00Z)을 써도 약 20분이다. 공습보다 먼저 떨어졌다는 근거는 없다. Digiato도 "전쟁 재개 약 한 시간 뒤"라고 적었다.

**Google 트래픽(IODA gtr 원값).** 23:00Z 구간에 maps(9.24억→10.37억)와 gmail(29.9억→33.4억)이 직전 구간보다 올랐다. 전날 같은 구간에는 둘 다 줄었다. 사람들이 깨어 움직인 짧은 흔적으로 보이나(추론, 통계 검정은 하지 않았다) 곧 끊겼다. 큰 하락은 00:00Z 구간에 나타난다(search 5.59억→1.32억). 능동 측정보다 약 30분 늦은데, 그 이유는 확인하지 못했다.
- youtube는 훨씬 덜 떨어졌다. 01-02 05:30Z에 전날 같은 시각보다 search −72%, maps −82%, gmail −81%인데 youtube는 −20%다. 이유는 설명하지 못했다.

### 3.3 원인: 차단인가, 피해인가, 사람들이 화면을 떠난 것인가

- **사람들이 떠난 것은 아니다.** ping-slash24는 사람의 행동이 아니라 기기의 응답을 재는데, 이것이 10~20분 만에 약 90% 사라졌다.
- **의도적 차단 쪽의 근거.** NetBlocks는 추가 하락을 두고 당국이 "남은 몇 안 되는 망까지 내리고 있다"고 했다(위 NetBlocks 글). 네 통신사의 트래픽이 함께 떨어졌고, IPv4 경로는 남은 채 이용자 쪽만 끊긴 점은 2026년의 이란 차단 두 건(1월 8일, 2월 28일; 2026-year-to-date.md)과 같다(추론).
- **물리적 피해 쪽의 근거는 약하다.** Ardestan과 Natanz의 정전을 적은 집계 사이트 글 하나뿐이고([monitor-the-situation](https://monitor-the-situation.com/middle-east/power-outages-reported-in-ardestani-19e856a4)) 전국 정전이나 통신 시설 피격으로 망이 끊겼다는 보도는 찾지 못했다.
- **이란 정부의 발표는 없다.** 차단을 명령했다거나 이유를 밝힌 공식 발표를 찾지 못했고, 그런 발표가 없다는 보도도 있다([Reclaim The Net](https://reclaimthenet.org/iran-faces-near-total-nationwide-internet-blackout)). 따라서 "의도적 차단으로 보이며 NetBlocks가 당국의 조치로 지목했으나, 이란 쪽의 확인은 없다"가 지금 말할 수 있는 전부다.

**이미 제한돼 있었나.** 공습 직전까지 새로운 제한의 흔적은 IODA에 없다. 금요일 12~18Z 평균으로 01-01은 search 11.6억, maps 14.1억, gmail 34.2억으로 12월 금요일 네 번의 범위 안이고, ping은 11,584로 그보다 조금 높다. youtube만 45.6억으로 12월 범위(50.8~56.3억)보다 낮다. 2026년 2월 말의 88일 차단은 5월 26일에 끝났다(2026-year-to-date.md). search의 절대값은 2월보다 훨씬 낮지만 TR, PK, IQ, EG에서도 같은 기간에 함께 내려갔으므로 이란만의 제한보다는 Google 쪽 집계 변화로 본다(추론, 나라마다 폭은 다르다). NetBlocks 그래프에 01-01 낮 몇 시간 동안 약 75%까지 내려간 구간이 있다는 보도가 있으나 IODA ping에는 보이지 않는다. 평소의 필터링(허용 목록, VPN 의존)은 차단 해제 뒤에도 이어졌다고 보도됐다.

**분류.** 군사 공격이므로 `shock`. 인터넷 두절은 그 결과로 따라온 별도의 현상으로 적고, 분류는 바꾸지 않는다. 2026-02-28의 전쟁 개시와 2025년 6월의 공습은 다른 사건이다. 대장과 `reports/`에 이번 사건의 앞선 기록은 없었다.

## 4. 남은 불확실성

- **언론 원문 미확인.** abc.net.au, nbcnews.com, cbc.ca, pbs.org, thehill.com은 이 세션의 network 허용 범위 밖이었다. 기사 서술은 모두 검색 발췌문에 기댄다. en.wikipedia.org는 요청 제한(429)으로 읽지 못했다. Cloudflare Radar와 NetBlocks 글도 인용을 거친 것이다.
- **시작 시각.** 현지 01:30부터 02:30까지 출처가 갈린다.
- **사망자.** 전국 집계가 없고, 이란 안의 연락이 끊겨 독립 확인이 어렵다. Fars주 13명과 Shiraz 별도 보도(2명 사망)는 겹칠 수 있다. 두 살 아이의 사망은 Mashhad라는 보도와 Tehran이라는 보도가 갈린다.
- **최고지도자의 생사**, Fordow 등 핵시설의 피해 정도, 이라크 공격의 주체, 미군 피해.
- **차단의 주체와 이유.** 이란 정부의 발표가 없다. Kentik/Doug Madory의 이번 사건 분석은 찾지 못했다.
- detector의 트래픽 창은 12시간 중 9시간만 찼다. 다만 이미 `dark`여서 결론이 바뀔 여지는 작다.

## 5. 감지기에 대한 시사점

- **늦게 보았다.** 이 사건은 01-02 03:00Z경, 그날 뉴스 출처를 GDELT 원자료로 고친 뒤(commit 44980a9)에야 처음 보였다. 01:59~04:59Z 창에서만 조건을 만족해 06:59Z의 한 창만 보면 놓쳤을 사건이며, df83ab7이 지난 8개 창을 함께 보게 해 이후의 관측에서도 찾는다.
- **뉴스 사건의 onset은 사건 시각보다 이를 수 있다.** 이번에는 공습을 예상하는 기사 때문에 1시간 15분 이상 앞섰다. 트래픽 창과 재점검 일정이 이 시각에서 시작되므로, 분석할 때 실제 시각을 따로 확인해야 한다.
- **격리.** 이란은 앞으로 14일간 판정에서 빠진다. 그동안의 전쟁 상황과 복구는 트래픽 이벤트로 올라오지 않는다.
- **같은 사건의 중복.** 영어판 Wikipedia에 이미 "2027 Israeli–United States strikes on Iran" 문서가 있다. 다음 날 `CAT-WIKI-…`로 올라오면 이 보고서를 가리키는 `duplicate`로 닫으면 된다.
- **IODA `bgp`가 01-01 20:00Z부터 모든 나라에서 비어 있다**(07:30Z 확인). behaviour 판정에는 영향이 없지만 `bgp`를 쓰는 계층은 그동안 보지 못한다.
