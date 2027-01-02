# aiBot — 전세계 인터넷 트래픽 sentinel

사람들이 인터넷을 **평소와 다르게 쓰는 순간**을 나라별로 감시하다가, 보정된 임계값을 넘으면 원인 분석 작업을 발화시키는 감지기. 목적은 장애가 아니라 사회 이벤트(월드컵·올림픽·공연·선거), 달력·종교 행사, 돌발 사건, 재난을 찾는 것이다.

```
IODA API ──▶ sensor (python3 -m sentinel detect)
                │  QUIET / DEGRADED → 종료
                │  FIRE → 분석 작업을 발화 (시간 예약 없음, 호출될 때만 실행)
                ▼
          analysis 세션 ──▶ reports/<EVENT_ID>.md, ledger/incidents.jsonl
                ▲                                   │
                └────── sensor가 ledger를 읽어 중복 발화 방지 ◀──┘
```

- **감지 대상**: Google 4개 제품(Search, YouTube, Maps, Gmail)의 나라별 사용량, 인구 500만 이상 123개국. 제품마다 사람들이 하는 일(찾기·보기·이동·업무)이 달라서, 이벤트는 손실이 아니라 제품 간 패턴으로 나타난다.
- **판정**: 현지 시각 기준 주간 기대값 대비 편차를 그 나라 자신의 꼬리(상위 1%)로 나눈다. 서로 독립된 증거 그룹 2개가 동시에 넘어야 그 나라가 "평소와 다르다". 편차에서는 지난 24시간의 수준을 빼되, 빼기 전 변화의 2배까지만 같은 방향으로 인정한다. 휴일·정전·금식 다음 날의 되돌림을 사건으로 읽지 않으려는 것이다.
- **임계값**: 통계량당 연간 이벤트 수 예산에서 역산. `breadth`(동시에 평소와 다른 나라 수) 4개국 notable / 8개국 major, `country`(한 나라의 수준) 2.5 notable / 3.8 major. 증가와 감소를 같은 기준으로 센다. 근거는 [docs/BEHAVIOUR.md](docs/BEHAVIOUR.md).
- **2026년 결과**: 49건(major 15건) — 달력·종교 25, 사회 이벤트 15, 인프라 장애 3, 돌발 사건 1, 재난 1, 미확인 4. 목록은 [reports/2026-societal-events.md](reports/2026-societal-events.md).
- **카탈로그 발견 경로**: 트래픽이 움직이지 않아도 USGS(경보 yellow 이상 지진, 이름 붙은 폭발), GDACS 적색 경보, Wikipedia 최다 열람 문서에 오른 사건을 찾아 보고하고, 해당 나라의 트래픽 반응을 따로 잰다. 근거는 docs/BEHAVIOUR.md 10절.
- **후속 갱신**: 재난·돌발 사건·기상·인프라 장애 이벤트는 사건 1·3·7일 뒤 사상자·피해·원인을 다시 확인해 보고서, Page, 웹 화면에 갱신을 덧붙인다. 근거는 docs/BEHAVIOUR.md 11절.
- **고정 휴일**: 매년 같은 날인 휴일 14개(크리스마스·새해 전후, 주현절, 정교회 성탄, 노동절, 성모승천, 중미 독립기념일, 10-12, 만성절·위령의 날, 무염시태)의 휴일 패턴은 웹 화면과 Page 이력에만 남기고 분석하지 않는다. 패턴이 다른 나라가 섞이거나 세 제품이 함께 떨어진 나라가 있으면 분석한다. 근거는 docs/BEHAVIOUR.md 13절.
- **동시 급증 (`surge`)**: 한 나라의 제품 셋 이상이 그 나라의 밤 상승 꼬리(99.5%)를 함께 넘으면 사건으로 본다(notable 1.0, major 2.0). 한밤의 공습·폭발·지진으로 나라 전체가 깨어나는 경우를 잡으려고 2026-12-28 미국의 쿠바 폭격을 놓친 뒤 추가했다. 같은 시간대 다른 나라 사건에 묻히지 않도록 따로 묶고 id 끝에 나라 코드를 붙인다. 급증에도 같은 되돌림 상한을 쓰되, 밤에는 사용량이 여러 날째 낮은 수준에 내려앉은 제품을 그 수준에서 다시 잰다. Wikipedia 경로도 전쟁·침공·공습 기사와 갑자기 많이 읽힌 나라 기사를 보도록 넓혔고, 공습 헤드라인을 한 나라가 갑자기 차지하는 경우를 GDELT에서 찾는 뉴스 경로를 더했다. 근거는 docs/BEHAVIOUR.md 14절.
- **알려진 한계**: 지진·태풍·홍수는 국가 단위 자료에서 거의 보이지 않는다(M6.5 이상 지진 23건 중 뚜렷한 반응은 베네수엘라 1개 사건).
- **분석 절차**: [docs/ANALYSIS_PLAYBOOK.md](docs/ANALYSIS_PLAYBOOK.md).
- **장애 감지(이전 목적)**: 연결성 4개 신호와 지역 계층은 그대로 남아 있고 `--layer connectivity`로 실행한다. 근거는 [docs/METHODOLOGY.md](docs/METHODOLOGY.md), [docs/HYBRID_THRESHOLD.md](docs/HYBRID_THRESHOLD.md). sensor는 더 이상 이 계층으로 발화하지 않는다.

