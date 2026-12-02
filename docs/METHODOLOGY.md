# 방법론과 임계값 근거

> 이 문서는 **연결성 계층**(장애 감지, `--layer connectivity`)의 방법론이다. 현재 sensor가 쓰는 사회 이벤트 감지는 [BEHAVIOUR.md](BEHAVIOUR.md)를 본다.

이 문서는 감지기가 **무엇을 측정하고**, **어떤 통계량으로 판정하며**, **임계값을 왜 그 값으로 정했는지**를 기록한다.
수치는 모두 `python3 -m sentinel calibrate` / `backtest`로 재현된다(보정 시점 2026-12-01, 이력 2026-05-19 ~ 2026-12-01, 평가 가능 162일).

## 1. 감지 방법론 조사

"전세계 인터넷 트래픽"을 직접 재는 공개 계측기는 없다. 실무에서는 서로 독립인 여러 관측면(plane)을 함께 본다.

| 출처 | 신호 | baseline | 판정 규칙 |
|---|---|---|---|
| IODA (Georgia Tech) | BGP 가시 /24, active probing(Trinocular 계열), network telescope, Google Transparency Report | 직전 구간 median (GTR은 SARIMA 예측) | 현재값/기준값이 BGP `< 0.99`, probing `< 0.8`, telescope `< 0.25`, GTR `< 0.8` |
| Cloudflare Radar | 자사 트래픽(HTTP, NetFlows, DNS 등), 15분 bin | 최근 28일 중 직전 24시간과 가장 닮은 6일의 median | relative change가 4개 bin 연속 α 미만(sustained) 또는 마지막 bin이 β 미만(point), 추가로 신호 진폭(P95−P5)의 10% 이상. 종료 판정은 4시간 무이상 |
| 통계 일반 | — | median / MAD | modified z-score `0.6745·(x−median)/MAD`의 절댓값 3.5 초과를 outlier 후보로 (Iglewicz & Hoaglin) |

IODA의 수치는 API의 alert 레코드(`condition` 필드)에서, Cloudflare의 규칙은 블로그 원문에서 직접 확인했다.

두 운영 시스템의 공통 원칙은 세 가지다.

1. baseline과 scale은 **median 기반**으로 잡는다(과거 장애가 기준을 오염시키지 않도록).
2. 단일 bin이 아니라 **지속성**을 요구한다.
3. 한 신호의 이상은 "미확인"이고, **다른 신호로 교차 확인**되어야 사건으로 본다. Cloudflare는 "낮은 false positive가 높은 true positive보다 중요하다"고 명시한다.

한계도 공통이다. 두 시스템 모두 국가·AS 단위이고 하락만 본다. 임계값은 고정 비율(경험값)이며 오경보율과의 관계는 공개되어 있지 않다. 이 프로젝트는 같은 원칙을 전세계 합계에 적용하고, 임계값을 **오경보 예산에서 역산**한다.

## 2. 감지 통계량

모든 신호는 IODA API에서 국가 단위(약 250개)로 받아 30분 격자에 올린다(서버 측 bin 평균).

### 2.1 전세계 시계열

| 신호 | 관측면 | 전세계 값 `X(t)` | 판정 방향 |
|---|---|---|---|
| `gtr` | traffic (Google 검색 트래픽) | 가중 지수 `Σ W_c·x_c(t)/m_c` | 양방향 |
| `ping-slash24` | data (응답하는 /24) | 합 `Σ x_c(t)` | 하락 |
| `bgp` | control (라우팅되는 /24) | 합 | 하락 |
| `merit-nt` | telescope (darknet에 도달한 source IP) | 합 | 하락 |

