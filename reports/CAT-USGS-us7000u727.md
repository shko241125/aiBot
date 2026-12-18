# CAT-USGS-us7000u727 — 홋카이도 동쪽 해역(남쿠릴 인근) M7.1 지진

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
