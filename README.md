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
- **분석 절차**: [docs/ANALYSIS_PLAYBOOK.md](docs/ANALYSIS_PLAYBOOK.md).

## 실행

Python 3 표준 라이브러리만 사용한다. `api.ioda.inetintel.cc.gatech.edu`에 접근할 수 있어야 한다.

```
python3 -m sentinel detect                          # 현재 상태 평가 (약 2분). 마지막 줄: SENTINEL_STATUS=QUIET|FIRE|DEGRADED ...
python3 -m sentinel detect --as-of 2026-09-03T08:00 # 과거 시점 기준으로 재현
python3 -m unittest discover -s tests               # 테스트

python3 -m sentinel fetch --cache .cache --days 196 # 재보정: 이력 내려받기 (약 6분)
python3 -m sentinel calibrate --cache .cache        #   config/thresholds.json 갱신
python3 -m sentinel backtest --cache .cache         #   그 임계값으로 이력 전체 재생
```

## 구성

| 경로 | 내용 |
|---|---|
| `sentinel/ioda.py` | IODA API client (30분 격자) |
| `sentinel/model.py` | 전세계 시계열, 예측, z-score, common-mode guard, 사건·incident |
| `sentinel/evt.py` | 임계값 보정 (경험적 return level, GPD) |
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
sensor 세션 ── detect ── FIRE일 때만 ──▶ traffic-sentinel-analysis (예약, 시간 조건 없음)
                                                │ 깨움
                                                ▼
                                          analyst 세션 ── 분석 ── ledger·reports push
```

| 구성 | 실행 조건 | 하는 일 |
|---|---|---|
| traffic-sentinel-sensor (예약 작업) | 6시간마다 | sensor 세션을 깨운다 |
| traffic-sentinel-sensor (standing) (세션) | 깨워질 때 | `detect` 실행, `FIRE`면 analysis 작업을 발화 |
| traffic-sentinel-analysis (예약 작업) | **시간 예약 없음.** 발화 호출이 있을 때만 | analyst 세션을 깨우고 hand-off를 전달 |
| traffic-sentinel-analyst (standing) (세션) | 깨워질 때 | playbook에 따라 원인 분석, 보고서와 ledger를 push |

- 감지는 표본을 떠야 하므로 sensor는 주기적으로 돌지만, 분석은 임계값 초과라는 사건에만 반응한다.
- `detect`는 최근 12시간 안에 끝난 incident까지 보고하므로 sensor 주기는 놓침이 아니라 감지 지연만 좌우한다. 주기를 12시간보다 길게 잡으면 `--lookback-hours`도 늘려야 한다.
- 매번 새 세션을 띄우지 않고 전용 세션을 깨우는 이유: 예약 작업이 띄운 새 세션에는 다른 예약 작업을 발화시키는 도구도, 이 repo에 push할 권한도 없다(2026-12-01 drill에서 확인). `create_session`으로 repo를 연결해 만든 세션에는 둘 다 있다.
- 멈추려면 sensor 예약 작업을 비활성화한다. 전용 세션을 지우거나 보관하면 그 세션을 깨우는 예약도 갈 곳을 잃는다.
- 연습: sensor 세션에 `DRILL as_of=2026-09-03T08:00` 같은 줄을 보내면 그 시점을 재현해 사슬 전체를 돌린다. `reports/INC-20260902T1330Z.md`가 그렇게 만들어진 보고서다.
