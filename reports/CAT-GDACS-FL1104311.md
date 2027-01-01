# CAT-GDACS-FL1104311 — 파라과이 El Niño 홍수 (río Paraguay 역대 최고 수위)

> 최신 (2027-01-01 기준): 사망 32명(12-30까지의 CECAM 집계, 12-08 폭풍 사망 포함), 피해 51,248가구, 대피 56,000명 이상(CECAM, 12-31 EFE); río Paraguay 수위는 12-31 Asunción 9.39 m로 종전 최고 9.01 m(1983-05-29)를 넘었고 계속 오르는 중이다(DMH). 최종 수치가 아니다.

- 분류: `disaster` / 신뢰도: `high`
- 발견 경로: 자동 감지가 아니라 수동 등록이다. GDACS에는 Green으로 올라 있어 감지기가 거른다(5절).
- 분석 시점: 2026-12-30 19:40Z 경, 2027-01-01 05:50Z 경 수치를 새로 확인
- **다음 확인일은 매번 직접 지정한다.** 시작일이 28일보다 오래돼 자동 재확인이 잡히지 않는다. 갱신할 때 `--check-at`을 함께 쓴다(6절).

## 1. 한 줄 결론

2026년 10월 río Paraná에서 시작된 El Niño 홍수가 11월 말부터 río Paraguay로 이어졌고, 12월에 급격히 커져 전국 비상사태가 됐다. 12-08 밤의 폭풍(EVT-20261209T0200Z)과는 다른 사건이지만, 정부의 사망 집계는 둘을 합쳐 센다.

## 2. 감지 내용

| 항목 | 값 |
|---|---|
| 카탈로그 | GDACS `FL1104311` "Flood in Paraguay", 2026-11-27 ~ 2026-12-20, Green, alertscore 1 (12-30 트래픽 세션이 API로 조회한 값) |
| 같은 홍수의 다른 GDACS 항목 | `FL1104323`, 2026-12-11 ~ 2026-12-16, Green |
| tier | major (수동 지정. 전국 비상사태와 사망 규모로 판단했고 감지기가 매긴 값이 아니다) |
| 크기 | GDACS 홍수 · Green |
| onset | GDACS 시작일 2026-11-27T01:00Z (onset_epoch 1795741200) |
| 관련 국가 | PY |
| 트래픽 | 이번에 판정하지 않음(4절) |

onset은 날짜가 정확히 정해지는 사건이 아니라 GDACS의 시작일을 그대로 쓴 것이다. 유엔 보고서는 앞 단계인 río Paraná 범람의 시작을 10-12로 적는다.

## 3. 판정 근거

**경과**

