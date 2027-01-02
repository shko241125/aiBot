# CAT-WIKI-2026-Milwaukee-Islamic-Dawa-Center-shooting — 미국 Milwaukee 이슬람 센터 총격

> 최신 (2027-01-02 기준): 사망 2명(자원봉사 경비원 David Alston 21세, 19세 총격범)과 부상 1명(Antonio McGee 40세, 팔에 총상, 회복 중)으로 변동이 없다. 총격범을 쏜 무장한 사람은 Milwaukee 검찰(district attorney)이 정당방위로 판단해 혐의를 벗었다(WISN, 12월 하순, 게시 일자 미확인). 경찰과 FBI의 증오 범죄 수사는 진행 중이고, 유족과 McGee는 12-27 변호인을 선임해 민사 조사를 시작했다.

- 분류: `shock` / 신뢰도: `high`
- 재현 조건: `python3 -m sentinel detect --lookback-hours 24` (live, as_of 2026-12-15T01:09Z)
- 분석 시점: 2026-12-15 01:12Z 경

## 1. 한 줄 결론

2026-12-11(금) 현지 13:18경(CST, 19:18Z) 미국(US) Wisconsin주 Milwaukee의 Islamic Da'wah Center에서 총격이 일어났다. 금요일 낮 예배 시간이었다. 보도된 피해는 사망 2명(모스크의 자원봉사 경비원 1명과 19세 총격범)과 부상 1명이다(2026-12-11~12 보도). 경찰서장은 무슬림 공동체를 겨냥한 공격으로 보인다고 말했다. 영어판 Wikipedia 2026-12-12 최다 열람 23위(tier major)로 잡혔다. US 트래픽은 이 detect 출력에 행이 없어 판정하지 못했다. 사건 자체는 여러 독립 보도로 장소와 시각이 확인되어 신뢰도는 high다.

## 2. 감지 내용

