# 2026년 사회 이벤트 감지 결과 (행동 계층)

- 대상 기간: 2026-01-01 ~ 2026-11-30 (평가 가능 330.8일), 인구 500만 이상 123개국
- 감지기: 행동 계층(`python3 -m sentinel backtest --cache <dump> --scored-from 2026-01-01T00:00`), 임계치는 `config/behaviour.json`
- 방법과 근거: [docs/BEHAVIOUR.md](../docs/BEHAVIOUR.md)
- 이전 보고서 [2026-year-to-date.md](2026-year-to-date.md)는 장애 감지(연결성 계층) 기준이며, 이 문서가 새 목적(사회 이벤트·재난) 기준의 목록이다.

## 임계치

| 통계량 | 의미 | notable | major |
|---|---|---|---|
| breadth | 같은 30분에 "평소와 다른" 나라의 비율 | 4개국 이상 (0.0285) | 8개국 이상 (0.061) |
| country | 한 나라가 자기 평소 꼬리(상위 1%) 대비 몇 배인가 (두 번째로 큰 증거 그룹 기준) | 2.5 | 3.8 |

두 통계량 모두 2개 bin(1시간) 연속 초과가 조건이고, 4시간 이내의 초과는 하나의 이벤트로 묶는다.
예산은 통계량당 notable 연 24건, major 연 6건이며, 증가(위쪽)와 감소(아래쪽)를 같은 기준으로 센다.

## 요약

49건(연 환산 54건), 그중 major 15건. "최소 연 5건" 조건은 major만으로도 충족한다.

| 원인 분류 | 건수 | 그중 major |
|---|---|---|
| 달력·종교 | 25 | 8 |
| 사회 이벤트 | 15 | 6 |
| 인프라 장애 | 3 | 1 |
| 돌발 사건 | 1 | 0 |
| 재난 | 1 | 0 |
| 미확인 | 4 | 0 |

- 방향: 49건 중 최상위 국가 기준으로 감소(down) 26건, 증가(up) 17건, 혼합 6건. 야간 급증(축구 중계, 새해, 라마단 새벽 식사)과 휴일 아침 감소가 두 축이다.
- 데이터 이상으로 판정된 이벤트는 0건이다. Google 데이터 재조정(mass step)은 2026년에 5회(Search 3회, Maps 2회) 감지됐고, 그 24시간 동안 해당 제품만 판정에서 제외했다.
- **원인 확인의 한계**: 원인은 별도 agent가 웹 검색 결과의 발췌문으로 대조했다. 이 세션에서는 외부 페이지를 직접 열 수 없어 원문은 확인하지 못했다. "높음"은 발췌문에 장소와 시각이 모두 나온 경우다. 출처 링크는 발췌문이 나온 페이지다.

## 이벤트 목록

제품별 변화율은 S=Search, Y=YouTube, M=Maps, G=Gmail의 bounded change(%)다. −50은 "절반이 사라짐", +50은 "지금 있는 것의 절반이 새로 생김"을 뜻한다. 시각은 UTC, 나라 옆 시각은 현지 시각이다.