- **GTR만 지수인 이유.** GTR 원값은 국가별 스케일이 임의여서(알바니아·마다가스카르가 미국보다 크게 나온다) 더할 수 없다. 그래서 국가별 median `m_c`로 정규화한 뒤 규모 가중치 `W_c`(그 나라의 응답 /24 수)로 합친다.
- **정밀도 가중.** `W_c`에 `min(1, (s̃/s_c)²)`를 곱한다. `s_c`는 그 나라 주간 log-ratio의 robust scale, `s̃`는 가중 중앙값이다. inverse-variance weighting은 잡음 있는 추정치를 합칠 때 분산을 최소화하는 표준 방법이고, 상한 1은 조용한 나라가 가중치를 더 받지 않게 한다. 이 보정 전에는 GTR 사건 5건 중 4건에서 Google이 차단된 중국(s=0.122, 전형값 0.045)이 편차의 53–98%를 차지했다. 보정 후 GTR σ는 1.70% → 1.22%.
- **결측 처리.** panel은 가용률 99% 이상 국가로 고정하고, 한 bin에서 보고한 국가의 가중치 합이 99% 미만이면 그 bin은 `None`이다. `None`은 0이 아니다 — IODA는 2026-11-26 ~ 11-30에 전 신호가 2.5 ~ 3.5일(신호별) 끊겼고, 이를 0으로 읽으면 "전세계 트래픽 소멸"이 된다.
- **방향.** 연결성 신호 3종은 IODA·Cloudflare와 같이 하락만 본다(telescope의 급증은 실제 연결성 변화가 아닌 경우가 많다: 크기 상위 급증 4건 중 3건은 증가분의 98–99%가 US 한 나라였다). 트래픽 신호는 급증도 사건이다.

### 2.2 예측과 잔차

`y(t) = ln X(t)`로 두고

```
L(t)  = median{ y(u) : t−26h ≤ u < t−2h }                  최근 24시간 level (guard 2시간)
ŷ(t)  = L(t) + median_{k=1..4} [ y(t−k주) − L(t−k주) ]      요일·시각별 계절 offset
r(t)  = y(t) − ŷ(t)
σ̂     = 1.4826 · MAD{ r(u) : 직전 28일 }                    하루 단위로 갱신
z(t)  = ( r(t) − median r ) / σ̂
```

- level과 계절 offset을 분리한 이유: 주간 median만 쓰면 추세·계단 변화가 2주간 편향으로 남는다(BGP에서 `P(|z|>3.5)` 10%). 분리하면 lag-48 자기상관이 0.89 → 0.00이 된다.
- 28일은 Cloudflare와 같은 선택이다(주간 패턴을 4번 본다). 4개 중 3개 이상 있어야 예측한다.
- `L(t)`는 48 bin 중 44개 이상 있을 때만 정의한다. 공백 직후의 부분 일주기는 median을 편향시켜 가짜 사건(테스트에서 z=−15)을 만든다.
- 1.4826 = 1/Φ⁻¹(0.75)은 MAD를 정규분포의 σ와 일치시키는 상수다.

### 2.3 사건 규칙

- **지속성**: 같은 방향으로 `|z| ≥ k`인 bin이 **연속 2개**(1시간)여야 사건이다. 자료 지연이 이미 0.5–2.5시간이라 추가 지연 30분의 비용은 작다.
- **병합**: 4시간(8 bin) 이내의 run은 한 사건, 신호가 달라도 4시간 이내면 한 **incident**다(Cloudflare의 종료 기준 4시간).
- **settled bin**: 각 신호의 가장 최신 bin은 평가하지 않는다(집계가 덜 끝났을 수 있다).
- **common-mode guard** (연결성 신호): 사건 후보 bin에서 국가별 log 변화의 가중 중앙값이 전세계 변화의 절반 이상이면 측정 artifact로 보고 제외한다. 실제 장애는 소수 국가에 집중되어 "전형적인 나라"는 그대로지만, prober·collector·telescope 쪽 문제는 모든 나라를 같은 비율로 깎는다. 이력에서 ping의 최대 편차 5건(−6% ~ −92%)이 모두 이 경우였다(87–100%의 국가가 동시 하락). GTR에는 적용하지 않는다 — 전세계 동시 변화가 바로 찾는 대상이다.

## 3. 임계값

### 3.1 왜 교과서 값(3σ, 3.5)을 쓸 수 없는가

정규·독립 가정에서 `|z|>3.5`의 확률은 0.047%다. 실측은 다음과 같다.

| 신호 | 실측 초과 비율 (판정 방향) | 정규 이론 | 배율 |
|---|---|---|---|
| `bgp` | 4.67% | 0.023% | 약 200배 |
| `ping-slash24` | 2.73% | 0.023% | 약 120배 |
| `gtr` | 1.26% | 0.047% | 약 27배 |
| `merit-nt` | 1.01% | 0.023% | 약 43배 |

