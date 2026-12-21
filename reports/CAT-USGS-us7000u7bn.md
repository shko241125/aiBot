# CAT-USGS-us7000u7bn — 튀르키예 동부 Van주 Muradiye 인근 M5.8 지진

> 최신 (2026-12-21 기준): 사망 0명, 부상 5명(Uluşar, 12-20 보도), Uluşar에서 36개 독립 구획 손상(중파 4·경파 32, 환경도시부 장관 Murat Kurum, 12-20 보도)·축사 붕괴, AFAD 여진 205회(최대 M3.6, 12-20 보도), 피해 조사 진행 중이며, TR 트래픽은 발생 후 12시간 동안 평상 범위 안이었다(`none`).

- 분류: `disaster` / 신뢰도: `high`
- 재현 조건: `python3 -m sentinel detect` (live, 기본 36시간 lookback, 최초 감지 as_of 2026-12-20T01:06Z, 재확인 as_of 2026-12-20T01:11Z)
- 분석 시점: 2026-12-20 01:10Z~01:30Z 경
- 트래픽 판정: **보류(pending)** — 두 번째 `detect`에서도 `too-early`

## 1. 한 줄 결론

2026-12-20(일) 00:36 TRT(2026-12-19T21:36:22Z), 튀르키예(TR) 동부 Van주 Muradiye 인근(Van호 북동쪽, Erciş 동남동 34 km, Çaldıran 남서쪽 약 30 km)에서 규모 5.8(USGS Mww, 깊이 10 km; AFAD Mw 5.7, 깊이 10.16 km)의 얕은 지진이 일어났다. 2026-12-20 새벽 보도 기준 사망자는 없고 부상자 보고도 찾지 못했으며, Muradiye 관내 Uluşar 마을 Zincirli 부락(mezra)의 일부 주택이 부분 붕괴했고 다른 건물에는 작은 균열이 보고되었다. AFAD는 M4.0 미만 여진 39회와 신고 27건을 집계했다. Erciş 주민 일부는 밤을 밖에서 모닥불을 피워 보냈다. 이란 측 피해·체감 보도는 찾지 못했다. USGS·AFAD·Van 주지사 발표가 장소·시각에서 일치하여 신뢰도는 high다. TR 트래픽 판정은 아직 정착된 bin이 부족해 보류 상태다.

## 2. 감지 내용

| 항목 | 값 |
|---|---|
| 출처 | USGS, https://earthquake.usgs.gov/earthquakes/eventpage/us7000u7bn |
| 제목 | "M 5.8 - 34 km ESE of Erciş, Turkey" |
| 진원 | 2026-12-19T21:36:22Z (2026-12-20 00:36 TRT, UTC+3), 38.91N 43.7259E, 깊이 10 km |
| 규모 | Mww 5.8, status reviewed, sig 653, tsunami 0 |
| PAGER | yellow (사망 yellow, 경제 손실 yellow). 사망 확률 분포: 0명 약 14%, 1~10명 약 43%, 10~100명 약 35%, 100~1,000명 약 7%. 코멘트: "피해는 국지적일 것, 지역 단위 대응 필요 수준. 취약 건물은 adobe·비보강 벽돌조가 주류. 산사태 등 2차 피해 가능" |
| 진동 | ShakeMap 최대 MMI 7.96(약 VIII). DYFI 8건(CDI 4.1) |
| PAGER 노출 인구 | TR: MMI VIII 약 6,100명, VII 약 38,000명, VI 약 36,400명, V 약 308,000명, IV 약 123만 명. 이란(IR): MMI IV 약 46만 명, III 약 4.2만 명(V 이상 사실상 0). 아제르바이잔(AZ, Nakhchivan)·아르메니아(AM): MMI III~IV 각 1만 명 안팎 |
| 주요 도시 MMI(PAGER) | Çaldıran(인구 약 6.3만) 5.4, Erciş(약 9.3만) 5.0, Van(약 35만) 4.3, 이란 Seyah Cheshmeh 4.2, Doğubayazıt 3.9, 이란 Salmas 3.7 |
| tier | notable |
| onset / until | 2026-12-19T21:36Z (onset_epoch 1797716182) / until_epoch 1797759382 |
| country | TR |
| traffic | `too-early` ("not enough settled bins after the event yet") — 01:06Z와 01:11Z 두 번 모두 |

