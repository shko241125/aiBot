# CAT-USGS-us7000u727 — 홋카이도 동쪽 해역(남쿠릴 인근) M7.1 지진

> 최신 (2027-01-01 기준): 사망·부상자 보고 없음(일본 消防庁 제4보 12-28 14:00 현재 인적·住家 피해 "피해 보고 없음", 속보 단계; 根室市 12-24 집계 피해 16건·인적·住家 피해 없음; 러시아 측 사상자 없음), 일본 根室市 외벽 붕괴(빈 점포 포함)·학교 4곳 외벽 균열·中標津町 役場 천장 패널 낙하·根室市 歯舞学園 정화조 배관 손상으로 12-21부터 휴교 후 9학년을 뺀 연내 수업 종료, 러시아 관할 남쿠릴(일본은 영유권 주장) 시코탄 공동주택 17동 마감재 손상·공공시설 손상(2~3곳)·건물 점검 최종 결과 미발표, JMA 규모 M7.4(Mw7.1)·깊이 52 km(여전히 잠정), 원인은 태평양판 내부 지진(地震調査委員会 12-19 평가), 여진 활동은 활발하지 않음(12-30 00:00 JST 같은 진앙지명 M4.1, 根室市 진도 1), 후발지진 주의정보 12-25 22:00 JST 종료, JP 트래픽 12시간 `none`, 추적 종료.

- 분류: `disaster` / 신뢰도: `high`
- 재현 조건: `python3 -m sentinel detect` (live, 기본 36시간 lookback, as_of 2026-12-18T19:08Z)
- 분석 시점: 2026-12-18 19:15Z~19:40Z 경

## 1. 한 줄 결론

2026-12-18(금) 21:54 JST(12:54:45Z) 홋카이도 동쪽 해역, 시코탄(Shikotan)섬 동쪽~북동쪽 약 70~80 km 바다에서 규모 7.1(USGS Mww, 깊이 약 80 km)의 지진이 일어났다. 일본 최대 진도는 别海町(Betsukai) 진도 5강, 根室市 등 5개 시정촌 5약이었고, 일본에는 쓰나미 경보·주의보가 나오지 않았다. 러시아 사할린주는 남쿠릴에 최대 1.6 m 쓰나미 경보를 냈다. 2026-12-18~19 보도 기준 사망·부상자 보고는 없고, 根室市 건물 외벽 일부 붕괴, JR 홋카이도 노선 운행 중단, 일본 기상청(JMA)의 "홋카이도·산리쿠 해역 후발지진 주의정보" 발표가 있었다. 일본(JP) Google 트래픽은 확인한 5시간 동안 평소 범위 안에 있었다(`none`). USGS 기록과 일본·러시아 보도가 장소·시각에서 일치하여 신뢰도는 high다.

## 2. 감지 내용

| 항목 | 값 |
|---|---|
| 출처 | USGS, https://earthquake.usgs.gov/earthquakes/eventpage/us7000u727 |
| 제목 | "M 7.1 - East of Hokkaido, Japan" |
| 진원 | 2026-12-18T12:54:45Z (21:54 JST, 사할린 현지 23:54), 44.0264N 147.6085E, 깊이 79.7 km (W-phase moment tensor 깊이 70.4 km) |
| 규모 | Mww 7.1 (scalar moment 5.71E+19 N·m), status reviewed, 132개 관측소 |
| PAGER | yellow (경제 손실 yellow, 사망 green: 사망 0명일 확률 약 90%, 1~10명 약 9%) |
| 진동 | ShakeMap 최대 MMI 6.6. DYFI 35건(CDI 6) |
| PAGER 노출 인구 | MMI VI 이상은 모두 러시아(RU) 측 남쿠릴: VI 약 9,100명, VII 6명. 일본(JP)은 MMI V 약 2만 명, IV 약 2,000명. 표기된 도시는 Nemuro(인구 약 2.5만, MMI 5.1) |
| 쓰나미 | USGS `tsunami` 플래그 1. NTWC "Tsunami Information Statement" 링크 있음(www.tsunami.gov는 이 세션에서 차단되어 원문 미확인) |
| tier | notable |
| onset / until | 2026-12-18T12:54Z (onset_epoch 1797598485) / until_epoch 1797641685 |
| country | JP |
| traffic | `none`, hours_checked 5.0, two_group_level 0.0, 반응 제품 없음 |

USGS 자료(event detail GeoJSON, 2026-12-18 19:13Z 조회; PAGER 버전 1797606042066)에서 직접 확인했다. 같은 시간대 반경 400 km에 M4.5 이상의 다른 지진(전진·여진)은 USGS 목록에 없었다(조회 시점 기준).

**진앙 위치.** 진앙은 홋카이도 본섬보다 남쿠릴 열도에 훨씬 가깝다. USGS 좌표로 계산한 거리는 시코탄섬 Malokurilskoye 약 65 km, 에토로후(Iturup)섬 남쪽 해안 약 70 km, 구나시리(Kunashir)섬 Yuzhno-Kurilsk 약 140 km, 홋카이도 根室市 약 180 km, 釧路市 약 285 km다(좌표 근사치에 따른 계산). 러시아 비상사태부(MChS) 사할린 지부는 "Malokurilskoye 동쪽 80 km, 깊이 65 km", EMSC는 "시코탄 북동쪽 70 km, 깊이 74 km"로 발표했다. 이 섬들은 러시아가 실효 지배하고 일본이 영유권을 주장하는 지역(러시아명 남쿠릴, 일본명 북방영토)이다. USGS는 "East of Hokkaido, Japan"으로 표기했지만 강한 진동(MMI VI~VII)은 러시아 관할 주민 쪽에 집중되었다.

**트래픽 결과.** JP는 onset부터 5시간(12:54Z~약 17:54Z, 즉 21:54~02:54 JST, 금요일 밤~토요일 새벽) 동안 4개 제품 모두 평소 범위 안에 있었다(`none`). 해석은 3절 끝에 적는다.

## 3. 판정 근거

웹 검색 발췌문 기준이다. 대부분의 뉴스 사이트(weathernews.jp, readyatlas.org 등)는 이 세션에서 직접 열 수 없어 검색 엔진 요약에 의존했다(4절 참조).

