# aiBot — 전세계 인터넷 트래픽 sentinel

전세계 인터넷의 네 가지 관측면을 감시하다가, 보정된 임계값을 넘으면 원인 분석 작업을 발화시키는 감지기.

```
IODA API ──▶ sensor (python3 -m sentinel detect)
                │  QUIET / DEGRADED → 종료
                │  FIRE → 분석 작업을 발화 (시간 예약 없음, 호출될 때만 실행)
                ▼
          analysis 세션 ──▶ reports/<INCIDENT_ID>.md, ledger/incidents.jsonl
                ▲                                   │
                └────── sensor가 ledger를 읽어 중복 발화 방지 ◀──┘
```

- **감지 대상**: Google 검색 트래픽 지수(`gtr`), 응답하는 /24(`ping-slash24`), 라우팅되는 /24(`bgp`), telescope source IP(`merit-nt`) — 약 250개국을 합친 전세계 시계열 4개.
- **판정**: 계절성을 제거한 log 잔차의 robust z-score가 신호별 임계값 `k`를 1시간(연속 2 bin) 넘으면 사건.
- **임계값**: 신호당 30일에 1건이라는 오경보 예산에서 역산. `gtr` 5.75, `ping-slash24` 9.5, `bgp` 9.5, `merit-nt` 3.5. 근거는 [docs/METHODOLOGY.md](docs/METHODOLOGY.md).
- **지역 계층**: 전세계 합계에 묻히는 국가 단위 차단을 잡는다. 나라별 임계는 "몇 %"도 "몇 명"도 아닌 `ρ ≥ κ·s + k·a·P^(α−1)`이고, 혼합 비율 α는 데이터에서 잰다. 인구 5천만인 나라는 응답 /24의 63% 손실에서 발화한다. 근거는 [docs/HYBRID_THRESHOLD.md](docs/HYBRID_THRESHOLD.md).
- **분석 절차**: [docs/ANALYSIS_PLAYBOOK.md](docs/ANALYSIS_PLAYBOOK.md).

## 실행

Python 3 표준 라이브러리만 사용한다. `api.ioda.inetintel.cc.gatech.edu`에 접근할 수 있어야 한다.

```
python3 -m sentinel detect                          # 현재 상태 평가 (약 2분). 마지막 줄: SENTINEL_STATUS=QUIET|FIRE|DEGRADED ...
python3 -m sentinel detect --as-of 2026-09-03T08:00 # 과거 시점 기준으로 재현
python3 -m unittest discover -s tests               # 테스트

python3 -m sentinel fetch --cache .cache --days 196 # 재보정: 이력 내려받기 (약 6분)
python3 -m sentinel calibrate --cache .cache        #   config/thresholds.json 갱신 (--regional-period-days 15 로 지역 계층 예산 조정)
python3 -m sentinel backtest --cache .cache         #   그 임계값으로 이력 전체 재생
```

## 구성

| 경로 | 내용 |
|---|---|
| `sentinel/ioda.py` | IODA API client (30분 격자) |
| `sentinel/model.py` | 전세계 시계열, 예측, z-score, common-mode guard, 사건·incident |
| `sentinel/regional.py` | 지역 계층: 국가별 손실, 잡음 스케일링 법칙, 절대·상대 혼합 임계 |
| `sentinel/evt.py` | 임계값 보정 (경험적 return level, GPD) |
| `data/population.json` | 국가별 인구 (World Bank 2025) |
| `sentinel/pipeline.py` | 감지 실행과 ledger 대조 |
| `config/thresholds.json` | 보정된 임계값과 보정 기록 |
| `ledger/incidents.jsonl` | 분석했거나 분석 중인 incident (분석 세션이 기록) |
| `reports/` | incident별 분석 보고서 (분석 세션이 기록) |

## 예약 작업

예약 작업 두 개와 전용 세션 두 개로 돈다.

```
traffic-sentinel-sensor (예약, 6시간마다)
      │ 깨움
      ▼
sensor 세션 ── detect ── FIRE일 때만 ──▶ traffic-sentinel-analysis 예약을 "지금+2분"으로 장전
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

- 감지는 표본을 떠야 하므로 sensor는 주기적으로 돌지만, 분석 예약은 임계값 초과라는 사건이 있을 때만 실행 시각을 얻는다.
- `detect`는 최근 12시간 안에 끝난 incident까지 보고하므로 sensor 주기는 놓침이 아니라 감지 지연만 좌우한다. 주기를 12시간보다 길게 잡으면 `--lookback-hours`도 늘려야 한다.
- 전용 세션을 쓰는 이유(2026-12-01 drill에서 확인): 예약 작업이 직접 띄운 새 세션, 그리고 예약을 즉시 실행("fire")해서 생기는 새 세션에는 다른 예약을 다루는 도구도 이 repo에 push할 권한도 없다. repo를 연결해 만든 세션에는 둘 다 있고, 예약된 실행은 그 세션으로 전달된다.
- 두 예약의 지시문은 묶인 세션 안에서만 바꿀 수 있다. 그래서 절차는 지시문이 아니라 위 두 문서에 둔다.
- 멈추려면 sensor 예약 작업을 비활성화한다. 전용 세션을 지우거나 보관하면 그 세션을 깨우는 예약도 갈 곳을 잃는다.
- 연습: sensor 세션에 `SENSOR TICK`과 `DRILL as_of=2026-09-03T08:00` 두 줄을 보내면 그 시점의 감지를 재현하고, `FIRE`면 실제처럼 분석 예약을 장전한다. 과거 incident의 분석까지 재현하려면 analyst 세션에 같은 `DRILL` 줄과 sensor가 답한 hand-off를 보낸다. `reports/INC-20260902T1330Z.md`가 그렇게 만들어진 보고서다.