## 실행

Python 3 표준 라이브러리만 사용한다. `api.ioda.inetintel.cc.gatech.edu`에 접근할 수 있어야 한다.

```
python3 -m sentinel detect                          # 현재 상태 평가 (약 3분). 마지막 줄: SENTINEL_STATUS=QUIET|FIRE|DEGRADED ...
python3 -m sentinel detect --as-of 2026-07-19T23:30 # 과거 시점 기준으로 재현 (월드컵 결승)
python3 -m unittest discover -s tests               # 테스트 (89개)

python3 -m sentinel fetch --cache .cache --days 400 # 재보정: 4개 제품의 이력 내려받기
python3 -m sentinel calibrate --cache .cache        #   config/behaviour.json 갱신 (--notable-per-year, --major-per-year 로 예산 조정)
python3 -m sentinel backtest --cache .cache         #   그 임계값으로 이력 전체 재생

python3 -m sentinel detect --layer connectivity     # 장애 감지 계층 (fetch, calibrate, backtest에도 같은 옵션)
```

## 구성

| 경로 | 내용 |
|---|---|
| `sentinel/ioda.py` | IODA API client (30분 격자, Google 제품 선택) |
| `sentinel/behaviour.py` | 행동 계층: 현지 시각 기대값, 자기 꼬리, 증거 그룹, hold·격리·반복 억제 |
| `sentinel/followup.py` | 후속 갱신 일정(사건 1·3·7일 뒤)과 ledger의 갱신 기록 |
| `sentinel/holiday.py` | 고정 휴일 판정: 이력에만 남길지, 다른 패턴이 섞여 분석할지 |
| `sentinel/catalog.py` | 카탈로그 발견 경로: USGS·GDACS·Wikipedia 읽기, 사건 뒤 트래픽 반응의 조건부 검정 |
| `data/country_names.json` | 나라 이름 → ISO 코드 (카탈로그의 지명 해석용) |
| `sentinel/watch.py` | 행동 계층의 감지 실행, 이벤트 묘사, 임계값 보정, ledger 대조 |
| `config/behaviour.json` | 행동 계층 임계값, 패널, 나라·제품별 꼬리 |
| `data/utc_offsets.json` | 나라별 UTC offset과 전환 시각 (IANA tz database 2026f, `tools/utc_offsets.py`로 생성, 2029년까지). 시스템 tzdata는 늦게 갱신되므로 PyPI `tzdata` 패키지의 최신 zoneinfo로 만든다 |
| `data/population.json` | 국가별 인구 (World Bank 2025) |
| `sentinel/model.py`, `regional.py`, `evt.py`, `pipeline.py` | 연결성 계층 (장애 감지) |
| `config/thresholds.json` | 연결성 계층 임계값 |
| `site/` | 웹 관제 화면: `core.js`(감지기의 JS 이식과 모의 시나리오), `app.js`, `page.html` → `python3 site/build.py`로 `index.html` 생성, `node site/test_core.js`로 시나리오와 관측 상태 경고 검증. 게시 주소: https://claude.ai/artifact/Fx4D6eeqs3MXjeLeQXYFtA |
| `ledger/incidents.jsonl` | 분석했거나 분석 중인 이벤트 (분석 세션이 기록) |
| `reports/` | 이벤트별 분석 보고서와 연간 목록 |

## 예약 작업

예약 작업 두 개와 전용 세션 두 개로 돈다.

