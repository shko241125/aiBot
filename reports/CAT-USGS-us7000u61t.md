# CAT-USGS-us7000u61t — 중국 간쑤성(Gansu) M5.4 지진

> 최신 (2026-12-18 기준): 사망 62명(간쑤 60·닝샤 2, 12-14 17:20 CCTV), 부상은 간쑤 142명(12-14 간쑤성 발표회, 신화) 및 합계 148명(12-15 Yicai, 신화 인용), 간쑤 6,380간(間) 가옥 도손(12-14 간쑤성 응급관리청), 2,180가구 7,525명 전이 안치(12-14), 수색·구조는 12-14 사실상 종료했으나 당국은 최종 수치라고 밝히지 않았고 경제 손실 발표는 없다.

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

## 갱신 이력

### 갱신 1 (2026-12-18)

12-15 이후 보도를 웹 검색으로 다시 확인했다. 언론·관영 사이트 원문(yicaiglobal.com, m.gmw.cn, en.wikipedia.org)은 이 세션의 network 허용 범위 밖이라 열지 못했다(DNS 실패). 아래 수치는 모두 검색 발췌문 기준이며, 출처는 모두 2026-12-14 간쑤성 회닝(会宁) 5.8급 지진을 다룬 보도다. 중국 측 수치는 모두 관영 매체·당국 발표이며, 이를 독립적으로 검증한 출처는 찾지 못했다.

**바뀐 수치**

- 사망: 62명 유지(간쑤 60, 닝샤 시지(西吉) 2). 12-14 17:20 기준 CCTV·신화 보도([光明网, 2026-12-15](https://m.gmw.cn/2026-12/15/content_1304595154.htm), [网易 专题](https://news.163.com/special/huining/)). 12-16·12-17 보도도 62명으로 같다([Nature World News, 2026-12-16](https://www.natureworldnews.com/articles/74562/20261216/gansu-earthquake-death-toll-rises-62-survivors-face-freezing-conditions.htm), [QNC News, 2026-12-17](https://qncnews.com/2026/12/17/gansu-earthquake-toll-stands-at-62-as-search-and-rescue-work-concludes/)). Wikipedia 문서는 사망 64명, 부상 154명(중상 12명)으로 적었으나 당국 발표로 확인하지 못했다(미확인).
- 부상: 121명 이상 → 간쑤 142명(중상 12명, 경상 130명, 12-14 18시 기준, 간쑤성 기자회견을 인용한 신화 보도; [科技日报, 2026-12-14](https://www.stdaily.com/web/gdxw/2026-12/14/content_629895.html), [凤凰网, 2026-12-14](https://feng.ifeng.com/c/8yrG4s4JnGF)), 닝샤 5명(12-14 13시, [新华网, 2026-12-14](https://www.news.cn/20261214/67d81ca7b4d8463682b25774894c5204/c.html)). 합계 148명은 신화를 인용한 [Yicai Global(2026-12-15)](https://www.yicaiglobal.com/news/at-least-62-dead-148-injured-after-58-magnitude-quake-in-chinas-gansu) 보도다. 원문을 열지 못해 내역은 확인하지 못했다.
- 가옥 피해: 간쑤 6,380간(間) 도손(倒损)을 간쑤성 응급관리청이 발표했다([腾讯新闻, 2026-12-14](https://news.qq.com/rain/a/20261214A09KAF00), [HK01, 2026-12-14](https://global.hk01.com/即时中国/60421484/甘肃5-8级地震-已致62人遇难-6380间房屋倒损)). 이후 9,208간 피해, 회닝 17개 진(鎭)·145개 행정촌·23.89만 명 이재라는 수치가 검색 요약 1건에 나왔으나 출처 기사를 특정하지 못했다(미확인).
- 이재민: 22개 전이 안치점에 2,180가구 7,525명 안치(12-14 18시 기준, [光明网, 2026-12-15](https://m.gmw.cn/2026-12/15/content_1304595154.htm)). 평터우촨(平头川) 진에서만 5,000여 명 임시 안치([光明网, 2026-12-15](https://m.gmw.cn/2026-12/15/content_1304595185.htm)). 12-16까지 계획 2,112채 중 조립식 주택 674채 완공(신화 인용, [heyday.news, 2026-12-16 전후](https://heyday.news/articles/gansu-huining-earthquake-prefab-housing-toll-62-bc8c18b7); 신화 원문 미확인).
- 수색·구조: 간쑤성 기자회견에서 소방 구조대가 2차 수색을 마쳐 "수색 임무는 기본적으로 끝났다"고 밝혔다([科技日报, 2026-12-14](https://www.stdaily.com/web/gdxw/2026-12/14/content_629855.html)). 실종자 수는 발표되지 않았다.
- 대응: 국가 자연재해 구조 응급대응이 3급에서 2급으로 올라갔다. 재정부·응급관리부가 중앙 구재자금 1.4억 위안, 국가발전개혁위가 중앙 예산 내 투자 1억 위안을 배정했다([四川在线 封面新闻](https://cbgc.scol.com.cn/news/8223275), [腾讯新闻, 2026-12-14](https://news.qq.com/rain/a/20261214A09KAF00)). 경제 손실 추정치는 발표되지 않았다.

**원 보고서 사실의 정정**

- 3절의 "주택 6,380채"는 단위가 틀렸다. 원 발표는 6,380간(間, 방·칸 단위)이며 주택 채 수가 아니다. 출처도 Wikipedia가 아니라 간쑤성 응급관리청 발표로 확인되었다.
- "44명 매몰"(Wikipedia 인용)은 당국 출처로 확인되지 않는다. 당국 수치는 41명 피매몰(12-14 09시, 간쑤성 당위 선전부: 사망 37·부상 88·피매몰 41; [新浪, 2026-12-14](https://news.sina.cn/gn/2026-12-14/detail-inkeannk4079818.d.html))이며, CCTV의 "약 41명"과 일치한다.
- 1절·3절의 "사망 62명, 부상 121명 이상(간쑤 60명·116명)"은 다른 시점의 수치를 섞었다. 부상 121명(간쑤 116, 닝샤 5)은 사망 61명(간쑤 59)이던 12-14 13시 집계이고, 간쑤 사망 60명은 17:20 집계다.
- 진앙 지명: 중국지진대망(CENC)은 진앙을 간쑤 바이인(白银)시 회닝현 라오쥔포(老君坡)진, 깊이 10 km로 발표했다([新华网, 2026-12-14](https://www.xinhuanet.com/politics/20261214/02fb10c83a2743d8a35cdc84766a8f35/c.html)). Wikipedia 문서 제목도 이제 "2026 Huining earthquake"다(검색 결과 제목 기준, URL은 그대로 2026_Xiji_earthquake). 4절의 Huining/Xiji 지명 불일치는 회닝으로 정리된다.
- 다시 확인했으나 바뀌지 않은 사실: 발생 시각 12-14 05:13 베이징 시각(21:13Z), USGS Mww 5.4, CENC 5.8, 깊이 10 km.

**남은 미확인**: 최종 수치 선언 없음. 부상 합계 148명과 Wikipedia의 64명·154명, 9,208간·23.89만 명의 원 출처. 경제 손실.