잔차는 꼬리가 두껍고(첨도 8 ~ 3,600) 자기상관이 강하다(lag-1 0.5 ~ 0.96). 가드 없이 "robust z ≥ 3.5, 단일 bin" 규칙을 쓰면 이력에서 신호별 합계로 30일당 21.6건이 발화한다.

### 3.2 설계 기준: 오경보 예산

임계값은 통계적 공정 관리의 표준 기준인 **in-control ARL**(평균 발화 간격)에서 역산한다.

- 발화 한 번의 비용은 분석 세션 1회, 놓친 사건의 비용은 그보다 크다. 그러나 발화가 잦으면 분석 결과가 읽히지 않는다.
- 예산: **신호당 30일에 1건** → 4개 신호 합계 30일에 4건 이하.
- 이는 신호당 ARL₀ = 30일 × 48 = 1,440 bin, 시스템 전체 ARL₀ ≈ 360 bin이다. Shewhart 3σ 관리도의 관례적 운영점(ARL₀ = 1/0.0027 ≈ 370 표본)과 같은 자리다. 즉 "3σ"가 약속하는 오경보율을, 그 가정이 깨진 데이터에서 실측으로 맞춘 것이다.

### 3.3 추정: return level

`N_s(k)`를 임계값 `k`에서 2.3절 규칙으로 센 (병합된) 사건 수, `D`를 평가 일수라 하면

```
k_emp = min{ k : N_s(k) ≤ D / T },   T = 30일
```

이력이 짧아(예산상 약 5.4건) 경험적 추정이 거칠기 때문에 극단값 이론으로 교차 확인한다. Pickands–Balkema–de Haan 정리에 따라 높은 문턱 `u`를 넘는 초과분은 일반화 Pareto 분포(GPD)를 따르고, 사건 강도의 `T`일 return level은

```
z_T = u + (σ/ξ) · [ (λ_u·T)^ξ − 1 ]        λ_u = u 초과 사건의 일일 발생률
```

이다. `(ξ, σ)`는 probability-weighted moments(Hosking & Wallis)로 추정한다. 여기서 사건 강도는 "그 사건이 여전히 검출되는 최대 임계값", 즉 가장 좋은 연속 2 bin 중 약한 쪽의 `|z|`다.

최종값은 보수적으로 `k = max(k_emp, z_T, 3.5)`를 0.25 단위로 올림한다.

### 3.4 결과

| 신호 | `k_emp` | GPD `z_T` (ξ) | **채택 `k`** | σ̂ (중앙값) | 검출 가능한 최소 변화 `e^(±kσ̂)−1` |
|---|---|---|---|---|---|
| `gtr` | 5.58 | 5.35 (0.45) | **5.75** | 1.22% | −6.8% / +7.3% |
| `ping-slash24` | 9.5 | 8.52 (0.68) | **9.5** | 0.079% | −0.75% |
| `bgp` | 7.5 | 9.32 (0.59) | **9.5** | 0.0062% | −0.059% |
| `merit-nt` | 3.38 | (사건 부족) | **3.5** | 4.68% | −15.1% |

규모 감각: `bgp` −0.059%는 /24 약 7천 개, `ping` −0.75%는 응답 /24 약 2만 4천 개다. 이란 전체가 BGP의 약 0.34%, ping의 약 0.37%이므로, 이란 규모의 전면 차단은 BGP로는 잡히고 ping 단독으로는 잡히지 않는다.

### 3.5 검증

- **In-sample backtest** (162일, 전세계 계층만): incident 17건 = **30일당 3.1건**. 신호별 사건은 ping 5, gtr 5, bgp 3, merit 5건. 교차 확인된 incident 1건(2026-07-07, ping −2.5% 와 gtr −13.8%).
- **Out-of-sample** (전반 68일로 보정 → 후반 93일 평가): 16건 = 30일당 5.2건. 설계값 4보다 높지만 기대 12.4건 대비 Poisson 오차 범위다(`P(X≥16) ≈ 0.19`). 전반부만으로는 ping·gtr·bgp의 `k`가 모두 6.5로 나왔다 — 이력이 짧으면 드문 큰 사건을 못 봐서 임계값이 달라진다.
- **단위 테스트**: 계절성 제거, onset 검출, 단일 bin 무시, 결측 무발화, common-mode 판정, GPD 추정 복원 등 20건.