| 항목 | 값 |
|---|---|
| 출처 | en.wikipedia 일간 최다 열람, 2026-12-12 23위, 79,982회 |
| 제목 | "2026 Milwaukee Islamic Dawa Center shooting" (https://en.wikipedia.org/wiki/2026_Milwaukee_Islamic_Dawa_Center_shooting) |
| tier | major |
| onset / until | 2026-12-12T00:00Z (onset_epoch 1797033600, Wikipedia 열람 일자의 시작) / until_epoch 1797076800 |
| country | 없음 (`no-country`) |
| traffic | `no-country` |

**나라 판단.** Wikipedia 항목은 나라를 적지 않는다. 문서 제목과 보도로 보아 나라는 US다. 이 판단은 분석자가 한 것이다.

**US 트래픽.** US는 패널에 들어 있다(`config/behaviour.json`). 그러나 이번 detect 출력의 `fire`는 카탈로그 이벤트 넷뿐이다. US를 포함한 traffic 이벤트가 없으므로 출력 안에 US 행이 없다. playbook은 새 통계를 계산하지 말라고 하므로 US 트래픽 반응은 판정하지 않았다. 참고로, 이런 방식으로 반응을 찾더라도 임계치 발동보다 약한 증거다(아무 일 없는 12시간 창의 약 20분의 1이 우연히 반응을 보인다). 한 도시의 사건이 인구 3억이 넘는 나라 전체 트래픽을 움직일 가능성은 낮다(추론). 또 detector의 onset(12-12 00:00Z)은 실제 사건(12-11 19:18Z)보다 약 4.7시간 늦은 Wikipedia 일자 경계여서, 그 창으로는 직후 반응을 볼 수 없다.

## 3. 판정 근거

웹 검색 발췌문 기준이다(4절 참조).

- 시각과 장소: Milwaukee 경찰은 12-11(금) 13:18에 Islamic Dawah Center의 active shooter 신고를 받고 출동했다. 장소는 시 North Side(North Teutonia Avenue 5100 블록)다. 정기 낮 예배 중이었다. ([FOX11, 2026-12-11](https://fox11online.com/news/crime/islamic-dawa-center-in-milwaukee-shooting-police-response-multiple-victims), [WJLA, 2026-12-11](https://wjla.com/news/nation-world/milwaukee-police-responding-to-shooting-with-multiple-victims-at-islamic-center-shot-hurt-injuries-islamic-dawa-center-islam-failth-religion), [WPR](https://www.wpr.org/news/police-respond-milwaukee-islamic-center-shooting-multiple-victims))
- 사상자: 당국 발표 기준으로 2명이 숨졌다. 19세 용의자가 포함되며 1명이 다쳤다. ([WJLA, 2026-12-11](https://wjla.com/news/nation-world/milwaukee-police-responding-to-shooting-with-multiple-victims-at-islamic-center-shot-hurt-injuries-islamic-dawa-center-islam-failth-religion), [WBEZ, 2026-12-11](https://wbez.org/crime/2026/12/11/shooting-at-milwaukee-mosque-leaves-2-dead-including-the-suspected-shooter)) AP는 총격범이 1명을 숨지게 하고 1명을 다치게 했다고 보도했다. ([Times Free Press/AP, 2026-12-11](https://www.timesfreepress.com/news/2026/dec/11/19-year-old-man-kills-1-and-injures-another-in-a-targeted-attack-at-a-milwaukee-mosque-police-say/)) Milwaukee County Medical Examiner는 숨진 사람을 모스크의 자원봉사 경비원 David Alston(21)으로 확인했다. ([WPR](https://wpr.org/news/david-alston-killed-anti-muslim-shooting-milwaukee), [NBC Chicago](https://www.nbcchicago.com/news/local/man-killed-in-milwaukee-mosque-shooting-identified-as-aurora-resident/4028723/))
- 경과: 보도에 따르면 총격범은 모스크에 들어가기 전에 무장한 경비원의 총에 맞았고, 이후 병원에서 숨졌다. 총격범은 범행을 생중계했다. ([FOX6](https://fox6now.com/news/milwaukee-islamic-dawah-center-shooting-shooters-perspective-video), [Al Jazeera, 2026-12-12](https://aljazeera.com/news/2026/12/12/milwaukee-mosque-shooting-what-to-know-about-gunman))
- 당국 발언: 경찰서장 Jeffrey Norman은 이 사건을 "무슬림 공동체를 겨냥한 공격(targeted attack on the Muslim community)"으로 보인다고 말했다. 총격범 장비 일부에 swastika가 있었다고도 말했다(The New York Times 보도를 인용한 검색 발췌문). 동기에 대해서는 출처가 말한 것 이상을 적지 않는다.
- 배경: CAIR는 2026년 미국 이슬람 예배 장소를 겨냥한 사건 70건을 집계했다고 12월 초에 발표했다(2025년 33건). ([Davis Vanguard](https://davisvanguard.org/2026/12/milwaukee-mosque-shooting-hatecrime/), [Common Dreams](https://www.commondreams.org/news/mosque-shooting))

**이 프로젝트의 사건인가.** 종교 시설을 겨냥한 총격으로 사망자가 나왔고, 영어판 Wikipedia에서 하루 8만 회 가까이 읽혔다. 영화나 스포츠 경기처럼 단어만 걸린 문서가 아니다. 공공에 충격을 준 사건이므로 `not-an-event`로 닫지 않는다.

**분류.** 돌발 사건(breaking news)이므로 `shock`다. 신뢰도는 `high`다. 여러 독립 언론과 경찰 발표가 장소와 시각에서 일치한다. 트래픽 반응은 확인하지 않았고, 분류는 트래픽과 무관하다(playbook 3b 4번).

## 4. 남은 불확실성

- **언론 원문 미확인.** wusf.org 등 언론 사이트는 이 세션의 network 허용 범위 밖이어서 열지 못했다(DNS 실패). 사실 서술은 모두 웹 검색 발췌문에 기댄다. NYT 인용도 발췌문을 거친 것이다.
- **경과의 세부.** 총격범을 쏜 사람을 두고 보도가 갈린다. "무장한 경비원"이라는 보도와 "armed bystander"라는 보도가 있다. 부상자의 신원과 상태는 확인하지 못했다.
- **이름 표기.** Wikipedia 제목은 "Dawa", 보도는 대부분 "Dawah"다. 같은 시설이다.
- **트래픽.** US 반응은 판정하지 않았다(2절). 현재 출력에 US 행이 없고, 새 통계를 계산하지 않았기 때문이다.
- 분석 순서: 이 사건의 뉴스 검색 일부를 claim(01:12Z)보다 먼저 했다. 판정에는 영향이 없다.

## 5. 감지기에 대한 시사점

- Wikipedia 항목은 나라가 없어 트래픽 확인이 자동으로 이루어지지 않는다. onset도 열람 일자의 시작이어서 실제 사건 시각(이번에는 전날 19:18Z)과 어긋난다. 나라와 시각을 사람이 정해야 하는 한계다. recalibration과 config 변경은 권고하지 않는다.

## 갱신 이력

### 갱신 1 (2026-12-19)

7일 점검(12-19)에 다시 검색했다. wisn.com은 이 세션에서 열지 못했고(DNS 실패, network 허용 범위 밖) 사실 서술은 모두 웹 검색 발췌문에 기댄다. 원래 보고서(12-15)는 사망 2명(자원봉사 경비원 David Alston 21세, 19세 총격범)과 부상 1명을 적었고, 부상자의 신원과 상태, 총격범을 쏜 사람에 대한 보도 차이를 미확인으로 남겼다. 사상자 수는 바뀌지 않았다. 원래 보고서의 사실 가운데 출처와 어긋나는 것은 찾지 못했다.

- **부상자.** 수사관들은 총격범이 40세 Antonio McGee를 쏘았고 McGee는 살아남았다고 밝혔다([WISN, "Milwaukee mosque attack investigation: Focus turns to shooter's planning, possible help"](https://www.wisn.com/article/milwaukee-mosque-attack-investigation-focus-turns-to-shooters-planning-possible-help/74725324), 게시 일자 미확인). CBS는 McGee를 모스크의 오랜 신도로 적었고, 부상자가 상태 미상으로 병원에 옮겨졌다고 보도했다([CBS News, "Milwaukee Islamic center mourns, comes together after fatal targeted shooting"](https://www.cbsnews.com/news/milwaukee-islamic-center-mourns-comes-together-fatal-targeted-shooting/), 게시 일자 미확인). McGee가 당시 근무 중이던 다른 자원봉사 경비원이었다는 보도도 있으나 한 출처뿐이다. 이후 상태를 공개한 발표는 찾지 못했다.
- **총격이 끝난 경위(경찰 발표).** 경찰서장은 총격범이 건물에 들어가려다 1명을 숨지게 하고 1명을 다치게 한 뒤, 모스크와 관련된 무장한 사람의 총에 맞았다고 말했다. 경찰은 이 사람이 경찰관이 아니라고 했고, 그의 안전을 위해 이름을 공개하지 않았다. 총격범은 병원으로 옮겨져 사망 판정을 받았다. ([CBS News, "Deadly shooting at Milwaukee Islamic center was 'targeted attack on Muslim community'"](https://www.cbsnews.com/news/milwaukee-shooting-islamic-dawa-center-police/), [NBC News, "What we know about the deadly Milwaukee Islamic Da'wa Center shooting"](https://www.nbcnews.com/news/us-news/know-deadly-milwaukee-islamic-dawa-center-shooting-rcna614164), 둘 다 게시 일자 미확인, 12-11~12 보도로 보임) 원래 보고서 4절이 적은 "경비원"과 "armed bystander" 보도 차이는 경찰 발표가 "모스크와 관련된 무장한 사람"으로만 밝혀 여전히 좁혀지지 않았다.
- **총격범 신원.** Milwaukee 경찰은 총격범을 Wisconsin주 Edgerton의 Kaiden Fitterer(19)로 밝혔다([WISN, "What we know about Kaiden Fitterer, suspect in Milwaukee mosque shooting"](https://www.wisn.com/article/what-we-know-about-kaiden-fitterer-suspect-in-mke-mosque-shooting/74699262), 게시 일자 미확인).
- **기소와 수사.** 총격범이 숨져 기소된 사람은 없다. Milwaukee 경찰과 FBI가 증오 범죄로 수사하고 있으며, 총격범의 범행 준비와 도움을 받았는지, 온라인 활동을 살피고 있다. 현장 감식은 끝났다. ([WISN, "Security concerns remain one week after deadly Milwaukee Mosque shooting"](https://www.wisn.com/article/milwaukee-mosque-shooting-security-fitterer/74745132), 12-18경, 게시 일자 미확인) 법 집행 관계자 2명은 MS NOW에 총격범 이름으로 온라인에 올라온 반무슬림·반유대 글을 검토 중이며 진위를 확인하고 있다고 말했다([MS NOW](https://www.ms.now/news/police-respond-milwaukee-islamic-center-shooting), 게시 일자 미확인). 무장한 사람이 총격범을 쏜 행위에 대한 검찰(district attorney)의 판단은 찾지 못했다. 공식 조사 결과는 아직 발표되지 않았다. 이 보고서는 동기에 대해 출처가 말한 것 이상을 적지 않는다.
- **장례와 추모.** Alston("Dawud")의 장례가 2026-12-15(화) Islamic Society of Milwaukee에서 치러졌다. 참석자는 보도에 따라 수백 명에서 수천 명이다. ([Spectrum News 1, 2026-12-15](https://spectrumnews1.com/wi/milwaukee/news/2026/12/15/david-alston-funeral-milwaukee-islamic-society), [US News/AP, 2026-12-15](https://www.usnews.com/news/best-states/wisconsin/articles/2026-12-15/hundreds-pray-at-the-funeral-for-the-man-killed-in-milwaukee-mosque-shooting), [ABC7 Chicago](https://abc7chicago.com/post/prayer-service-expected-tuesday-security-guard-david-alston-killed-milwaukee-wisconsin-mosque-attack/20166131/), 게시 일자 미확인) 센터에 딸린 무슬림 학교가 다시 문을 열었다는 보도가 있다(WISN 실시간 업데이트 제목, 일자 미확인).
- **Wikipedia 제목.** 영어판 문서는 "2026 Milwaukee mosque shooting"으로도 검색된다(같은 사건의 다른 id `CAT-WIKI-2026-Milwaukee-mosque-shooting`, 이미 `duplicate`로 닫힘).
- **분류.** `shock`를 유지한다.
- **최종 여부.** 사상자 수는 원래 보고서 이후 바뀌지 않았지만, 부상자 상태와 수사 결과(증오 범죄 수사, 검찰 판단)가 아직 나오지 않았다. 이번 점검에서 새 사실을 적었으므로 "일주일 변화 없음"에도 해당하지 않는다. 추적을 이어간다.

### 갱신 2 (2026-12-26)

14일 점검(12-26)에 다시 검색했다. 원문은 열지 않았고(이 세션의 network 허용 범위 밖) 사실 서술은 모두 웹 검색 발췌문에 기댄다. 갱신 1(12-19)은 사망 2명·부상 1명, 부상자 Antonio McGee(40) 생존·상태 미공개, 경찰·FBI 증오 범죄 수사 중으로 적었다. 사상자 수는 바뀌지 않았다.

- **부상자 상태(갱신 1의 "상태 미공개"를 고친다).** McGee는 팔에 총을 맞았고 지역 병원에서 약 6시간 치료를 받았다. 보도는 그가 회복 중이며, 오른손잡이여서 일상생활이 어렵고 신경 손상 여부를 보러 손 전문의를 만날 예정이라고 적었다. 출혈이 이어져 다음 날 다시 병원에 갔다는 보도도 있다. ([Washington Post, 2026-12-13, "Milwaukee Islamic center shooting survivor felt 'excruciating pain' after being shot"](https://www.washingtonpost.com/nation/2026/12/13/milwaukee-islamic-center-shooting-survivor-felt-excruciating-pain-after-being-shot/), [Madison.com, "Survivor of Milwaukee mosque shooting describes what happened"](https://madison.com/news/state-regional/wisconsin/article_320d2e24-f764-55b7-b24f-b04fa045c823.html), [CBS 58, "'We locked eyes and he fired on me'"](https://www.cbs58.com/news/we-locked-eyes-and-he-fired-on-me-mosque-attack-survivor-shares-story-of-getting-shot-ducking-for-cover), 뒤 둘은 게시 일자 미확인) 이 보도들은 12-13 무렵의 것이다. 이후 상태를 새로 밝힌 발표는 찾지 못했다.
- **수사.** 12-19 이후 Milwaukee 경찰이나 FBI가 새 수사 결과를 발표했다는 출처는 찾지 못했다. 경찰은 FBI 및 지역 기관과 함께 수사를 계속한다고 밝혔고, 수사는 범행 준비, 조력자 여부, 총격범을 쏜 행위가 정당방위였는지를 살핀다고 보도됐다. FBI는 현장 영상·사진 제보 창구를 열었다. 총격범에게 귀속된 글의 진위는 아직 확인 중이다. ([WISN, "Milwaukee mosque attack investigation: Focus turns to shooter's planning, possible help"](https://www.wisn.com/article/milwaukee-mosque-attack-investigation-focus-turns-to-shooters-planning-possible-help/74725324), [WISN 실시간 업데이트](https://www.wisn.com/article/milwaukee-shooting-mosque-fitterer-islamic-center-updates/74708155), 게시 일자 미확인) 기소, 공식 증오 범죄 판단, 검찰(district attorney)의 정당방위 판단, 공식 검토 보고서는 찾지 못했다. 이 보고서는 동기에 대해 출처가 말한 것 이상을 적지 않는다.
- **총격이 끝난 경위.** 경찰 발표는 갱신 1과 같다(모스크와 관련된 무장한 사람이 총격범을 쏘았고, 총격범은 병원에서 숨졌다). NPR 기사 제목(2026-12-12)은 "suspect killed at scene"으로 적어 사망 장소가 다르게 보도된 경우가 있다([NPR, 2026-12-12](https://www.npr.org/2026/12/12/nx-s1-6076374/milwaukee-mosque-shooting-was-a-targeted-attack-suspect-killed-at-scene-police-say)). 이 보고서는 경찰 발표를 전한 보도(CBS, NBC)를 따른다.
- **분류.** `shock`를 유지한다.
- **최종 여부.** 이번 점검에서 부상자 상태를 고쳐 적었으므로 "일주일 변화 없음"에 해당하지 않는다. 수사 결과도 나오지 않았다. 추적을 이어간다(다음 주 점검).

### 갱신 3 (2027-01-02)

21일 점검(01-02)에 다시 검색했다. 언론 원문은 이 세션의 network 허용 범위 밖이어서 사실 서술은 모두 웹 검색 발췌문에 기댄다. 갱신 2(12-26)는 사망 2명·부상 1명, McGee 회복 중, 증오 범죄 수사 진행 중, 검찰의 정당방위 판단은 찾지 못했다고 적었다. 사상자 수는 바뀌지 않았다.

- **검찰 판단(갱신 1·2의 "찾지 못했다"를 고친다).** WISN은 총격범 Kaiden Fitterer를 쏜 무장한 사람이 절차에 따라 조사를 받았고, Milwaukee 검찰이 사건을 검토해 정당방위로 판단했으며 모든 혐의를 벗었다고 보도했다([WISN, "LATEST UPDATES: What we know more than one week after Milwaukee mosque attack"](https://www.wisn.com/article/milwaukee-shooting-mosque-fitterer-islamic-center-updates/74708155), 게시 일자 미확인. 제목으로 보아 12-18 이후). 앞선 WISN 기사는 이 판단이 아직 남은 형식적 절차라고 적었다. 그의 이름은 공개되지 않았다. 검찰의 발표문 원문과 판단 날짜는 찾지 못했고, 이 판단을 직접 보도한 언론은 WISN 하나다.
- **민사 조사(새 사실).** Chicago 법률사무소 Romanucci & Blandin은 2026-12-27에 Alston의 어머니 Kenya Scarborough와 부상자 McGee를 대리한다고 발표했다. 총격을 막을 수 있었는지를 조사하며, 소송을 냈다는 보도는 없다. ([WTTW, 2026-12-28](https://news.wttw.com/2026/12/28/chicago-based-law-firm-investigate-deadly-milwaukee-mosque-shooting), [WISN](https://www.wisn.com/article/milwaukee-mosque-shooting-attorneys-retained/74799415), [TMJ4](https://www.tmj4.com/news/local-news/county-reporting/milwaukee-county/families-of-milwaukee-mosque-shooting-victims-retain-lawyers-in-civil-investigation)) 이 보도들은 Alston의 이름을 "Dawood"로도 적는다. David(Dawud) Alston과 같은 사람이다.
- **수사.** 12-28 보도 기준으로 Milwaukee 경찰이 FBI와 함께 형사 수사를 계속한다(WTTW 등 위 보도). 공식 수사 결과, 총기 입수 경로, 조력자 여부는 발표되지 않았다. 이 보고서는 동기에 대해 출처가 말한 것 이상을 적지 않는다.
- **분류.** `shock`를 유지한다.
- **최종 여부.** 사상자 수는 첫 분석 뒤로 그대로지만 수사가 끝나지 않았고 이번에 새 사실이 있었으므로 `--final`은 쓰지 않았다. 다음 주 점검 시각이 발생 후 28일 한도(2027-01-09 00:00Z)를 넘으므로 예정된 점검은 이번이 마지막이다.