- **일본 기상청(JMA) 진원·규모:** 초기 보도는 21:54~55 JST, 홋카이도 동방 해역(北海道東方沖), 깊이 약 40 km, M7.2로 전했다(AP, FNN, tenki.jp, 2026-12-18). 이후 HBC 홋카이도와 웨더뉴스는 깊이 52 km, M7.4로 보도했다(2026-12-18~19). 기상청이 정밀 분석 뒤 수정했을 가능성이 높지만 기상청 원문으로 확인하지 못했다.
  ([AP via WRAL, 2026-12-18](https://www.wral.com/news/ap/57d88-japan-warns-of-possible-major-earthquake-after-magnitude-7-2-quake-off-hokkaido/), [weathernews, 2026-12-18](https://weathernews.jp/news/202612/182155quake/), [HBC via Yahoo!ニュース](https://news.yahoo.co.jp/articles/4800ba0fe3d57fb9d2d1962dfd5adb8ef5fcb9d0))
- **진도(shindo):** 최대 진도 5강은 根室 관내 別海町. 진도 5약은 根室市, 清里町, 浜中町, 中標津町, 標津町. 장주기 지진동 계급 2가 網走 지방과 根室 지방 중부에서 관측되었다.
  ([tenki.jp/FNN, 2026-12-18](https://tenki.jp/news/fnn/7635d8b2-59c9-4988-891e-a6346dbcbe8e.html), [Yahoo!天気・災害 지진정보](https://emergency-weather.yahoo.co.jp/weather/jp/earthquake/20261218215508/), [北海道新聞, 2026-12-19](https://www.hokkaido-np.co.jp/article/1429640/))
- **쓰나미(일본):** 기상청은 쓰나미 경보·주의보를 내지 않았다. "약간의 해면 변동은 있을 수 있으나 피해 걱정은 없다"고 발표했다(ANN, 2026-12-18). 한 매체(newsbytesapp)는 쓰나미 경보가 나왔다고 썼으나 다른 보도들과 맞지 않아 채택하지 않았다. 미국 쓰나미 경보 체계(PTWC/NTWC)는 위협이 지났다고 발표했다(The News, 2026-12-18).
  ([ANN via Yahoo!ニュース](https://news.yahoo.co.jp/articles/5d667819951ad112b48215666cd6aa658c11c655), [The News, 2026-12-18](https://www.thenews.com.pk/latest/1428198-magnitude-72-earthquake-strikes-off-hokkaido-japan-tsunami-threat-lifted))
- **쓰나미(러시아 측):** 사할린주 MChS가 "쓰나미" 경보를 발령했다. 사할린 수문기상청 쓰나미센터는 Malokurilskoye, Burevestnik, Yuzhno-Kurilsk(남쿠릴 지구 두 섬)에 최대 1.6 m 파고가 현지 00:30경 도달할 수 있다고 예측했다(RIA, 2026-12-18). 경보 해제 시각과 실제 관측 파고는 찾지 못했다.
  ([RIA Novosti, 2026-12-18](https://ria.ru/20261218/sahalin-2139586111.html), [Kommersant](https://www.kommersant.ru/doc/9202963), [AiF Sakhalin](https://sakhalin.aif.ru/society/moshchnoe-zemletryasenie-magnitudoy-7-0-na-kurilah-vyzvalo-trevogu-cunami))
- **인명 피해:** 일본: 즉시 보고된 사망·부상 없음(AP, 2026-12-18; HBC는 "根室市에서 빌딩 외벽이 무너졌으나 부상자는 없다"). 러시아: MChS "예비 정보로는 사상자·파괴 없음"(2026-12-18).
- **물적 피해:** 根室市 건물 외벽 일부 붕괴(HBC). 別海町 사무소는 정전 등 피해를 확인하지 못했고 대피소도 열지 않았다(ANN/KSB, 2026-12-18). 러시아 측 시코탄 주민은 집 안에서 온수기가 넘어지고 그릇이 깨지고 벽에 균열이 생겼다고 전했다(러시아 보도 발췌, 2026-12-18). 남쿠릴·쿠릴 지구 진동은 최대 6등급(MSK)으로 보도되었다.
  ([KSB/ANN, 2026-12-18](https://news.ksb.co.jp/ann/article/17146377), [giport.ru](https://giport.ru/news/accident-news/u-kurilskih-ostrovov-proizoshlo-zemletryasenie-magnitudoj-71))
- **정전·교통:** 홋카이도전력은 진도 5강·5약 지역 주변에서 정전 보고가 없다고 밝혔다(UDN, NHK 인용, 2026-12-18). JR 홋카이도는 根室線 花咲線(上尾幌~根室)과 釧網線(細岡~磯分内) 운행을 중단했고 釧網線은 당일 운행을 종료했다(ANN, 2026-12-18). 泊 원전 이상 없음(ANN; 北海道新聞).
  ([UDN, 2026-12-18](https://udn.com/news/story/6812/9949486))
- **후발지진 주의정보:** 기상청은 12-19 00:15 JST "홋카이도·산리쿠 해역 후발지진 주의정보(北海道・三陸沖後発地震注意情報)"를 발표했다. 홋카이도 63개 시정촌 포함, 홋카이도와 동북 연안 6개 현의 182개 시정촌이 대상이다. 2025-12 아오모리현 동방 해역 지진, 2026-04 산리쿠 해역 지진에 이은 세 번째 발표다. 기상청은 1주일간 M8 이상 지진 확률이 약 0.1%에서 1%로 올라갔다고 설명했으며, 예보나 대피 권고는 아니라고 했다. 홋카이도는 재해대책연락본부를 설치했다.
  ([北海道新聞, 2026-12-19](https://www.hokkaido-np.co.jp/article/1429640/), [Korea Times/AP, 2026-12-19](https://www.koreatimes.co.kr/world/20261219/japan-warns-of-possible-major-earthquake-after-magnitude-72-quake-off-hokkaido))
- **시각 대조:** USGS 12:54:45Z = 21:54 JST = 사할린 23:54(UTC+11) = 모스크바 15:54. 일본·러시아 보도 시각과 모두 맞는다.

**트래픽 해석(`none`).** JP의 Search·YouTube·Maps·Gmail은 21:54 JST부터 약 5시간 동안 평소 범위를 벗어나지 않았다. 이는 지진이 전국 단위의 행동 변화를 만들지 않았다는 뜻이다. 들어맞는 이유는 다음과 같다. 강하게 흔들린 곳(진도 5약 이상)은 인구가 적은 홋카이도 根室·釧路 지방 일부(PAGER 기준 MMI V 약 2만 명)뿐이었다. 일본에는 쓰나미 경보·주의보가 없었다. 사상자 보고도 없었다. 일본 전체 트래픽은 수도권 등 대도시가 좌우하므로 이 정도 지역 사건은 국가 단위에서 보이지 않는다. 후발지진 주의정보(00:15 JST)도 확인 구간 안에 있었지만 Search 급증으로 이어지지 않았다. 강하게 흔들린 남쿠릴 주민은 러시아(RU) 쪽이지만 수가 매우 적어 RU 트래픽에 나타날 수 없다. 확인 구간이 5시간뿐이므로 다음 날 아침(12-19 토요일) 출근·이동 시간대의 영향은 아직 판정되지 않았다. 다만 피해가 거의 없고 주말 아침이라 그 시간대에 반응이 나올 가능성은 낮다고 본다(추론).

**동일 사건 다른 id:** ledger에 이 지진을 가리키는 다른 id(USGS·GDACS·Wikipedia)는 없다(2026-12-18 19:13Z 확인). 따라서 `duplicate`가 아니다.

**분류:** 사건 자체가 지진이므로 `disaster`. 트래픽이 움직이지 않은 것은 분류에 영향을 주지 않는다(playbook 3b-4).

## 4. 남은 불확실성

- **JMA 규모·깊이:** 초기 M7.2·약 40 km와 이후 보도의 M7.4·52 km 가운데 기상청 최종값을 기상청 원문으로 확인하지 못했다. www.jma.go.jp는 이 세션에서 접근 대상이 아니다.
- **쓰나미 관측 파고:** 일본 연안의 "약간의 해면 변동" 실측값, 러시아 측 경보 해제 시각과 관측 파고를 찾지 못했다. NTWC 성명(www.tsunami.gov)은 차단되어 원문을 읽지 못했다.
- **피해 집계:** 일본 총무성 소방청(FDMA)의 피해 보고(부상자 수 등)는 검색에서 찾지 못했다. 초기 "부상자 없음"은 발생 몇 시간 뒤 보도로, 다음 날 가벼운 부상자가 집계될 수 있다.
- **원문 열람:** 대부분의 뉴스 사이트(weathernews.jp, readyatlas.org, ibtimes.com.au, turkiyetoday.com 등)는 이 세션 네트워크에서 열리지 않아 검색 엔진 요약문에 의존했다. 요약문 사이의 작은 불일치(21:54 vs 21:55, M7.2 vs 7.4)는 위에 그대로 적었다.
- **트래픽:** 5시간만 확인했다. 이후 구간은 판정되지 않았다.

## 5. 감지기에 대한 시사점

없음. 사건은 USGS catalogue로 정상적으로 잡혔고, 트래픽이 움직이지 않은 것은 사건 규모(인구가 적은 지역, 쓰나미 경보 없음)와 맞는다.

## 갱신 이력

### 갱신 1 (2026-12-19)

1일 점검(2026-12-19 13:06Z detect 이후, 13:10Z~13:40Z 경 조사). 사상자 보고는 여전히 없고, 피해 세부와 공식 수치가 더 나왔다. 원문 보고서의 사실 하나를 바로잡는다.

**정정**
- 후발지진 주의정보 대상: "홋카이도와 동북 연안 6개 현의 182개 시정촌" → **홋카이도부터 지바(千葉)현까지 7개 도·현의 182개 시정촌**. 동북 지방만이 아니라 간토의 지바현까지 포함된다. ([時事通信, 2026-12-19](https://www.jiji.com/jc/article?k=2026121900025&g=soc), [日本経済新聞, 2026-12-19](https://www.nikkei.com/article/DGXZQOUD190A20Z11C26A2000000/), [nacionale/Reuters, 2026-12-19](https://www.nacionale.com/en/articles/japan-earthquake-today-hokkaido-magnitude-7-2-tsunami-warning-nemuro))

**JMA 규모·깊이 (미확인 → 확인)**
- 속보 M7.2·깊이 약 40 km → **M7.4, 깊이 52 km(잠정), 모멘트 규모 Mw7.1**. 기상청 보도발표 「令和８年12月18日21時55分頃の北海道東方沖の地震について」(2026-12-19 00:00 발표 자료, 00:15 후발지진 주의정보와 함께)와 이를 인용한 보도 기준. 진원은 "根室半島 동북동 약 100 km". 일부 매체는 깊이를 "약 50 km"로 적었다. 기상청 사이트는 이 세션에서 열리지 않아 검색 요약으로 확인했다. ([気象庁 報道発表, 2026-12-19](https://www.jma.go.jp/jma/press/2612/19a/202612190000.html), [読売新聞 via Yahoo!ニュース, 2026-12-19](https://news.yahoo.co.jp/articles/bc8a658bf9558df1b815fab11a27b872370a5a34), [weathernews, 2026-12-18](https://weathernews.jp/news/202612/182155quake/))

**USGS 갱신 (2026-12-19 12:58Z~13:10Z 갱신분, 13:15Z 경 조회)**
- 규모 Mww 7.1, 깊이 79.7 km, PAGER yellow(경제 yellow, 사망 green: 0명 확률 약 90%)는 그대로.
- ShakeMap v4 / PAGER 재계산으로 노출 인구가 바뀌었다: 일본(JP) MMI V 약 2만 → **약 59,700명**, MMI IV 약 2,000 → **약 28,900명**; 러시아(RU) 측 MMI VI 약 9,100 → **약 6,500명**, MMI VII 6명 → **0명**(RU MMI V 약 16,200명). 최대 MMI(ShakeMap) 6.6 유지. 根室 추정 MMI 5.1 → 4.8.
- DYFI 35건 → **42건**, 최대 CDI 6.7.
- 추가 moment tensor: Mwc 7.1(깊이 68.4 km), Mwb 7.1(깊이 63 km). USGS 해설: 섭입한 태평양판 내부의 중간 깊이(intermediate-depth) 사교 단층 운동, 쿠릴-캄차카 해구에서 북서쪽 약 110 km.
- Ground failure: 산사태 green, 액상화 hazard yellow·노출 인구 green(약 120명).
- 여진: 반경 400 km에서 M4.5 이상 여진 없음. 최대는 2026-12-18 19:37Z mb 4.4 "66 km ENE of Shikotan", 깊이 64 km(us7000u75d).
  ([USGS us7000u727](https://earthquake.usgs.gov/earthquakes/eventpage/us7000u727), [USGS us7000u75d](https://earthquake.usgs.gov/earthquakes/eventpage/us7000u75d))

**쓰나미**
- 일본: 기상청은 22:00 JST 쓰나미 예보(약간의 해면 변동)를 냈고, 해면 변동은 20 cm 미만으로 예상되었다(Reuters 인용). 일본 연안 실측값은 찾지 못했다. ([nacionale/Reuters, 2026-12-19](https://www.nacionale.com/en/articles/japan-earthquake-today-hokkaido-magnitude-7-2-tsunami-warning-nemuro), [NHK, 2026-12-18](https://news.web.nhk/newsweb/na/nd-20261218de93994))
- 러시아 측: 사할린 수문기상청 쓰나미센터가 **12-19 02:53 사할린 시각(15:53Z, 모스크바 18:53)에 경보를 해제**했다. 실측 파고는 어느 보도에도 없다(예측치 1.6 m만 보도). ([astv.ru, 2026-12-19](https://astv.ru/news/criminal/2026-12-19-moshnoe-zemletryasenie-proizoshlo-u-kuril-ob-yavlena-trevoga-cunami), [sakh.online, 2026-12-19](https://sakh.online/news/24/2026-12-19/ob-yavlyali-trevogu-tsunami-nochyu-na-kurilah-zaregistrirovano-silneyshee-zemletryasenie-534922), [digirpt, 2026-12-18](https://digirpt.com/2026/12/18/kurily-zemlet-2026/))

**일본 피해**
- 인적 피해: 消防庁·경찰청은 인적 피해를 확인하지 못했다고 보고(防災庁 재해경계회의, 2026-12-19 새벽). 홋카이도 경찰도 부상 보고 없음. 消防庁의 이 지진 피해 보고서(「被害及び消防機関等の対応状況」) 자체는 검색에서 찾지 못했다. ([読売新聞 via Yahoo!ニュース, 2026-12-19](https://news.yahoo.co.jp/articles/bc8a658bf9558df1b815fab11a27b872370a5a34), [ANN via Yahoo!ニュース, 2026-12-19](https://news.yahoo.co.jp/articles/8b126ea778698d0fb16f8fec014a50484cd4e066), [日テレNEWS via Yahoo!ニュース, 2026-12-19](https://news.yahoo.co.jp/articles/81eedf51868903b86eabb197863a3987b1e6647c))
- 건물: 根室市 외벽 붕괴(박락) **2건**(원문은 "일부 붕괴"로만 적음). 中標津町(진도 5약) 役場 1층 4곳에서 천장 패널(가로 1 m×세로 30 cm, 십수 장) 낙하, 엘리베이터 1기 정지. 中標津町 공동주택에서 온수 설비·보일러 배관이 어긋나 누수로 벽·가재 피해. 中標津町 편의점 상품 낙하. 住家 전괴·반괴 집계는 나오지 않았다. ([HBC via Yahoo!ニュース, 2026-12-19](https://news.yahoo.co.jp/articles/6acb594ae4429e22d8158a190d546ad2eb48249d), [HTB via Yahoo!ニュース, 2026-12-19](https://news.yahoo.co.jp/articles/9f07884a4ebdec75d86654c11aaf7bc703d7ec83), [UHB via Yahoo!ニュース, 2026-12-19](https://news.yahoo.co.jp/articles/1a0a9579fba3970186bf4ea074741d05bfdf889a))
- 철도: JR 홋카이도 釧網線·花咲線은 12-19 첫차부터 운행을 보류했다가 **12-19 13:30 JST 지나 운행 재개**. ([NHK, 2026-12-19](https://news.web.nhk/newsweb/na/nd-20261219de94259))
- 전력·원전: 홋카이도전력 정전 없음, 泊 원전 및 아오모리현 원전 이상 없음(원자력규제위원회). ([nacionale/Reuters, 2026-12-19](https://www.nacionale.com/en/articles/japan-earthquake-today-hokkaido-magnitude-7-2-tsunami-warning-nemuro))
- 진도 추가: 函館市·盛岡市, 아오모리현 八戸市 南郷·東北町·おいらせ町·東通村 등에서 진도 4. ([読売新聞 via Yahoo!ニュース, 2026-12-19](https://news.yahoo.co.jp/articles/bc8a658bf9558df1b815fab11a27b872370a5a34), [青森放送 via Yahoo!ニュース, 2026-12-19](https://news.yahoo.co.jp/articles/d0a9f6f7f12e126b91fc8356e126e98454fcffeb))
- 기상청은 강하게 흔들린 홋카이도 시정촌의 토사재해 경보 기준을 잠정적으로 낮춰 운용한다고 발표했다(2026-12-19). ([気象庁, 2026-12-19](https://www.jma.go.jp/jma/press/2612/19c/20261219_zantei.html))

**러시아 관할 남쿠릴(일본은 영유권 주장) 피해**
- 남쿠릴 지구(Yuzhno-Kurilsky) 시장 Pavel Gomilevsky: **공동주택 17동에서 마감층 손상**. Yuzhno-Kurilsk(쿠나시르섬) 86동 점검 결과 심각한 손상 없음; Malokurilskoye(시코탄섬) 36동 중 7동, Krabozavodskoye(시코탄섬) 26동 중 10동 마감 손상. 시코탄의 스포츠학교 분원 "Afalina"와 Malokurilskoye 문화회관 2곳이 큰 손상. 보일러·급수·전력망은 정상 가동. 사상자 보고 없음(MChS 예비 정보). ([TASS, 2026-12-19](https://tass.ru/proisshestviya/28434871), [MK, 2026-12-19](https://www.mk.ru/incident/2026/12/19/v-17-domakh-rossiyskogo-regiona-vyyavili-povrezhdeniya-posle-zemletryaseniya.html), [Life.ru, 2026-12-19](https://life.ru/p/na-yuzhnyh-kurilah-povrezhdeniya-vyyavili-v-17-domah-posle-zemletryaseniya))

**후발지진 주의정보**
- 12-19 00:15 JST 발표, 특별한 주의 기간은 **2026-12-25 22:00 JST까지**(점검 시점 유효). 2022-12 운용 시작 후 3번째(2025-12, 2026-04-20에 이어). 기상청은 강하게 흔들린 지역에서 약 1주일 최대 진도 5강 정도의 지진에 주의를 당부했다. ([時事通信, 2026-12-19](https://www.jiji.com/jc/article?k=2026121900025&g=soc), [mediadogs, 2026-12-19](https://mediadogs.jp/2026/12/19/kouhatsu-jishin-advisory-hokkaido-sanriku/))

**여전히 미확인**
- 消防庁 공식 피해 보고(제n보) 원문, 일본 연안 쓰나미 실측값, 러시아 측 실측 파고, 기상청 최종 깊이(52 km vs 약 50 km).
- 차단된 출처: www.jma.go.jp, tass.ru, news.ksb.co.jp, tokyonewsmedia.com(직접 열람 불가, 검색 요약에 의존). www.tsunami.gov도 원문 보고서 때와 같이 미확인.

### 갱신 2 (2026-12-21)

3일 점검(2026-12-21 13:05Z detect 이후, 13:10Z~13:40Z 경 조사). 사상자 보고는 여전히 없다. 일본 쪽 피해 한 건이 추가되었고, 원문 보고서의 사실 하나를 바로잡는다.

**정정**
- 장주기 지진동 계급 2 관측 지역: "網走 지방과 根室 지방 중부" → **網走 지방, 根室 지방 중부, 宮城県 북부**. 원문은 홋카이도 보도(北海道新聞)만 따라 宮城県 북부를 빠뜨렸다. ([気象庁 報道発表, 2026-12-19 00:00](https://www.jma.go.jp/jma/press/2612/19a/202612190000.html), [気象庁 解説資料 PDF, 2026-12-19](https://www.jma.go.jp/jma/press/2612/19a/kaisetsu202612190000.pdf))

**트래픽 (5시간 → 12시간)**
- 원문은 onset 뒤 5시간만 확인했다. 2026-12-21 13:05Z detect의 `known` 항목에서 이 사건의 `traffic`은 **12시간 확인, `none`**(two_group_level 0.0, 반응 제품 없음)이다. 12-19(토) 아침 시간대(onset부터 12-19 09:54 JST까지)에도 JP 트래픽은 평소 범위 안에 있었다. 원문 4절의 "이후 구간은 판정되지 않았다"는 해소되었다.

**JMA 수치·여진**
- 기상청 제2보(「令和８年12月18日21時55分頃の北海道東方沖の地震について（第２報）」, 2026-12-19 16:00 발표): 발생 21:54, **M7.4(잠정), 깊이 52 km**, 최대 진도 5강(別海町), 홋카이도부터 中部 지방까지 진도 5약~1 관측. **12-19 15:00 현재 본진 뒤 진도 1 이상 지진 없음.** 갱신 1의 값과 같다. 제3보나 최종(확정) 값은 찾지 못했다. ([気象庁 第2報, 2026-12-19](https://www.jma.go.jp/jma/press/2612/19d/202612191600.html), [気象庁 解説資料 PDF, 2026-12-19 16:00](https://www.jma.go.jp/jma/press/2612/19d/kaisetsu202612191600.pdf), [ABEMA TIMES via Yahoo!ニュース, 2026-12-19](https://news.yahoo.co.jp/articles/0b6402421b35b12e4ced795034080ee9abc1f4c5))
- USGS(2026-12-21 13:10Z 경 조회): 진앙 반경 400 km, 본진 이후 M2.5 이상 지진은 2026-12-18 19:37Z mb 4.4 "66 km ENE of Shikotan"(us7000u75d) 1건뿐이고 그 뒤 새 여진은 없다. 본진 Mww 7.1·깊이 79.7 km·PAGER yellow(v5, 2026-12-19 14:50 처리, 노출 인구 갱신 1과 동일) 그대로. DYFI 42건 → **44건**(최대 CDI 6.7, 2026-12-21 01:44Z 갱신). ([USGS us7000u727](https://earthquake.usgs.gov/earthquakes/eventpage/us7000u727), [USGS us7000u75d](https://earthquake.usgs.gov/earthquakes/eventpage/us7000u75d))

**일본 피해**
- 消防庁: 찾은 가장 최근 보고는 제3보(2026-12-18 23:20 현재)로, **인적 피해·住家 피해 "被害報告なし"**, 화재 없음. 제4보 이후는 검색에서 찾지 못했다. ([消防庁 第3報 PDF, 2026-12-18](https://www.fdma.go.jp/disaster/info/items/20261218touhouokijishin3.pdf); 검색 요약으로 확인)
- **신규: 根室市 歯舞学園(의무교육학교)**: 지하 정화조가 솟아올라 배수 배관이 손상되어 화장실 등을 쓸 수 없게 되었다. 根室市 교육위원회는 12-20, **12-21~23 임시휴교**를 발표했다. ([釧路新聞, 2026-12-21](https://kushironews.jp/2026/12/21/728192/); 北海道新聞 기사 제목 "根室・歯舞学園が12月21日臨時休校 地震で水道配管損傷"(2026-12-20 경), 검색 요약으로 확인)
- 北海道建設新聞(e-kensin)은 "건물의 큰 피해 없음"이라고 정리했다(2026-12-19~20 경). ([e-kensin](https://e-kensin.net/n/n0a4d49a49b8f?gs=ff40f5c47d3207b4e1ff1567788ca9e6))
- 국토교통성 제1보: E44 根室道路(温根沼 IC~根室 IC) 점검 통행止め(2026-12-18). 이후 해제 여부는 확인하지 못했다. ([国土交通省 第1報 PDF](https://www.mlit.go.jp/common/002051373.pdf); 검색 요약으로 확인)

**러시아 관할 남쿠릴(일본은 영유권 주장)**
- 갱신 1 이후 새 피해·사상자 보고는 없다. 12-20 보도도 공동주택 17동 마감 손상, Yuzhno-Kurilsk 86동 심각한 손상 없음, 시코탄 공공시설 2곳 손상, 보일러·급수·전력망 정상이라는 같은 내용을 되풀이했다. ([Amur.Life, 2026-12-20](https://www.amur.life/news/2026/12/20/silnoe-zemletryasenie-s-ugrozoy-cunami-zafiksirovali-na-dalnem-vostoke), [Interfax](https://www.interfax.ru/russia/1137868), [AiF Sakhalin, 2026-12-19](https://sakhalin.aif.ru/incidents/zemletryasenie-povredilo-17-mnogokvartirnyh-domov-na-shikotane))

**쓰나미**
- 일본 연안 실측값과 러시아 측 실측 파고 모두 여전히 찾지 못했다. 기상청 자료 검색에서도 이 지진의 쓰나미 관측값은 나오지 않았다.

**후발지진 주의정보**
- 12-19 00:15 JST 발표, 특별 주의 기간 **2026-12-25 22:00 JST까지 유효**(점검 시점). 해제나 연장, 새 대규모 지진 보도는 없다. ([気象庁 後発地震注意情報 발표 이력](https://www.data.jma.go.jp/eew/data/nceq/list/202612190015_list.html), [weathernews, 2026-12-19](https://weathernews.jp/news/202612/190021/))

**여전히 미확인**
- 消防庁 제4보 이후·최종 피해 집계, 홋카이도청 피해 집계(住家 일부 파손 등), 일본·러시아 쓰나미 실측값, 기상청 확정 진원 요소.
- 검색 요약에만 나오고 출처를 특정하지 못해 채택하지 않은 내용: 根室市立図書館 장서 약 8,000권 낙하, 中標津町 役場 천장 복구는 해를 넘긴다는 보도.
- 차단된 출처(직접 열람 불가, 검색 요약에 의존): www.fdma.go.jp, www.jma.go.jp, www.interfax.ru, e-kensin.net, kushironews.jp.

### 갱신 3 (2026-12-25)

7일 점검(2026-12-25 13:07Z detect 이후, 13:13Z~13:45Z 경 조사). 사상자 보고는 여전히 없다. 후발지진 주의정보가 예정대로 끝났고, 根室市의 피해 집계와 러시아 측 복구 상황이 새로 나왔다. 원문·이전 갱신에서 바로잡을 사실 오류는 찾지 못했다(아래 "시코탄 공공시설 수"는 출처 간 불일치로 남긴다).

**후발지진 주의정보 (유효 → 종료)**
- 12-19 00:15 JST 발표된 「北海道・三陸沖後発地震注意情報」의 특별한 주의 호소 기간은 **연장 없이 예정대로 2026-12-25 22:00 JST(13:00Z)에 종료**되었다. 내각부·防災庁·기상청은 평소 지진 대비를 계속하라고 당부했다. ([HTB via Yahoo!ニュース, 2026-12-25](https://news.yahoo.co.jp/articles/334d1ac69bfe16c59c9f2f1b626b1b737ea633a9), [ATV青森テレビ via Yahoo!ニュース, 2026-12-25](https://news.yahoo.co.jp/articles/50f6dd997d79ed7d91f5a5466e899ecbb22b24cd), [ミヤギテレビ via Yahoo!ニュース, 2026-12-25](https://news.yahoo.co.jp/articles/b143e13c2cdf9fe33a30e310848ba83f1d6b182f), [NHK, 2026-12-25](https://news.web.nhk/newsweb/na/nd-20261225de97814))

**JMA 수치·여진**
- 기상청은 이 지진 자료를 매일 16:00에 이어 냈다: 제3보(2026-12-20 16:00, 발진기구 남북 방향 장력축, 태평양판 내부 지진), 제4보(12-21 16:00), 12-22 16:00, 12-24 16:00(검색 요약상 제7보). 12-24 자료도 **M7.4(잠정)·깊이 52 km(잠정)**, **12-24 15:00 현재 본진 뒤 진도 1 이상 지진 없음**. 확정(최종) 진원 요소는 아직 나오지 않았다. ([気象庁 第3報 PDF, 2026-12-20](https://www.jma.go.jp/jma/press/2612/20a/kaisetsu202612201600.pdf), [気象庁 第4報, 2026-12-21](https://www.jma.go.jp/jma/press/2612/21a/202612211600.html), [気象庁 PDF, 2026-12-22](https://www.jma.go.jp/jma/press/2612/22a/kaisetsu202612221600.pdf), [気象庁 PDF, 2026-12-24](https://www.jma.go.jp/jma/press/2612/24b/kaisetsu202612241600.pdf))
- 정부 지진조사위원회(地震調査研究推進本部) 평가: "12월 18일 21시 54분 홋카이도 동방 해역 깊이 약 50 km"에서 발생한 지진으로 평가(평가 문서 제목·첫 줄, 검색 요약으로 확인, 2026-12 발표). ([地震本部 評価 PDF](https://www.static.jishin.go.jp/resource/monthly/2026/20261218_off_hokkaido_1.pdf), [地震本部 情報 페이지](https://www.jishin.go.jp/main/oshirase/20261218_off_hokkaido.html))
- USGS(2026-12-25 13:13Z 조회): 진앙 반경 400 km, 2026-12-18 12:00Z 이후 M2.5 이상은 본진과 2026-12-18 19:37Z mb 4.4 "66 km ENE of Shikotan"(us7000u75d) 2건뿐, **12-21 이후 새 여진 없음**. 본진 Mww 7.1·깊이 79.7 km·PAGER yellow, DYFI 44건(최대 CDI 6.7, 최종 갱신 2026-12-21 01:44Z) 그대로. ([USGS us7000u727](https://earthquake.usgs.gov/earthquakes/eventpage/us7000u727), [USGS us7000u75d](https://earthquake.usgs.gov/earthquakes/eventpage/us7000u75d))

**일본 피해**
- **根室市 집계(신규)**: 시는 2026-12-24 정례 기자간담회에서 이 지진(시내 최대 진도 5약)으로 **피해 16건**을 확인했고 **인적 피해·住家 피해는 없다**고 발표했다. 北海道新聞 기사 제목은 "빈 점포 벽 붕괴, 4개 학교 외벽 균열 등"이다. 16건의 세부 내역은 원문을 열지 못해 확인하지 못했다. ([北海道新聞, 2026-12-24 경](https://www.hokkaido-np.co.jp/article/1433019/), [釧路新聞, 2026-12-25](https://kushironews.jp/2026/12/25/729309/); 둘 다 검색 요약으로 확인)
- 根室市 総合文化会館 홀 천장에 약 50 cm 균열(共同 배포 기사). ([東京新聞, 2026-12-19 경](https://www.tokyo-np.co.jp/article/535965))
- **根室市 歯舞学園(12-21~23 휴교 → 연내 수업 종료)**: 지하 정화조(汚水処理施設) 배관이 빠져 지상으로 떠올라 배수할 수 없게 되었다. 복구에 시간이 걸려 12-21부터 휴교한 채 연내 수업을 끝냈고, 12-24부터 겨울방학이다(학생 120명). ([北海道新聞](https://www.hokkaido-np.co.jp/article/1430844/), [UHB via auone, 2026-12-21 경](https://article.auone.jp/921ef7a5-b747-49cf-86c9-9e415f7bdbd3); 검색 요약으로 확인)
- 消防庁: 찾은 최신 보고는 여전히 제3보(2026-12-18 23:20 현재, 인적·住家 피해 보고 없음). 제4보 이후와 홋카이도청 전체 피해 집계는 찾지 못했다. ([消防庁 第3報 PDF, 2026-12-18](https://www.fdma.go.jp/disaster/info/items/20261218touhouokijishin3.pdf))

**러시아 관할 남쿠릴(일본은 영유권 주장)**
- 사할린주 지사 Valery Limarenko(2026-12-21): 사상자와 심각한 파괴는 없다. 시코탄 Malokurilskoye 7동·Krabozavodskoye 10동 공동주택의 회반죽·현관 마감 손상(갱신 1과 같은 수치). 주 비상위원회는 **쿠나시르·시코탄 건물 추가 점검**, 수리 서류 준비, 주 예비분 건축자재 배정을 결정했고, 학교 수리 일부는 겨울방학에 한다. 스포츠센터 "Afalina"(Malokurilskoye)는 다시 문을 열었다. 쿠릴 지구·남쿠릴 지구의 **고도 대비 태세는 유지**된다. 보일러·급수·전력망은 정상. ([RIA Novosti, 2026-12-21](https://ria.ru/20261221/kurily-2139951717.html), [m24, 2026-12-21](https://www.m24.ru/news/21122026/978142), [astv.ru, 2026-12-21](https://astv.ru/news/society/2026-12-21-na-kurilah-prodolzhaetsya-likvidaciya-posledstvij-zemletryaseniya), [Ridus, 2026-12-21](https://www.ridus.ru/na-kunashire-i-shikotane-obsleduyut-zdaniya-posle-zemletryaseniya-1020773.html))
- 같은 시기 강한 사이클론(최대 순간풍속 41 m/s)이 섬들을 지나갔다. 이투루프섬 Burevestnik 학교 지붕 판 2장, Kurilsk 건물 지붕·외벽 손상은 보도상 바람 피해로, 지진 피해로 세지 않는다. ([sakh.online, 2026-12-21](https://sakh.online/news/18/2026-12-21/posle-zemletryaseniya-i-silnogo-tsiklona-na-kurilah-prodolzhayut-otsenivat-uscherb-535030), [Rambler/Sakhalin 주정부 인용, 2026-12-21](https://news.rambler.ru/community/57640746-gubernator-valeriy-limarenko-na-kurilah-obsleduyut-povrezhdennye-zemletryaseniem-i-tsiklonom-zdaniya/))
- 출처 간 불일치: incidentia.ru(2026-12-22) 제목은 "시코탄 17동과 **사회시설 3곳** 손상"이다. 갱신 1은 TASS·MK(12-19)를 따라 큰 손상을 입은 공공시설 2곳(Afalina 분원, Malokurilskoye 문화회관)을 적었다. 세 번째 시설 이름은 찾지 못해 2→3으로 고치지 않고 "2~3곳"으로 둔다. ([incidentia, 2026-12-22](https://incidentia.ru/news/na-shikotane-posle-zemletryaseniya-povrezhdeny-17-2026-12-22))

**쓰나미**
- 일본 연안 실측값, 러시아 측 실측 파고 모두 여전히 찾지 못했다(기상청 자료 검색 결과에도 관측값 없음, 러시아 보도는 예측치 1.6 m만).

**여전히 미확인**
- 消防庁 제4보 이후·최종 피해 집계, 홋카이도청 집계, 根室市 16건 내역, 일본·러시아 쓰나미 실측값, 기상청 확정 진원 요소, 시코탄 손상 공공시설 수(2 vs 3).
- 차단된 출처(직접 열람 불가, 검색 요약에 의존): ria.ru, www.m24.ru, www.hokkaido-np.co.jp, kushironews.jp, news.yahoo.co.jp. www.jma.go.jp·www.fdma.go.jp도 이전 점검과 같이 검색 요약으로만 확인.

### 갱신 4 (2027-01-01)

14일 점검(2027-01-01 19:12Z 이후 조사). 12-25 이후 사상자, 피해 집계, 원인은 바뀌지 않았다. 消防庁의 새 보고가 나왔고, 이전 갱신의 사실 두 가지를 바로잡는다.

**정정**
- 여진: 갱신 3 때의 `> 최신` 줄은 "JMA·USGS 모두 12-18 이후 새 여진 없음"이라고 적었다. 정확하지 않다. 기상청이 말한 것은 "본진 뒤 **진도 1 이상** 지진 없음"(12-24 15:00 현재)이고, 12-22 자료는 활동이 활발하지 않지만 **규모가 작은 지진은 계속 일어나고 있다**고 적었다. USGS 목록에도 본진 약 7시간 뒤 mb 4.4(us7000u75d)가 있다. ([気象庁 PDF, 2026-12-22](https://www.jma.go.jp/jma/press/2612/22a/kaisetsu202612221600.pdf), [気象庁 第7報 PDF, 2026-12-24](https://www.jma.go.jp/jma/press/2612/24b/kaisetsu202612241600.pdf); 검색 요약으로 확인)
- 根室市 歯舞学園: "연내 수업을 끝냈다" → **9학년을 제외하고** 연내 수업을 끝내기로 12-21에 결정했다. 釧路新聞(12-22)은 정화조가 지면째 떠올랐고 액상화로 보이는 현상이 확인되었다고 전했다. 학생 수는 120명(北海道新聞)과 123명(釧路新聞)으로 갈린다. 1월 수업 재개나 복구 완료 보도는 찾지 못했다. ([北海道新聞, 2026-12-21 경](https://www.hokkaido-np.co.jp/article/1430844/), [釧路新聞, 2026-12-22](https://kushironews.jp/2026/12/22/728450/); 검색 요약으로 확인)

**일본 피해**
- 消防庁 제3보(12-18 23:20 현재) → **제4보(2026-12-28 14:00 현재)**: 인적 피해·住家 피해 "被害報告なし"로 그대로다. 홋카이도의 재해대책연락본부는 12-25 22:00 JST에 폐지되었다. 보고서는 여전히 속보이며 최종(확정)이라고 밝히지 않았다. ([消防庁 第4報 PDF, 2026-12-28](https://www.fdma.go.jp/disaster/info/items/20261218touhouokijishin4.pdf); 검색 요약 두 번으로 확인)
- 갱신 2에서 출처를 특정하지 못해 뺐던 내용의 출처를 찾았다: 根室市図書館 서고에서 책·자료 약 8,000권이 떨어졌고 사무실 유리가 깨졌다. ([HBC via Yahoo!ニュース, 2026-12-19 경](https://news.yahoo.co.jp/articles/980d53a75d924a8822977e67f520ae6394aa4658))

**JMA·지진조사위원회·여진**
- 기상청 제8보(2026-12-25 17:00)도 **M7.4(잠정)**이다. 확정 진원 요소는 아직 나오지 않았다. ([気象庁 第8報, 2026-12-25](https://www.jma.go.jp/jma/press/2612/25e/202612251700.html))
- 地震調査委員会 평가(2026-12-19 공표, 갱신 3에서 첫 줄만 확인)의 내용: 발진기구는 남북 방향 장력축이고 **태평양판 내부에서 일어난 지진**이며, 쿠릴 해구 장기평가가 상정한 "침강한 판 안의 조금 얕은 지진"(M8.4 안팎)보다 규모가 작다. ([地震本部 評価 PDF](https://www.static.jishin.go.jp/resource/monthly/2026/20261218_off_hokkaido_1.pdf); 검색 요약으로 확인)
- 새 지진: **2026-12-30 00:00 JST**(12-29 15:00Z), 진앙지명 홋카이도 동방 해역(北海道東方沖), JMA M4.1·깊이 약 60 km, **根室市 진도 1**. USGS는 mb 4.3, 깊이 82 km "42 km SSE of Shikotan"(us7000u97r)으로, 본진 진앙에서 남서쪽 약 89 km다. 기상청이 이 지진을 여진으로 분류했다는 자료는 찾지 못했다. ([FNN via Yahoo!ニュース, 2026-12-30](https://news.yahoo.co.jp/articles/f0656f0fc7db4ff7813ec90ed502364eb6710daf), [USGS us7000u97r](https://earthquake.usgs.gov/earthquakes/eventpage/us7000u97r))
- 같은 날 15:38 JST 根室半島 남동 해역 M4.1(깊이 약 50 km, 根室市 진도 3)은 진앙지명이 다르고, 이 지진의 여진이라는 보도는 없다. 두 지진 모두 쓰나미 우려가 없다고 발표되었다. ([ウェザーニュース, 2026-12-30](https://weathernews.jp/news/202612/301538quake/))
- USGS(2027-01-01 19:13Z 경 조회): 본진 Mww 7.1·깊이 79.7 km·PAGER yellow·노출 인구는 그대로, DYFI 44건 → **57건**(최대 CDI 6.7). 반경 400 km의 나머지 새 지진은 2026-12-26 22:31Z mb 4.6(us7000u8qf, 깊이 10 km) 1건으로, 본진에서 약 300 km 떨어져 있다. ([USGS us7000u727](https://earthquake.usgs.gov/earthquakes/eventpage/us7000u727), [USGS us7000u8qf](https://earthquake.usgs.gov/earthquakes/eventpage/us7000u8qf))

**러시아 관할 남쿠릴(일본은 영유권 주장)**
- 건물 점검은 중간 경과만 있다: 2026-12-24까지 시코탄 Malokurilskoye·Krabozavodskoye의 **건물 15동**(학교 2곳, 유치원 3곳, 문화회관 2곳, Afalina 분원, 공동주택 포함)을 점검했고 일부는 수리를 시작했다. 위원회는 그 주 말까지 일할 예정이었다. 쿠나시르를 포함한 최종 결과나 12-25 이후의 새 피해 보도는 찾지 못했다. ([Российская газета, 2026-12-24](https://rg.ru/2026/12/24/reg-dfo/na-shikotane-proveriaiut-sostoianie-zdanij-posle-zemletriaseniia.html), [astv.ru, 2026-12-24](https://astv.ru/news/society/2026-12-24-posle-zemletryaseniya-na-shikotane-obsleduyut-shkoly-detsady-i-zhilye-doma))
- 손상 공공시설 2곳과 3곳의 차이: incidentia.ru(12-22)가 센 세 번째 시설은 Malokurilskoye의 **유치원 "Romashka"**다. TASS(12-19) 등 다른 매체는 2곳(Afalina 분원, 문화회관)만 적었고 이 유치원을 적은 다른 출처는 없어 "2~3곳"을 유지한다. ([incidentia, 2026-12-22](https://incidentia.ru/news/na-shikotane-posle-zemletryaseniya-povrezhdeny-17-2026-12-22), [TASS, 2026-12-19](https://tass.ru/proisshestviya/28434871))

**최종 여부.** 이번 확인으로 추적을 끝낸다(`--final`). 근거는 playbook 9절 4단계의 조건 가운데 "1주 동안 바뀐 것이 없음"이다. 12-25 이후 사상자·피해 집계·원인이 그대로이고, 12-28 消防庁 제4보도 피해 보고 없음을 유지했다. 위의 정정과 시코탄 점검 경과는 모두 12-25 이전에 나온 보도에서 왔다. 당국이 수치를 최종이라고 선언한 것은 아니다.

**끝까지 미확인**
- 일본 연안과 러시아 측의 쓰나미 실측값, 기상청 확정 진원 요소, 쿠나시르·시코탄 건물 점검 최종 결과, 홋카이도청 전체 피해 집계, 根室市 16건의 세부 내역, E44 根室道路 통행금지 해제 시각.
- 차단된 출처(직접 열람 불가, 검색 요약에 의존): www.fdma.go.jp, www.jma.go.jp, www.data.jma.go.jp, www.jishin.go.jp, www.static.jishin.go.jp, www.hokkaido-np.co.jp, kushironews.jp, tass.ru, astv.ru, sakh.online, ja.wikipedia.org. 다른 일본·러시아 매체도 검색 요약으로만 읽었다. 직접 읽은 것은 USGS뿐이다.