USGS 자료(event detail GeoJSON, PAGER losspager 버전 1797723680605, ShakeMap 버전 1797723579986; 2026-12-20 01:12Z 조회)에서 직접 확인했다. 같은 시간대 반경 100 km에서 USGS 목록에 있는 지진은 이 본진 하나뿐이었다(USGS는 이 지역 소규모 여진을 목록에 다 싣지 않는다).

**진앙 위치(좌표 근사 계산).** Erciş 약 34 km, Çaldıran 약 30 km, Van 시내 약 55 km. 이란 국경까지는 대략 45~55 km다(추정). 1976년 Çaldıran–Muradiye 지진(M7.0), 2011년 Van 지진(M7.1)과 같은 지역이다.

**트래픽 결과: 보류.** 재확인 `detect`(as_of 2026-12-20T01:11Z)에서 4개 제품의 마지막 bin은 2026-12-19T23:30Z(lag 1시간)였다. onset 뒤 약 2시간 분량만 있어 판정 기준에 못 미친다(`too-early`). 재확인 run의 `fire`는 비어 있었고(이 이벤트는 claim 후 `known`으로 이동), `recent.country` 최근값은 1.41→1.01로 country 임계값 notable 2.5 아래였다. 다만 이 값은 특정 국가를 지목하지 않으므로 TR 판정을 대신하지 않는다. TR의 트래픽 반응은 다음 분석 또는 revisit에서 확인해야 한다.

## 3. 판정 근거

웹 검색 발췌문 기준이다. 튀르키예 뉴스 사이트(milliyet.com.tr, wanhaber.com, aksiyon.com.tr, bolgegazetesivan.com)는 이 세션에서 직접 열 수 없어 검색 엔진 요약에 의존했다(4절 참조). 모든 보도는 2026-12-20 새벽(TRT) 것이다.