| 날짜 | 일어난 일 | 출처 |
|---|---|---|
| 10-12 | río Paraná가 Ayolas에서 범람 수위를 넘음. 10-22까지 전국 약 5,000가구 피해(SEN) | [유엔 파라과이, 10-28](https://paraguay.un.org/es/327479-informe-n%C2%BA-1-paraguay-inundaciones-por-la-crecida-de-los-r%C3%ADos-parana-y-paraguay) |
| 11-27 | Asunción시가 대책본부 첫 회의를 열고 강변 가구 이전 준비 | [ABC Color, 12-02](https://www.abc.com.py/nacionales/2026/12/02/soledad-nunez-inicia-traslados-por-el-nino-el-rio-paraguay-alcanzo-425-metros-en-asuncion/) |
| 12-08 | 폭풍. 정부가 30일 비상사태 선포 (EVT-20261209T0200Z) | [Infobae, 12-24](https://www.infobae.com/america/america-latina/2026/12/24/paraguay-decreto-la-catastrofe-climatica-por-las-inundaciones-con-un-balance-de-24-muertos/) |
| 12-23 | 대통령 Pedro Alliana가 Decreto 7387로 전국에 120일 "기후 재난(catástrofe climática)" 선포 | 위 Infobae |
| 12-29 | Alberdi에 적색 경보와 즉시 대피 요청 | [La Nación, 12-30](https://www.lanacion.com.py/pais/2026/12/30/crecida-del-rio-paraguay-no-se-detiene-y-llega-a-933-metros-en-asuncion/) |
| 12-29 밤 | Villa Oliva에서 강물이 방벽을 넘음. 군 지휘관은 마을의 95%가 잠겼다고 말함 | [Infobae/EFE, 12-30](https://www.infobae.com/america/agencias/2026/12/30/inundacion-en-localidad-de-unos-3000-habitantes-agrava-emergencia-por-el-nino-en-paraguay/) |

**río Paraguay 수위 (Asunción)**

| 날짜 | 수위 | 출처 |
|---|---|---|
| 12-01 | 3.96 m | ABC Color, 12-02 |
| 12-23 | 8.82 m | Infobae, 12-24 |
| 12-26 집계 | 9.11 m (종전 최고 9.01 m를 넘음) | [RDN, 12-27](https://www.rdn.com.py/2026/12/27/inundaciones-en-paraguay-dejan-28-muertos-y-mas-de-50-000-evacuados) |
| 12-30 | 9.33 m | [DMH 수위표](https://www.meteorologia.gov.py/nivel-rio/indexconvencional.php) |
| 12-31 | 9.39 m | [Infobae/EFE, 12-31](https://www.infobae.com/america/agencias/2026/12/31/mas-de-56000-personas-han-sido-evacuadas-en-paraguay-por-efectos-del-fenomeno-de-el-nino/) |

DMH 수위표의 12-30 값으로 Alberdi 10.79 m와 Asunción은 이 표의 역대 최고다. Alberdi는 12-31에 10.86 m로 더 올라 위험 기준을 6 cm 넘었다(EFE, 12-31). Concepción은 12-25에 9.70 m로 최고를 찍고 9.26 m로 내려왔다. Pilar는 9.74 m로 1983년의 10.05 m에 못 미친다.

**피해 (CECAM 집계)**

| 집계 | 사망 | 피해 가구 | 대피 |
|---|---|---|---|
| 12-26 | 28 | 45,610 | 50,000명 이상 |
| 12-28 | 31 | 50,534 | 51,000명 이상 |
| 12-29 밤 | 32 | 50,898 (254,490명) | 54,400명 이상, 대피소 379곳 |
| 12-30 | 32 | 51,248 | 56,000명 이상 |

출처: RDN 12-27, Infobae/EFE 12-31, [La Nación, 12-29](https://www.lanacion.com.py/politica/2026/12/29/emergencia-por-inundaciones-golpea-a-50534-familias-y-suma-31-muertes/), [ADN Digital, 12-30](https://www.adndigital.com.py/inundaciones-ya-afectan-a-casi-51-000-familias-y-dejan-32-fallecidos/). 17개 주 가운데 16개 주가 영향을 받았다([El Universo, 12-29](https://www.eluniverso.com/internacional/latinoamerica/929-metros-en-asuncion-1068-en-alberdi-y-31-muertos-por-el-nino-las-cifras-de-la-emergencia-hidrica-en-paraguay-nota/)).

**사망 수를 읽는 법.** EFE는 32명을 "12-08 폭풍과 그 뒤의 비"로 숨진 사람으로 설명한다. EVT-20261209T0200Z의 폭풍 사망 14명이 여기에 들어 있으므로 두 사건의 수를 더하면 안 된다. 14명을 빼면 약 18명이지만, 홍수만 따로 센 발표는 없다(추론).

**전망.** DMH의 Jorge Sánchez는 Asunción 수위가 1월 5일까지 9.50 m에 이를 수 있다고 봤다(El Universo, 12-29). DMH의 Eduardo Mingo는 1월 초부터 비가 잠시 약해진다고 했다([ABC Color, 12-30](https://www.abc.com.py/clima/2026/12/30/anuncian-tormentas-en-neembucu-como-afectaran-a-alberdi-y-villa-oliva-ya-inundadas/)). 기상 당국은 1월 내내 높은 수위가 이어지고 2월에 다시 오를 수 있다고 본다(Infobae, 12-24).

## 4. 남은 불확실성

- **트래픽 영향.** 이 보고서를 쓴 세션은 IODA에 접속하지 못해 Google 트래픽을 보지 않았다. EVT-20261209T0200Z 갱신 4의 조회로는 12-20~12-30 PY의 ping-slash24가 폭풍 전의 약 95~97%, BGP는 거의 같다. 홍수로 전국 통신망이 크게 끊긴 흔적은 없다. PY는 12-23 무렵까지 격리돼 있었다.
- **사망 원인별 구분.** 홍수, 폭풍, 감전을 나눈 공식 집계가 없다.
- **"대피"와 "피해"의 차이.** 200,000명 이상이 "displaced"라고 적은 보도가 있으나, 정부 집계에서 그 규모는 피해 인원이고 대피 인원은 56,000명 이상이다(12-30 집계).
- **유엔 ReliefWeb.** "Paraguay: Floods - Oct 2026"(GLIDE FL-2026-000229-PRY)이라는 항목이 검색에 나오지만 본문은 열지 못했다.

## 5. 감지기에 대한 시사점

- GDACS 홍수 등급은 사망 100명 또는 이재민 80,000명을 넘어야 Orange, 사망 1,000명 또는 이재민 800,000명을 넘어야 Red다([GDACS 설명](https://gdacs.org/Knowledge/models_FL.aspx)). 이 홍수는 아직 Orange에도 미치지 못한다.
- 감지기는 최근 96시간 안에 시작한 사건만 받는다. 이 홍수가 나중에 Red가 되더라도 시작일이 11-27이라 `parse_gdacs`가 버린다(코드로 확인).

## 6. 갱신 방법

```
python3 -m sentinel ledger CAT-GDACS-FL1104311 --revision "<바뀐 수치 (날짜 출처)>" --check-at <다음 확인일>T00:00
```

`--check-at`을 빼면 다음 확인이 비워지고 추적이 조용히 멈춘다. 수위가 내려가고 집계가 1주 동안 그대로면 `--final`로 닫는다.