```
traffic-sentinel-sensor (예약, 6시간마다)
      │ 깨움
      ▼
sensor 세션 ── detect ── FIRE 또는 후속 갱신 시점일 때만 ──▶ traffic-sentinel-analysis 예약을 "지금+2분"으로 장전
                                                │ 그 시각에 한 번 실행되고 다시 꺼짐
                                                ▼
                                          analyst 세션 ── 분석 ── ledger·reports push
```

| 구성 | 실행 조건 | 하는 일 |
|---|---|---|
| traffic-sentinel-sensor (예약 작업) | 6시간마다 | sensor 세션을 깨운다 |
| traffic-sentinel-sensor (standing) (세션) | 깨워질 때 | [docs/SENSOR_RUNBOOK.md](docs/SENSOR_RUNBOOK.md): `detect` 실행, `FIRE`면 analysis 예약을 장전 |
| traffic-sentinel-analysis (예약 작업) | **자체 시간 조건 없음.** sensor가 장전했을 때 한 번 | analyst 세션을 깨운다 |
| traffic-sentinel-analyst (standing) (세션) | 깨워질 때 | [docs/ANALYSIS_PLAYBOOK.md](docs/ANALYSIS_PLAYBOOK.md): 원인 분석, 보고서와 ledger를 push |
| traffic-sentinel-page-sync (예약 작업) | **자체 시간 조건 없음.** analyst가 분석을 마치고 장전했을 때 한 번 | page-keeper 세션을 깨운다 |
| traffic-sentinel-page-keeper (standing) (세션) | 깨워질 때 | [docs/PAGE_RUNBOOK.md](docs/PAGE_RUNBOOK.md): ledger·보고서에 있고 Page에 없는 이벤트를 [Page](https://claude.ai/artifact/VRMdUr8gA6GpMFLJv959QL)의 이력 표와 분석 기록에 추가 |

- 감지는 표본을 떠야 하므로 sensor는 주기적으로 돌지만, 분석 예약은 임계값 초과라는 사건이 있을 때만 실행 시각을 얻는다.
- `detect`는 최근 36시간 안에 끝난 이벤트까지 보고하므로(연결성 계층은 12시간) sensor 주기는 놓침이 아니라 감지 지연만 좌우한다. 관측이 연달아 실패해도 24시간까지는 다음 성공한 관측이 그 구간을 다시 판정한다(2026-12-17 IODA 오류로 4회 연속 실패한 뒤 도입). 이미 ledger에 있는 이벤트는 다시 올라오지 않는다.
- sensor는 매 관측마다 웹 화면 저장소의 `status/sensor` 문서에 마지막 성공 관측 시각(`last_ok`)과 마지막 시도 결과를 남긴다. 웹 화면은 이를 머리글에 "마지막 성공 관측"으로 띄우고, 성공 없이 7시간이면 지연, 13시간이면 멈춤, 36시간(감지가 되돌아보는 범위)이면 판정 빈 구간으로 경고한다. 예약 자체가 깨워 주지 않아도 시간이 흐르면 경고가 뜬다(2026-12-17 4회 연속 실패가 화면에 보이지 않은 뒤 도입).
- 전용 세션을 쓰는 이유(2026-12-01 drill에서 확인): 예약 작업이 직접 띄운 새 세션, 그리고 예약을 즉시 실행("fire")해서 생기는 새 세션에는 다른 예약을 다루는 도구도 이 repo에 push할 권한도 없다. repo를 연결해 만든 세션에는 둘 다 있고, 예약된 실행은 그 세션으로 전달된다.
- 두 예약의 지시문은 묶인 세션 안에서만 바꿀 수 있다. 그래서 절차는 지시문이 아니라 위 두 문서에 둔다.
- 멈추려면 sensor 예약 작업을 비활성화한다. 전용 세션을 지우거나 보관하면 그 세션을 깨우는 예약도 갈 곳을 잃는다.
- 연습: sensor 세션에 `SENSOR TICK`과 `DRILL as_of=2026-07-19T23:30` 두 줄을 보내면 그 시점의 감지를 재현하고, `FIRE`면 실제처럼 분석 예약을 장전한다. 과거 incident의 분석까지 재현하려면 analyst 세션에 같은 `DRILL` 줄과 sensor가 답한 hand-off를 보낸다. `reports/INC-20260902T1330Z.md`가 (이전 연결성 계층에서) 그렇게 만들어진 보고서다.
