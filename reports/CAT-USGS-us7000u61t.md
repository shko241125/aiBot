# CAT-USGS-us7000u61t — 중국 간쑤성(Gansu) M5.4 지진

- 분류: `disaster` / 신뢰도: `high`
- 재현 조건: `python3 -m sentinel detect --lookback-hours 24` (live, as_of 2026-12-15T01:09Z)
- 분석 시점: 2026-12-15 01:14Z 경

## 1. 한 줄 결론

2026-12-14(월) 현지 05:13경(CST, UTC+8; 2026-12-13T21:13Z) 중국(CN) 간쑤성 Dingxi 동북동 73 km 지점에서 지진이 일어났다. USGS 규모는 Mww 5.4, 중국지진대망(CENC) 규모는 5.8(관영 매체 인용)이다. 관영 매체 집계로 사망 62명, 부상 121명 이상이다(2026-12-14 보도). 많은 주택이 파손되었다. 중국은 Google 트래픽 패널 밖이라 트래픽 반응은 판정 대상이 아니다. 사건은 USGS 기록과 여러 언론 보도가 장소와 시각에서 일치하여 신뢰도는 high다.

## 2. 감지 내용

| 항목 | 값 |
|---|---|
| 출처 | USGS, https://earthquake.usgs.gov/earthquakes/eventpage/us7000u61t |
| 제목 | "M 5.4 - 73 km ENE of Dingxi, China" |
| 진원 | 2026-12-13T21:13:20Z, 35.8443N 105.3684E, 깊이 10 km |
| 규모 | Mww 5.4 |
| PAGER | yellow (경제 손실 yellow, 사망 green). 사망 1명 이상일 확률은 약 9.5%로 추정 |
| 최대 진도 | ShakeMap MMI 6.4. DYFI 응답 6건(CDI 4) |
| tier | notable |
| onset / until | 2026-12-13T21:13Z (onset_epoch 1797196400) / until_epoch 1797239600 |
| country | CN |
| traffic | `not-in-panel` (중국의 Google 트래픽은 판정하지 않는다. Google 제품이 차단되어 있다) |

PAGER 설명(USGS losspager comments.json, 2026-12-14T21:20Z 갱신본): "경제 손실 yellow, 피해는 국지적일 것, 사망 green". 이 지역 건물은 진동에 취약한 adobe 블록과 비보강 벽돌이 많고, 산사태 같은 2차 재해 전례가 있다고 적혀 있다. USGS cities 자료에서 진앙에 가장 가까운 큰 도시는 Pingtouchuanxiang(인구 약 1.1만, MMI 6.1)이다. Dingxi 시(약 270만)는 MMI 3.7로 추정된다.

GDACS 적색·황색 경보(2026-12-11~12-15)에는 이 지진이 없다. 가뭄 경보만 있다.

## 3. 판정 근거

웹 검색 발췌문 기준이다(4절 참조).

- 사상자: 관영 매체는 사망 62명, 부상 121명 이상으로 확인했다. 간쑤성 60명 사망·116명 부상, 이웃 닝샤(Ningxia) 2명 사망·5명 부상이다. ([CBS News, 2026-12-14](https://www.cbsnews.com/news/gansu-china-deadly-earthquake/), [weather.com, 2026-12-14](https://weather.com/2026/12/14/news/china-deadly-earthquake-gansu-province-huining)) Al Jazeera는 최소 61명 사망으로 보도했다. ([Al Jazeera, 2026-12-14](https://www.aljazeera.com/news/2026/12/14/earthquake-in-northwest-china-kills-at-least-39)) 초기 보도는 39명이었다. ([Japan Times, 2026-12-14](https://www.japantimes.co.jp/news/2026/12/14/asia-pacific/earthquake-in-northwest-china/))
- 피해: Wikipedia 문서는 Huining 현에서 최소 59명 사망, 116명 부상, 44명 매몰, 주택 6,380채 파손·붕괴로 적었다. ([Wikipedia "2026 Xiji earthquake"](https://en.wikipedia.org/wiki/2026_Xiji_earthquake), 열람 시점 미기록) 관영 CCTV는 약 41명이 잔해 아래 있는 것으로 본다고 전했다. 구조는 눈과 영하의 날씨 속에서 진행되었다(CBS 발췌문).
- 규모와 위치: USGS는 Mww 5.4다. 관영 매체는 CENC를 인용해 5.8로 보도했다. 진앙은 Huining 현(Baiyin 시, 간쑤)으로 보도되었다(weather.com). Wikipedia는 이 지진을 "2026 Xiji earthquake"(닝샤 Xiji 현)로 부른다. 기관마다 진앙 지명이 다르다.
- 시각 대조: USGS 21:13Z는 베이징 시각 12-14 05:13이다. 언론 보도 일자(12-14)와 맞는다.

**분류.** 지진이므로 `disaster`다. 신뢰도는 `high`다. USGS 기록과 여러 독립 언론이 장소와 시각에서 일치한다. 트래픽 반응이 없는(판정 대상이 아닌) 것은 분류와 무관하다(playbook 3b 4번).

## 4. 남은 불확실성

- **언론 원문 미확인.** cbsnews.com 등 언론 사이트는 이 세션의 network 허용 범위 밖이어서 열지 못했다(DNS 실패). 사실 서술은 웹 검색 발췌문에 기댄다. 중국어 검색에서는 이 지진의 보도를 찾지 못했다. 그래서 CENC 규모 5.8과 관영 매체 수치는 영문 언론의 인용을 거친 것이다.
- **사상자 수.** 12-14 하루 사이 39 → 61 → 62명으로 늘었다. 매몰자가 남아 있어 더 늘 수 있다. Wikipedia의 59명과 주택 6,380채는 관영 매체 원문으로 확인하지 못했다.
- **진앙 지명.** Huining(간쑤)과 Xiji(닝샤)로 갈린다. USGS 좌표는 두 지역의 경계 부근이다(추론).
- **트래픽.** 중국은 패널 밖이다. 주·도 단위 Google 자료는 없다. IODA의 지역 단위 연결성은 이번에 조회하지 않았다.
- **PAGER와 실제의 차이.** PAGER는 사망 green(1명 이상일 확률 약 9.5%)으로 추정했지만, 보도된 사망자는 60명을 넘는다. PAGER 경보는 경제 손실 yellow로 올라갔다.
- 분석 순서: 이 사건의 뉴스 검색 일부를 claim(01:13Z)보다 먼저 했다. 판정에는 영향이 없다.

## 5. 감지기에 대한 시사점

- 트래픽으로는 볼 수 없는 사건을 카탈로그 경로가 잡은 사례다. BEHAVIOUR.md 10절이 설계한 그대로다.
- USGS 항목의 PAGER yellow는 경제 손실 기준이었다. 사망 green 추정과 실제 피해가 크게 달랐다. yellow 이상을 올리는 현재 규칙이 이 사건을 놓치지 않았다는 점만 적는다. recalibration과 config 변경은 권고하지 않는다.