- **AFAD 진원·규모:** 2026-12-20 00:36:21 TRT, Van주 Muradiye, 규모 5.7, 깊이 10.16 km. Van, Ağrı, Iğdır, Hakkâri, Bitlis에서 체감.
  ([Habertürk](https://www.haberturk.com/gundem/son-dakika-van-da-57-buyuklugunde-deprem-3936351), [Hürriyet](https://www.hurriyet.com.tr/gundem/live-son-dakika-vanda-5-7-buyuklugunde-deprem-43420351), [Milliyet](https://www.milliyet.com.tr/gundem/live-son-dakika-afad-duyurdu-vanda-5-7-buyuklugunde-deprem-7725205))
- **여진·신고:** 내무장관 Mustafa Çiftçi의 초기 발표는 여진 26회·신고 27건, 이후 AFAD 발표는 M4.0 미만 여진 39회·신고 27건이다. 장관은 M4.5~4.7 정도의 여진이 올 수 있다고 했다.
  ([sondakika.com, AFAD 39 artçı](https://sondakika.com/guncel/haber-afad-van-muradiye-deki-5-7-lik-depremde-39-artci-20543008), [haber61, 2026-12-20](https://www.haber61.net/gundem/van-da-5-7-buyuklugunde-deprem-sonrasi-afad-dan-aciklama-39-artci-yasandi/653222), [amidahaber](https://amidahaber.com/van/vanda-deprem-bakan-ve-validen-ikinci-aciklama-241795h))
- **인명·건물 피해(Van 주지사 Ozan Balcı):** 첫 발표는 "지금까지 보고된 부정적 상황 없음". 두 번째 발표에서 "Uluşar 마을 Zincirli 부락의 일부 주택에 부분 붕괴(kısmi göçük)가 있다", "다행히 사망자는 없다"고 했다. 다른 건물에는 작은 균열이 있다고 전해졌다. AFAD·경찰·헌병·보건·UMKE·소방이 현장 수색 중이다. 부상자 수는 찾은 보도에 없었다.
  ([haberler.com](https://www.haberler.com/3-sayfa/van-valisi-balci-muradiye-deki-depremde-kismi-20543037-haberi/), [sondakika.com](https://www.sondakika.com/3-sayfa/haber-van-muradiye-de-5-7-buyuklugunde-deprem-meydana-20543038/), [Serbestiyet "Ciddi bir hasar yok"](https://serbestiyet.com/featured/van-muradiyede-57-buyuklugunde-deprem-meydana-geldi-ciddi-bir-hasar-yok-256086/), [karshakimiyet](https://www.karshakimiyet.com/vali-balcidan-muradiye-depremi-aciklamasi-can-kaybi-yok-127833h.htm))
- **주민 대피:** Erciş 주민들이 밤을 밖에서 모닥불·난로 곁에서 보냈고, 초기 정보로 일부 주택이 손상되었다고 보도되었다. 천막·대피소 설치나 이재민 수 발표는 찾지 못했다.
  ([karsmanset](https://www.karsmanset.com/haber/erciste-vatandaslar-geceyi-ates-basinda-geciriyor-1853581.htm), [aksiyon](https://www.aksiyon.com.tr/ercis-te-deprem-sonrasi-geceyi-ates-basinda-gecirdiler-416924))
- **국외 체감:** 이란 서아제르바이잔주(Khoy, Salmas, Maku 등)에서 체감했다거나 피해가 났다는 이 지진 관련 보도는 찾지 못했다(페르시아어 검색 결과는 2020년 Qotur–Khoy 지진 등 과거 사건뿐). PAGER는 이란 쪽 약 46만 명이 MMI IV(가벼운 진동)를 겪었다고 추정하므로, 체감은 있었을 가능성이 높으나 피해 가능성은 낮다(추론). 이라크 쿠르디스탄 Duhok에서 체감했다는 아랍어 보도가 있다([vetogate](https://vetogate.com/5794928)). 사우디 Sabq도 Muradiye 지진을 보도했다([sabq](https://sabq.org/article/6WzZFN7)).
- **시각 대조:** USGS 21:36:22Z = 00:36 TRT. AFAD 00:36:21과 일치. 장소도 USGS 좌표(Erciş 동남동 34 km)와 AFAD Muradiye가 일치한다.
- **혼동 주의:** 검색 결과에 2026-08-19 Van 지진(M5.8, 사망 2명이라는 banxnetwork 기사)과 2020-02-23 Qotur 지진(튀르키예 사망 9명)이 섞여 나왔다. 이 보고서의 수치에는 쓰지 않았다.

**동일 사건 다른 id:** ledger에 이 지진을 가리키는 다른 id(USGS·GDACS·Wikipedia)는 없다(2026-12-20 01:10Z 확인). 따라서 `duplicate`가 아니다.

**분류.** 사건 자체가 피해(주택 부분 붕괴)를 낸 지진이므로 `disaster`다. 트래픽 판정 여부와 무관하다(playbook 3b-4).

## 4. 남은 불확실성

- **트래픽 판정 보류:** onset 후 약 2시간 분량만 정착되어 TR 반응을 판정하지 못했다. 다음 `detect` 또는 revisit(1·3·7일)에서 확인해야 한다. 판정이 나와도 국가 단위 조용한 12시간 구간 중 약 1/20은 우연히 반응을 보이므로 약한 증거로 다뤄야 한다. 진앙 주변 인구(MMI VI 이상 약 8만 명)가 TR 전체에 비해 작고 한밤중 사건이라, 국가 단위 반응은 작을 것으로 예상한다(추론).
- **초기 수치:** 사망 0명, 부상자 수 미확인, 부분 붕괴 주택 수 미확인, 여진 39회(AFAD, 2026-12-20 새벽)는 모두 첫 몇 시간의 수치다. 날이 밝은 뒤 피해 조사로 손상 건물 수와 부상자가 늘 수 있다. PAGER는 사망 1명 이상 확률을 약 86%로 보았으나 현재까지 사망 보고는 없다.
- **출처 접근:** 튀르키예 언론 원문(milliyet, wanhaber, aksiyon, bolgegazetesivan)은 이 세션 네트워크에서 차단되어 검색 요약으로만 확인했다. AFAD 공식 사이트(deprem.afad.gov.tr)도 허용 호스트가 아니다.
- **Kandilli 수치:** 한 페르시아어 요약은 Kandilli 관측소가 깊이 약 5 km, 진앙 진도 VII로 발표했다고 전했으나 원문으로 확인하지 못했다.
- **VolcanoDiscovery의 "M5.3 near Erciş":** 별도 지진인지 같은 지진의 다른 기관 추정치인지 확인하지 못했다.
- **이란 측:** 체감·피해 보도를 찾지 못했을 뿐, 없다고 확인한 것은 아니다.

## 갱신 이력

### 갱신 1 (2026-12-21)

1일 차 재확인(detect as_of 2026-12-21T01:06Z). 튀르키예 언론 원문(haberler.com, turkgun.com, memurlar.net, bianet.org)은 이 세션 network 허용 범위 밖이라 열지 못했다(DNS 실패). 아래 수치는 모두 검색 발췌문 기준이고, 출처는 모두 2026-12-20 00:36 TRT Van주 Muradiye 규모 5.7(AFAD) 지진을 다룬 기사다. 기사 일자는 검색 결과상 2026-12-20이며, 개별 게시 시각은 확인하지 못했다. 수치는 대부분 정부(내무부·환경도시부·주지사) 발표를 전한 것이다.

**트래픽 결과(보류 → `none`)**

같은 id의 `known` 항목에서 `traffic`은 `{"status": "none", "hours_checked": 12.0, "two_group_level": 0.0, "products": {}}`이다. 발생 후 12시간(2026-12-19T21:36Z~12-20T09:36Z) 동안 TR의 Google 제품 트래픽은 어느 것도 이 나라 평소 범위를 벗어나지 않았다. 한밤중 지진이고 진동이 큰 지역 인구(PAGER MMI VI 이상 약 8만 명)가 TR 전체에 비해 작아, 원 보고서 4절의 예상과 맞는다(추론). 트래픽이 움직이지 않았다는 것은 분류(`disaster`)와 무관하다.

**바뀐 수치**

- 부상: 보고 없음 → 5명(Muradiye Uluşar 마을, 병원 이송, 상태 양호로 보도; [kisadalga, 2026-12-20](https://kisadalga.net/haber/gundem/vanin-muradiye-ilcesinde-57-buyuklugunde-deprem-5-kisi-yaralandi-142423), [saraymedya "Uluşar'da evler ve ahırlar yıkıldı, 5 kişi yaralandı", 2026-12-20](https://saraymedya.com/haber/ulusar-da-evler-ve-ahirlar-yikildi-5-kisi-yaralandi_336572), [yorumla, 2026-12-20](https://www.yorumla.net/gundem/van-muradiye-de-5-7-buyuklugundeki-depremde-5-yarali-ve-205-artci/144290)). 그중 2명 퇴원, 1명 중상이라는 요약도 있었으나 출처 기사를 특정하지 못했다(미확인). 사망은 여전히 0명(내무장관 Mustafa Çiftçi·주지사 Ozan Balcı).
- 건물 피해: "Zincirli 부락 일부 주택 부분 붕괴" → 환경도시부 장관 Murat Kurum 발표로 가장 피해가 큰 Uluşar(Ulaşar) 마을에서 독립 구획(bağımsız bölüm) 36곳 손상: 중파(ağır hasarlı) 4곳(그중 주거 1), 경파(az hasarlı) 32곳(그중 주거 22). 조사가 계속되어 수치가 바뀔 수 있다고 했다([memurlar.net "4 bağımsız bölüm ağır hasarlı", 2026-12-20](https://www.memurlar.net/haber/1187779/van-muradiye-depreminde-son-durum-5-yarali-2-evde-hasar.html), [ajans344, 2026-12-20](https://www.ajans344.com/gundem/bakan-kurum-van-muradiye-depreminin-ardindan-hasar-tespitini-acikladi/413971), [ensonhaber, 2026-12-20](https://www.ensonhaber.com/murat-kurum-duyurdu-vanda-hasar-tespit-calismalari-suruyor-h1592866)). 지역 발표로는 Zincirli에서 주택 2채 부분 손상, 축사 1동 전파([Milli Gazete, 2026-12-20](https://www.milligazete.com.tr/van-depremi-son-durum-muradiyede-yikim-oldu-mu-kac-kisi-yaralandi-kac-ev-hasar-gordu-ve-artci-deprem-sayisi-kac)). 신고는 27건 → 113건(같은 출처).
- 독립 출처의 다른 주장: 관선 공동시장(kayyum 대상 지자체의 공동시장)이 Korsot 마을에서 3가구가 무너졌고 5명 부상 중 1명 중상이라고 말했다는 보도가 있다([bianet, 2026-12-20](https://bianet.org/haber/vanin-muradiye-ilcesinde-5-7-buyuklugunde-deprem-326481)). Topuz 동네 붕괴 보도도 있다. 정부 발표로 확인되지 않았다(미확인).
- 여진: AFAD 39회(M4.0 미만) → 205회, 최대 M3.6([yorumla, 2026-12-20](https://www.yorumla.net/gundem/van-muradiye-de-5-7-lik-deprem-sonrasi-205-artci-sarsinti-yasandi/144306)). Hürriyet 라이브 페이지 제목은 "300회 가까운 여진"이다([Hürriyet, 2026-12-20](https://www.hurriyet.com.tr/gundem/live-son-dakika-vanda-5-7-buyuklugunde-deprem-43420351)). 집계 시각이 달라 보인다. USGS 목록에는 반경 100 km 안 M2.5 이상 여진이 없다(2026-12-21 01:2xZ 조회; USGS의 이 지역 M4 미만 누락과 맞다).
- 대피·대응: 피해 가구는 공공 게스트하우스·교사 숙소(öğretmenevi)에 수용되었다고 보도되었다. 보도된 천막은 축사가 무너진 가구의 가축용 천막 축사이며, 사람용 천막·이재민 수 발표는 찾지 못했다([haberler.com "Vali Balcı ... mahalle ve mezraları gezdi", 2026-12-20](https://www.haberler.com/guncel/van-valisi-ozan-balci-muradiye-de-depremden-20544869-haberi/), [turkgun, 2026-12-20](https://www.turkgun.com/gundem/muradiyede-deprem-sonrasi-calismalar-suruyor-vali-balcidan-bolgeye-ziyaret/428011)). 현장 인력 428명·차량 117대(memurlar.net, 2026-12-20). Muradiye 군청(kaymakamlık)은 군 전체 학교를 12-21~12-22 이틀 휴교한다고 했다는 보도와, 12-20 시점에 공식 결정이 없었다는 Milli Gazete 보도가 엇갈린다([Yeni Şafak](https://www.yenisafak.com/vanda-yarin-okullar-tatil-mi-21-aralik-pazartesi-van-ve-muradiyede-okullar-tatil-edildi-mi-resmi-aciklama-var-mi-h-4884427), [Milli Gazete](https://www.milligazete.com.tr/21-aralik-vanda-okullar-tatil-mi-muradiye-depreminde-son-durum-ne), 모두 2026-12-20).
- 이란: 페르시아어·영어 검색에서 이 지진의 이란 측 체감·피해 보도를 여전히 찾지 못했다(검색 결과는 2020년 Qotur–Khoy, 2023년 Khoy 지진뿐).

**원 보고서 사실의 정정·보완**

- 2절 DYFI "8건": USGS 응답이 14건으로 늘었다(2026-12-21 조회, PAGER yellow 유지). 원 보고서 시점의 값으로는 맞다.
- 4절의 Kandilli 수치: Kandilli는 규모를 5.8로 발표했다는 보도가 있다(kisadalga 등 검색 요약, 2026-12-20). 깊이 5 km·진도 VII는 여전히 확인하지 못했다.
- 그 밖에 발생 시각(00:36 TRT/21:36Z), AFAD 규모 5.7·깊이 10.16 km, USGS Mww 5.8, 진앙 Muradiye에서 오류를 찾지 못했다.

**남은 미확인**: 최종 피해 집계(조사 진행 중), 부상자 퇴원·중상 여부, Korsot·Topuz 붕괴 주장, 이재민·천막 수, 이란 측 영향.