### 3.6 한계와 재보정

- 표본이 작다. 관측 17건 기준 전체 발화율의 95% 구간은 30일당 1.8 ~ 5.0건이고, 신호별로는 사건이 3 ~ 5건뿐이라 `k`의 불확실성이 크다. ledger가 쌓이면 재보정한다.
- 이 30일 return level은 "드문 정도"의 기준이지 "중요한 정도"의 기준이 아니다. 중요도 판단은 분석 단계의 몫이다.
- 12시간을 넘는 사건은 `L(t)`가 따라가므로 지속 시간이 과소 추정되고, 회복 시 반대 방향 편차가 생길 수 있다(4시간 병합으로 일부 흡수).
- GTR은 Google 검색 트래픽이라 Google 자체 장애와 인터넷 장애가 구분되지 않는다. 구분은 다른 관측면과의 교차 확인으로 한다.
- 모든 신호가 IODA 한 곳에서 온다. IODA가 멈추면 감지기는 `DEGRADED`를 보고하고 발화하지 않는다.
- 재보정: `python3 -m sentinel fetch --cache <dir>` → `calibrate --cache <dir>` → `backtest --cache <dir>`. 분석 결과 false positive가 예산을 넘거나 놓친 사건이 확인되면 수행한다.

## 4. 지역 계층 (절대·상대 혼합 임계값)

위의 전세계 합계 통계량은 넓고 얕은 변화만 본다. 한 나라가 통째로 꺼져도 전세계 합계에서는 0.0x%여서 보이지 않는다(이라크 전체가 응답 /24의 0.028%).
그래서 사용자 쪽 두 관측면(`ping-slash24`, `gtr`)에는 국가별 손실을 인구 규모에 맞춘 임계로 판정하는 지역 계층을 더했다. 식의 도출, 기존 규칙과의 비교, 한계는 [HYBRID_THRESHOLD.md](HYBRID_THRESHOLD.md)에 있다.

| 관측면 | `k` (30일에 1건) | 스케일링 법칙 `σ = a·P^α` | 인구 1천만 / 5천만 / 3억에 필요한 손실 |
|---|---|---|---|
| `ping-slash24` | 110.5 | a=0.215, α=0.792 | 87% / 63% / 45% |
| `gtr` | 8.5 | a=0.131, α=0.953 | 75% / 71% / 67% |

지역 계층을 포함한 backtest는 incident 22건, 30일당 4.1건이다(전세계 계층만일 때 17건, 3.1건).

## 출처

이번 작업에서 원문을 직접 확인한 것:

- Cloudflare, "Gone offline: how Cloudflare Radar detects Internet outages" (2023-09-26) — https://blog.cloudflare.com/detecting-internet-outages/
- IODA HTTP API v2 명세와 alert 레코드 — https://api.ioda.inetintel.cc.gatech.edu/v2/
- Claude Code 예약 작업 문서(API trigger, cron 최소 간격) — https://code.claude.com/docs/en/routines

검색 결과 요약으로 확인한 것:

- NIST/SEMATECH e-Handbook, "Detection of Outliers" (Iglewicz & Hoaglin의 modified z-score, 3.5) — https://itl.nist.gov/div898/handbook/eda/section3/eda35h.htm
- APNIC Blog, "IODA: Internet Outage Detection and Analysis" (2024-09-11) — https://blog.apnic.net/2024/09/11/ioda-internet-outage-detection-and-analysis/

원문을 이번에 열람하지 못한 표준 문헌(서지 정보는 기억에 의존):

- Pickands, "Statistical inference using extreme order statistics", Annals of Statistics, 1975
- Hosking & Wallis, "Parameter and quantile estimation for the generalized Pareto distribution", Technometrics, 1987
- Siffer et al., "Anomaly detection in streams with extreme value theory", KDD 2017
- Quan, Heidemann & Pradkin, "Trinocular: understanding Internet reliability through adaptive probing", SIGCOMM 2013