| 시작 (UTC) | 등급 | 크기 | 상위 국가 (현지 시각) | 최상위 국가의 제품별 변화 | 분류 | 원인 | 신뢰도 |
|---|---|---|---|---|---|---|---|
| 01-01 00:00 | **major** | 48개국 / 수준 4.5 | MZ 03:30, GT 02:00, CI 03:00 | MZ: S+51 Y+73 M+80 G+3 | 달력·종교 | 새해 전야·새해 첫날: 88개국에서 현지 01:30~03:30에 사람들이 깨어 있고 이동 중 | 높음 |
| 01-03 07:30 | notable | 수준 3.5 | VE 04:30 | VE: S+50 Y+79 M+73 G+37 | 돌발 사건 | 미군의 카라카스 공습과 Maduro 체포: 현지 02:00경부터 폭발, 베네수엘라 전 제품 야간 급증 [출처](https://www.aljazeera.com/news/2026/1/3/explosions-heard-over-venezuelan-capital-caracas-amid-us-tensions) | 높음 |
| 01-18 21:30 | notable | 5개국 | MA 22:30, SN 21:30, CF 23:00 | MA: S+42 Y+2 M-66 G-38 | 사회 이벤트 | AFCON 2025 결승 Morocco–Senegal (연장, 22:35 GMT경 종료): 세네갈·모로코에서 Maps −66% [출처](https://aljazeera.com/sports/2026/1/18/senegal-beat-hosts-morocco-to-win-afcon-2025-after-farcical-walk-off) | 높음 |
| 02-16 14:00 | notable | 4개국 / 수준 2.8 | VN 01:00, EC 10:30, BO 10:00 | VN: S+38 Y+58 M+48 G-2 | 달력·종교 | 남미 Carnival 월요일 + 베트남 Tết 자정(Giao thừa) — 서로 다른 두 원인이 한 이벤트로 병합 [출처](https://timeanddate.com/holidays/ecuador/carnival-monday) | 높음 |
| 02-18 00:00 | **major** | 9개국 / 수준 3.8 | AF 05:00, ML 05:30, PS 05:00 | AF: S+71 Y+77 M+78 G+39 | 달력·종교 | 라마단 첫 suhoor(새벽 식사), 2/18 시작 국가군(아프가니스탄·팔레스타인·사헬 등) [출처](https://gulfnews.com/world/mena/ramadan-2026-countries-officially-confirm-first-day-of-fasting-1.500441939) | 높음 |
| 02-18 19:00 | **major** | 7개국 / 수준 4.4 | PY 16:00, PK 05:30, TJ 05:30 | PY: S-49 Y-75 M-35 G-54 | 달력·종교 | 라마단 첫 suhoor, 2/19 시작 국가군(파키스탄·방글라데시·중앙아시아) + 파라과이 전국 정전(현지 15:18) 병합 [출처](https://gulfnews.com/uae/ramadan/ramadan-2026-these-countries-have-confirmed-thursday-as-the-first-day-of-the-holy-month-1.500446572) | 높음 |
| 03-05 02:30 | notable | 5개국 | NE 04:00, CU 21:30, CF 03:30 | NE: S+50 Y+49 M+36 G+19 | 미확인 | 단일 원인 없음: 사헬의 라마단 야간 활동과 쿠바 전력망 붕괴(3/4)가 우연히 겹친 경계선 통과 [출처](https://www.adn40.mx/internacional/2026-03-04/cuba-sufre-mayor-apagon-en-cuatro-anos-fallo-masivo-en-sistema-electrico/) | 낮음 |
| 03-20 00:30 | **major** | 9개국 | DZ 09:00, EG 06:00, PS 08:00 | DZ: S+53 Y+12 M-2 G+33 | 달력·종교 | Eid al-Fitr(3/20 금): 아랍권·서아프리카의 Eid 아침, 중앙아시아의 Nowruz [출처](https://www.khaleejtimes.com/world/eid-al-fitr-2026-countries-march-20-21?amp=1) | 높음 |
| 03-23 03:00 | notable | 6개국 | MY 11:30, AZ 07:30, CI 04:00 | MY: S-9 Y+30 M-26 G-19 | 달력·종교 | Eid/Nowruz 연휴 연장(말레이시아·카자흐스탄·아제르바이잔) + 서아프리카의 라마단 종료 직후 새벽 [출처](https://www.officeholidays.com/amp/calendars/2026/03/23) | 중간 |
| 03-30 01:00 | notable | 6개국 | RS 07:00, AT 07:00, SL 04:30 | RS: S-23 Y-32 M-14 G-7 | 달력·종교 | 유럽 서머타임 전환(3/29) 후 첫 평일: 시계 기준으로 늦어진 아침 (행동 해석은 추정) [출처](https://www.timeanddate.com/news/time/europe-starts-dst-2026.html) | 중간 |
| 03-31 23:30 | **major** | 수준 4.5 | CD 01:00, TM 05:30, ZM 02:00 | CD: S+77 Y+72 M+33 G+4 | 사회 이벤트 | DR콩고, 월드컵 대륙간 플레이오프 결승에서 자메이카에 연장 1–0 승리(1974년 이후 첫 본선): 킨샤사 01:00 축하 [출처](https://www.aljazeera.com/sports/2026/3/31/dr-congo-beat-jamaica-in-world-cup-intercontinental-qualifying-finals) | 높음 |
| 04-02 07:00 | notable | 4개국 | IL 10:00, NI 01:00, ES 09:00 | IL: S-36 Y-35 M· G-23 | 달력·종교 | 성목요일 / 유월절 첫날(이스라엘·스페인·중미). Maps는 데이터 재조정으로 제외된 상태 [출처](https://www.timeanddate.com/holidays/israel/pesach-i) | 중간 |
| 04-02 12:30 | notable | 6개국 | MX 07:30, VE 09:00, CO 07:30 | MX: S-13 Y-28 M-33 G-3 | 달력·종교 | 성목요일(Jueves Santo): 중남미 전역 공휴일 [출처](https://www.officeholidays.com/byday/good-friday) | 높음 |
| 04-02 22:30 | **major** | 11개국 | ES 08:00, DK 07:00, SK 07:00 | ES: S-32 Y-53 M-83 G+3 | 달력·종교 | 성금요일(4/3) 아침: 유럽 전역 공휴일 (ES·DK·SK·NO·CZ·DE·HU·CH) [출처](https://www.officeholidays.com/byday/good-friday) | 높음 |
| 04-03 16:00 | notable | 7개국 | PT 17:00, CR 15:00, BR 15:30 | PT: S-7 Y-19 M-72 G-31 | 달력·종교 | 성금요일 오후: 포르투갈·중남미 [출처](https://www.officeholidays.com/byday/good-friday) | 높음 |
| 04-05 21:30 | **major** | 19개국 | AT 02:00, DE 01:30, HU 02:00 | AT: S+34 Y+48 M+45 G+2 | 달력·종교 | 부활절 일요일 밤~부활절 월요일: 중부 유럽의 휴일 전야 늦은 밤, 이어 휴일 아침 [출처](https://eures.europa.eu/eures-services/chat-eures-advisers/public-holidays-calendar_en) | 높음 |
| 04-08 04:30 | notable | 4개국 | ML 04:30, TG 05:00, GN 05:00 | ML: S-39 Y-38 M-52 G-6 | 미확인 | 원인 미확인: 서아프리카 5개국(ML·TG·GN·CM·CI)의 새벽 1시간 동시 감소, Gmail은 변화 없음 [출처](https://www.timeanddate.com/holidays/israel/pesach-vii) | 낮음 |
| 04-10 04:00 | notable | 4개국 | BG 07:00, GR 07:30, RS 06:30 | BG: S-25 Y-41 M-36 G-8 | 달력·종교 | 정교회 성금요일: 불가리아·그리스·세르비아 공휴일 [출처](https://eures.europa.eu/eures-services/chat-eures-advisers/public-holidays-calendar_en) | 높음 |
| 04-13 03:00 | notable | 7개국 | MM 16:30, LK 10:00, RO 07:30 | MM: S-22 Y-20 M-34 G-21 | 달력·종교 | 정교회 부활절 월요일 + 남·동남아 새해(Songkran, Thingyan, 싱할라·타밀 새해) [출처](https://www.officeholidays.com/holidays/orthodox-easter-monday) | 높음 |
| 05-01 10:00 | notable | 5개국 | AR 08:00, CL 07:00, PY 07:30 | AR: S-21 Y-35 M-60 G-10 | 달력·종교 | 노동절(5/1 금): 남미 아침, 남유럽 정오 [출처](https://www.officeholidays.com/byday/labour-day/2026) | 높음 |
| 05-01 16:00 | notable | 5개국 | CG 18:30, MY 02:00, PE 11:00 | CG: S-37 Y-58 M-26 G-46 | 달력·종교 | 노동절: 남미 오후, 말레이시아·한국 휴일 밤 [출처](https://www.officeholidays.com/byday/labour-day/2026) | 높음 |
| 05-14 04:30 | notable | 5개국 | DE 07:00, CH 07:00, AT 07:00 | DE: S-16 Y-31 M-55 G-10 | 달력·종교 | 주님 승천 대축일(5/14 목): DE·CH·AT·SE·NO 공휴일 [출처](https://www.officeholidays.com/byday/ascension-day) | 높음 |
| 05-25 04:30 | notable | 7개국 | AR 08:00, BG 07:30, AT 07:00 | AR: S-43 Y-39 M-64 G-15 | 달력·종교 | 성령 강림 월요일(유럽) + 아르헨티나 5월 혁명 기념일 + 미국 Memorial Day [출처](https://www.officeholidays.com/calendars/2026/05/25) | 높음 |
| 05-26 00:30 | **major** | 8개국 | EG 09:30, OM 08:00, AE 09:00 | EG: S-13 Y-12 M-65 G-20 | 달력·종교 | Arafah의 날(Eid al-Adha 전날): 금식 전 새벽 식사, 걸프·이집트의 첫 휴일 아침 [출처](https://www.khaleejtimes.com/gulf/eid-al-adha-dates-gcc-countries) | 높음 |
| 05-27 01:30 | **major** | 10개국 | PG 21:00, ML 02:30, DZ 09:30 | PG: S+51 Y+36 M-38 G-4 | 달력·종교 | Eid al-Adha(5/27 수): 북·서아프리카. 최상위 PNG는 State of Origin 1차전(럭비 리그) 시청 [출처](https://www.khaleejtimes.com/gulf/eid-al-adha-dates-gcc-countries) | 높음 |
| 05-28 05:00 | notable | 4개국 | TR 08:00, BD 11:00, NG 06:30 | TR: S-16 Y-49 M-43 G+3 | 달력·종교 | Eid al-Adha 이틀째: 방글라데시 Eid 당일, 튀르키예 Kurban Bayramı 둘째 날 [출처](https://gulfnews.com/uae/india-bangladesh-brunei-and-south-africa-to-mark-eid-al-adha-on-thursday-1.500554071) | 높음 |
| 06-13 22:30 | notable | 수준 3.1 | BD 05:00, TZ 02:30, RW 01:30 | BD: S+65 Y+58 M-6 G+17 | 사회 이벤트 | 월드컵 Brazil 1–1 Morocco: 방글라데시 04~06시, 모로코 자정 시청 [출처](https://www.espn.com/soccer/match/_/gameId/760419) | 높음 |
| 06-18 01:00 | notable | 수준 3.1 | GH 01:00 | GH: S+44 Y+49 M-12 G-10 | 사회 이벤트 | 월드컵 Ghana 1–0 Panama: 95분 결승골, 아크라 01:00경 [출처](https://www.espn.com/soccer/report/_/gameId/760434) | 높음 |
| 06-20 04:30 | **major** | 수준 4.2 | PY 02:30 | PY: S+68 Y+62 M+23 G-13 | 사회 이벤트 | 월드컵 Türkiye 0–1 Paraguay: 아순시온 자정 킥오프, 02:30까지 축하 [출처](https://www.aljazeera.com/amp/sports/2026/6/20/turkiye-knocked-out-of-world-cup-2026-after-1-0-defeat-to-10-man-paraguay) | 높음 |
| 06-24 02:00 | **major** | 수준 5.4 | CD 03:30, CO 23:30, BI 04:30 | CD: S+83 Y+85 M+52 G+24 | 사회 이벤트 | 월드컵 Colombia 1–0 DR Congo: 킨샤사 03~05시 시청 [출처](https://www.espn.com/soccer/report/_/gameId/760459) | 높음 |
| 06-24 22:30 | notable | 수준 2.6 | VE 19:00, BD 05:00, MZ 01:00 | VE: S-26 Y-48 M-19 G-36 | 재난 | 베네수엘라 지진(Mw 7.2·7.5 연쇄, 현지 18:04): 18:30부터 전 제품 감소. 같은 이벤트의 방글라데시·아이티는 월드컵 시청 [출처](https://emsc-csem.org/Special_reports/?id=420) | 높음 |
| 06-26 04:00 | notable | 수준 3.2 | PY 01:00 | PY: S+58 Y+58 M-10 G-28 | 사회 이벤트 | 월드컵 Paraguay 0–0 Australia: 아순시온 23:00 킥오프, 01:00 종료 [출처](https://www.espn.com/football/report/_/gameId/760469) | 높음 |
| 06-27 22:00 | **major** | 8개국 / 수준 7.3 | CD 02:30, GH 23:00, DZ 05:30 | CD: S+91 Y+81 M+43 G+20 | 사회 이벤트 | 월드컵 조별리그 최종일: DR Congo 3–1 Uzbekistan(사상 첫 토너먼트 진출), 킨샤사 00:30~02:30. Croatia–Ghana 등 동시 [출처](https://www.foxsports.com/stories/soccer/world-cup-roundup-dr-congo-austria-messi-june-27) | 높음 |
| 06-29 11:30 | notable | 5개국 | CL 07:30, BR 14:30, GT 06:30 | CL: S-32 Y-46 M-65 G-17 | 달력·종교 | 성 베드로·바울 축일(칠레·페루 공휴일) + 오후의 월드컵 32강 Brazil 2–1 Japan 병합 [출처](https://elperuano.pe/noticia/298856-feriado-del-29-de-junio-habra-fin-de-semana-largo-y-estos-son-los-beneficios-si-trabajas) | 높음 |
| 06-30 04:30 | notable | 수준 3.3 | MA 05:30, PY 01:30, TG 04:30 | MA: S+69 Y+73 M+49 G+26 | 사회 이벤트 | 월드컵 32강 Netherlands 1–1 Morocco, 모로코 승부차기 승: 모로코 05~06시 축하 [출처](https://www.foxsports.com/stories/soccer/netherlands-vs-morocco-how-to-watch-tv-channel-live-stream-2026-fifa-world-cup-round-of-32) | 높음 |
| 07-04 02:00 | **major** | 수준 4.1 | GH 03:30 | GH: S+55 Y+59 M+12 G+4 | 사회 이벤트 | 월드컵 32강 Colombia 1–0 Ghana: 가나 탈락, 아크라 03:30경 [출처](https://www.aljazeera.com/news/2026/7/4/arias-sends-colombia-into-world-cup-last-16-with-1-0-win-over-ghana) | 높음 |
| 07-05 20:30 | notable | 5개국 | BD 04:30, BR 19:00, LB 01:00 | BD: S+67 Y+52 M+10 G+23 | 사회 이벤트 | 월드컵 16강 Brazil 1–2 Norway: 브라질 탈락 [출처](https://www.espn.com/soccer/report/_/gameId/760504) | 높음 |
| 07-12 03:00 | notable | 5개국 | LR 04:00, PY 01:00, CH 06:00 | LR: S+48 Y+46 M+12 G+18 | 사회 이벤트 | 월드컵 8강 Argentina 3–1 Switzerland(연장 112분 결승골) [출처](https://www.espn.com/soccer/report/_/gameId/760513) | 높음 |
| 07-14 20:30 | notable | 6개국 | CU 17:30, BD 03:30, LB 00:00 | CU: S-27 Y-51 M-55 G-36 | 사회 이벤트 | 월드컵 준결승 Spain 2–0 France. 최상위 쿠바는 같은 날 전국 정전 [출처](https://www.beinsports.com/en-us/soccer/fifa-world-cup-2026/articles/when-are-the-semifinals-played-at-the-2026-fifa-world-cup-2026-07-11) | 높음 |
| 07-15 21:00 | notable | 수준 3.3 | BD 03:30, AR 18:00, NG 22:00 | BD: S+69 Y+60 M+18 G+29 | 사회 이벤트 | 월드컵 준결승 Argentina 2–1 England: 아르헨티나 18시, 방글라데시 03:30 축하 [출처](https://abc7ny.com/amp/post/what-know-world-cup-semifinals-france-spain-england-argentina-teams-are-playing-schedules-biggest-stars/19498273/) | 높음 |
| 07-19 19:30 | **major** | 18개국 / 수준 4.0 | BD 04:30, LB 01:00, MG 01:30 | BD: S+73 Y+69 M+22 G+40 | 사회 이벤트 | 월드컵 결승 Spain 1–0 Argentina(연장 106분 결승골) [출처](https://www.sbs.com.au/sport/fifa-world-cup-2026/knockout-stage) | 높음 |
| 07-25 14:00 | notable | 수준 3.1 | BF 14:00 | BF: S-44 Y-65 M-29 G-43 | 미확인 | 원인 미확인: 부르키나파소 토요일 14시 전 제품 30~65% 감소(정전·통신 장애 형태, 보도 없음) | 낮음 |
| 07-28 05:30 | notable | 수준 2.6 | AO 07:00, GN 06:00, TH 13:30 | AO: S-50 Y-50 M-52 G-36 | 인프라 장애 | 앙골라 최대 통신사 Unitel 사이버 공격(현지 02:20~): 전국 음성·데이터 중단 [출처](https://allafrica.com/stories/202607300023.html) | 높음 |
| 09-10 18:30 | **major** | 수준 4.6 | HN 12:30 | HN: S-46 Y-68 M-23 G-38 | 인프라 장애 | 중미 지역 전력망(SIEPAC) 장애(현지 11:47): 온두라스 전역 정전 [출처](https://www.elheraldo.hn/fotogalerias/honduras/que-habria-provocado-falla-electrica-apagon-afecto-honduras-apagon-centroamerica-HC31997624) | 높음 |
| 09-15 15:00 | notable | 4개국 | CR 09:30, SV 09:30, GT 09:30 | CR: S-23 Y+2 M-29 G-19 | 달력·종교 | 중미 독립기념일(9/15): CR·SV·GT·HN [출처](https://www.officeholidays.com/calendars/2026/09/15) | 높음 |
| 10-04 23:00 | notable | 5개국 | BI 02:30, KR 08:00, BF 00:30 | BI: S-21 Y-29 M-1 G-38 | 미확인 | 단일 원인 없음: 브라질 대선 1차 투표 개표의 밤 + 한국 대체공휴일 + 부룬디·부르키나파소의 미확인 심야 감소 [출처](https://www.aljazeera.com/amp/news/liveblog/2026/10/4/brazil-election-results-live-lula-and-bolsonaro-locked-in-a-tight-race) | 낮음 |
| 10-12 10:30 | notable | 6개국 | CL 09:00, CO 06:30, AR 07:30 | CL: S-32 Y-14 M-60 G-36 | 달력·종교 | 10/12 공휴일: Día de la Raza(중남미), 스페인 국경일, 브라질 Aparecida 성모 축일, 캐나다 추수감사절 [출처](https://www.officeholidays.com/calendars/2026/10/12) | 높음 |
| 11-02 12:30 | notable | 5개국 | SV 06:30, MX 07:00, BR 10:00 | SV: S-17 Y-30 M-49 G-3 | 달력·종교 | 위령의 날 / 죽은 자의 날(11/2 월): 멕시코·브라질·에콰도르·볼리비아 등 [출처](https://www.officeholidays.com/holidays/all-souls-day) | 높음 |
| 11-23 16:30 | notable | 수준 3.5 | CI 17:00, AR 14:00 | CI: S-38 Y-55 M-6 G-45 | 인프라 장애 | 코트디부아르 고압 송전망 사고(15:39, CIE 공지): 아비장 등 정전, 17시경부터 복구 [출처](https://www.lavenir.ci/economie/4678-coupure-generale-delectricite-la-cie-sexplique) | 높음 |

## 읽는 법과 주의점

1. **한 이벤트에 여러 원인이 섞일 수 있다.** 이벤트는 시간으로만 묶는다. 02-18(파라과이 정전 + 라마단), 06-24(베네수엘라 지진 + 월드컵 시청), 06-29(공휴일 + 월드컵), 07-14(쿠바 정전 + 준결승)가 그런 경우다. 분석 단계에서 나라 묶음별로 원인을 나눠야 한다.
2. **같은 휴일이 시간대를 따라 여러 번 잡힌다.** 성금요일은 유럽 아침과 중남미 오후로, 노동절은 두 번으로 나뉘었다. 4시간 병합 규칙의 결과이며, 예산을 그만큼 소비한다.
3. **참가국이 아닌 시청국이 잡힌다.** 방글라데시는 브라질·아르헨티나 경기마다 새벽 4시에 급증했다(06-13, 06-24, 07-05, 07-15, 07-19).
4. **인프라 장애가 일부 남는다.** 전국 정전은 "전 제품 동시 감소"로 나타나 사회 이벤트와 같은 통계량을 넘는다(온두라스, 코트디부아르, 앙골라, 파라과이). 완전한 차단(2개 이상 제품이 평소의 40% 이하)은 이벤트로 올리지 않고 그 나라를 14일간 판정에서 제외한다.
5. **지진·기상은 거의 보이지 않는다.** 2026년 M6.5 이상 지진 중 패널 국가에서 일어난 23건 가운데 임계치를 넘은 것은 베네수엘라 연쇄 지진뿐이고(멕시코·말레이시아는 임계치 미만의 약한 반응), GDACS 적색·주황 경보의 태풍·홍수·산불 가운데 우연 수준을 넘은 것은 없었다. 자세한 수치는 docs/BEHAVIOUR.md 7절.
6. **올림픽 개막식, Super Bowl, Eurovision, 미국 중간선거, Diwali는 잡히지 않았다.** 한 제품만 움직였거나 변화가 그 나라의 평소 변동 범위 안이었다.
