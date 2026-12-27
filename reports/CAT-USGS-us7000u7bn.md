# CAT-USGS-us7000u7bn — 튀르키예 동부 Van주 Muradiye 인근 M5.8 지진

> 최신 (2026-12-27 기준): 사망 0명, 부상 5명 중 4명 퇴원·1명 치료 중(Van 주지사 Ozan Balcı, 12-22~23경 보도), 12-20 규모 5.7·12-21 규모 5.4(AFAD) 두 지진 뒤 피해 조사(hasar tespit)가 아직 진행 중이며 Muradiye에서 약 1만 2천 동·독립 구획 15,644곳을 조사해 1,170동·독립 구획 1,308곳이 중파 또는 붕괴로 판정되었고(Van 주지사 Balcı, 12-26 AA 보도; 12-24 Kurum 장관 발표는 독립 구획 813곳 중파·41곳 붕괴), 숙박 시설 수용 1,100~1,300명대·생활 컨테이너 700동 중 약 200동 설치(AFAD·현지 보도, 12-25~26), AFAD 여진 약 700회(12-25 보도), Muradiye 휴교는 2027-01-01까지 연장(군청, 12-26)되었고, TR 트래픽은 본진 후 12시간 동안 평상 범위 안이었다(`none`).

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

### 갱신 2 (2026-12-23)

3일 차 재확인(detect as_of 2026-12-23T01:06Z, `QUIET`). 튀르키예 언론 원문(nefes.com.tr, 24saatgazetesi.com, diken.com.tr, ahaber.com.tr, dunya.com, aa.com.tr)은 이 세션 network 허용 범위 밖이라 열지 못했다(DNS 실패). 아래 수치는 USGS를 빼면 모두 검색 발췌문 기준이며, 출처는 모두 Van주 Muradiye 지진(2026-12-20 00:36 TRT 규모 5.7, 2026-12-21 15:40 TRT 규모 5.4)을 다룬 기사다. 날짜는 URL·검색 결과에 나온 기사 일자이고, 개별 게시 시각은 확인하지 못했다.

**새 사건: 12-21 규모 5.4 두 번째 지진**

- USGS: `us7000u7lg`, mb 5.3, 2026-12-21T12:40:37Z(15:40 TRT), 38.866N 43.6766E, 깊이 10 km, "32 km ESE of Erciş, Turkey", status reviewed, PAGER 없음(2026-12-23 01:2xZ 조회). 본진에서 남서쪽 약 6 km(좌표 근사 계산). USGS 목록의 반경 100 km, 2026-12-19~12-23 지진은 본진과 이 지진 둘뿐이다.
- AFAD: 12-21 15:40:36 TRT, Muradiye, Mw 5.4, 깊이 13.73 km. Van·Ağrı·Iğdır·Hakkâri·Bitlis에서 체감. 같은 날 18:10 Ml 3.9 지진도 기록([AA "Van'da 5,4 büyüklüğünde deprem", 2026-12-21](https://www.aa.com.tr/tr/gundem/vanda-5-4-buyuklugunde-deprem/4166037), [adalet.tv AFAD 5.4](https://adalet.tv/haber/afad-deprem-dairesi-vanin-muradiye-ilcesinde-54-buyuklugunde-deprem-64691), [adalet.tv 3.9](https://adalet.tv/haber/afad-vanin-muradiye-ilcesinde-39-buyuklugunde-deprem-meydana-geldi-64704), [A Haber, 2026-12-21](https://www.ahaber.com.tr/gundem/2026/12/21/van-ve-cevre-illerde-hissedilen-deprem)). 한 매체(turkiyeajansi)는 시각을 15:10:35로 적었으나 USGS 12:40:37Z와 맞지 않아 오기로 본다.
- 내무장관 Mustafa Çiftçi: 두 번째 지진 뒤 112 신고 166건, 모두 처리했고 수색·구조가 필요한 상황은 없으며 사망 없음(검색 요약, 2026-12-21 보도). 이 지진의 새 부상자 수는 찾지 못했다.
- 이 지진은 ledger와 detect16의 `known`에 별도 id로 없다(USGS PAGER·sig 조건 미달로 보임, 추론). 이 보고서의 후속 사건으로 함께 다룬다.

**바뀐 수치**

- 건물 피해: Uluşar 독립 구획 36곳 손상(중파 4·경파 32, 12-20) → 두 지진 뒤 Muradiye에서 독립 구획 **7곳 붕괴**(그중 흙벽돌 마을 주택 2), **103곳 중파**(그중 흙벽돌 주택 24), 피해 조사 계속(환경도시부 장관 Murat Kurum; [ensonhaber "103 bağımsız bölümün ağır hasarlı olduğunu tespit ettik"](https://www.ensonhaber.com/murat-kurum-103-bagimsiz-bolumun-agir-hasarli-oldugunu-tespit-ettik-h1593207), [Gazete Van](https://www.gazetevan.com/haber/van/212508/bakan-murat-kurum-acikladi-vanda-7-bagimsiz-bolum-yikildi-103u-agir-hasarli), [İşçi Haber](https://www.iscihaber.net/gundem/bakan-kurum-vandaki-depremlerin-bilancosunu-acikladi-103-bagimsiz-bolum-agir-hasarli/292459), 모두 2026-12-21 보도). 경파 수는 이 발표 요약에 없다. 별도로 AFAD 발표를 전한 Van Haber는 "주택 46채 중파, 축사 25곳 안팎 중파, 70개 팀 조사, 며칠 안에 완료 목표, 가축 23마리 폐사"라고 했다([vanhaber.tr "AFAD, Muradiye'deki son durumu ve deprem bilançosunu açıkladı"](https://www.vanhaber.tr/afad-muradiyedeki-son-durumu-ve-deprem-bilancosunu-acikladi), 날짜 미확인). **피해 조사(hasar tespit) 완료 발표는 찾지 못했다.**
- 부상: 5명 유지(사망 0). 12-20 보건장관 Kemal Memişoğlu가 2명 퇴원이라고 했고([Milli Gazete, 2026-12-20](https://www.milligazete.com.tr/van-muradiye-depreminde-hangi-evler-hasar-gordu-ulusar-ve-zincirlide-son-durum-yarali-sayisi-kac)), AFAD 발표는 "5명 중 3명 치료 계속"([DHA "5 kişi yaralandı, 248 artçı"](https://www.dha.com.tr/gundem/afad-vandaki-depremde-5-kisi-yaralandi-248-artci-sarsinti-kaydedildi-3004246), 2026-12-20 추정), Van Haber 인용 AFAD 발표는 "2명 병원 치료 중"(날짜 미확인)이다. 12-23 현재 입원자 수는 확정하지 못했다. 갱신 1의 "1명 중상" 요약은 여전히 출처 미확인.
- 여진: 205회(최대 M3.6) → AFAD 234회, 이어 248회(본진 뒤, 신고 310→343건, 인력 813명·차량 192대; [haberler.com "234 artçı ... 310 ihbar"](https://www.haberler.com/yerel/afad-van-muradiye-de-234-artci-kaydettigini-310-20546184-haberi/), [DHA](https://www.dha.com.tr/gundem/afad-vandaki-depremde-5-kisi-yaralandi-248-artci-sarsinti-kaydedildi-3004246), 2026-12-20 보도). **최대 여진은 이제 12-21 규모 5.4(AFAD)/mb 5.3(USGS)이다.** 12-21 지진 이후의 AFAD 누적 여진 수는 찾지 못했다.
- 대피: 갱신 1의 "사람용 천막·이재민 수 발표 없음" → AFAD가 피해 주민 **558명**에게 거처를 제공했고, 생활 컨테이너 24동을 1차로 보내고 천막 52동·담요 1,150장을 배포했다([Bursa Hayat "AFAD'dan Van Muradiye depremi sonrası son durum"](https://www.bursahayat.com.tr/gundem/afad-dan-van-muradiye-depremi-sonrasi-son-durum-aciklamasi-784871), 날짜 미확인, 두 번째 지진 이전 발표로 보임). 12-22 보도로는 AFAD 컨테이너를 지정 구역에 설치하고 전기(VEDAŞ)·상수(VASKİ)를 연결 중이며, Uluşar·Zincirli에 천막 축사, 보건 천막, 급식이 운영되고, 일부 주민은 차 안이나 체육관에서 밤을 보냈다([yuksekovahaber](https://www.yuksekovahaber.com.tr/haber/muradiyede-deprem-sonrasi-seferberlik-konteynerler-kuruluyor-cadir-ahir-ve-319013.htm), [saraymedya](https://www.saraymedya.com/haber/muradiye-de-depremzedeler-icin-konteyner-ve-cadir-ahir_337111/), 2026-12-22). 일부는 Erciş·Van의 공공 게스트하우스·호텔에 수용되었다(Van Haber, 날짜 미확인). 컨테이너·천막에 있는 사람 수는 발표를 찾지 못했다.
- 휴교: Muradiye 12-21~22(엇갈림) → 군청(kaymakamlık)이 군 전체 학교 휴교를 **12-25(금)까지** 연장, Erciş는 12-22 하루 휴교([Cumhuriyet "Muradiye'de okullar hafta sonuna kadar tatil edildi"](https://www.cumhuriyet.com.tr/turkiye/pes-pese-depremlerin-ardindan-muradiye-de-okullar-hafta-sonuna-kadar-tatil-edildi-2566953), [Takvim, 2026-12-21](https://www.takvim.com.tr/guncel/2026/12/21/vanin-muradiye-ilcesinde-deprem-tatili-uzatildi-okullar-25-aralik-cuma-gunu-de-kapali), [TGRT](https://tgrthaber.com/gundem/vanda-egitime-deprem-arasi-muradiyede-hafta-boyunca-okullar-tatil-3378427)). 12-20 첫 휴교 결정은 Muradiye 군청 발표로 확인되어 갱신 1의 엇갈림은 해소되었다([timeturk](https://www.timeturk.com/van-muradiyede-okullar-21-22-aralikta-tatil-edildi), 2026-12-20).
- 야당(DEM Parti) 주장과 공식 발표: DEM Parti는 첫 현장 확인으로 Göktepe 동네 약 3가구 붕괴·5명 부상을 주장했고([bolgegazetesivan](https://www.bolgegazetesivan.com/dem-partiden-deprem-sonrasi-ilk-aciklama-3-ev-yikildi-5-yarali-var)), bianet은 지역 소식통을 인용해 7개 구역 붕괴, Zincirli 주택 11채 중 3채·축사 5동 붕괴를 보도했다([bianet, 2026-12-20](https://bianet.org/haber/vanin-muradiye-ilcesinde-5-7-buyuklugunde-deprem-326481)). 이후 DEM Parti는 투명한 피해 조사를 요구했고([habererk](https://www.habererk.com/haber/dem-parti-den-van-depreminde-seffaf-hasar-tespiti-cagrisi_367569/)), DEM Parti Van 의원 Zülküf Uçar는 대피 문제가 사흘 뒤에도 해결되지 않았다고 비판했다([Van Ekspres](https://www.vanekspres.com.tr/dem-partiden-muradiye-tepkisi-halk-neden-sokakta), 날짜 미확인). 정부 쪽은 이 주장을 개별적으로 확인하거나 부인한 발표를 찾지 못했다. 다만 Kurum 장관의 "7곳 붕괴"(12-21)는 두 번째 지진 이후 수치이고 마을별 내역이 없어, 야당의 마을별 붕괴 주장과 대응시킬 수 없다(미확인).
- 이란: 페르시아어·영어 검색에서 이 두 지진의 이란 측 체감·피해 보도를 여전히 찾지 못했다. 공식 체감 지역 발표는 튀르키예 5개 주뿐이다.
- USGS 본진: DYFI 14건 → 15건, PAGER yellow 유지(losspager 갱신 2026-12-20T21:41Z), sig 653 → 661(2026-12-23 조회).

**원 보고서 사실의 정정**

- 갱신 1의 "Kandilli는 규모를 5.8로 발표했다는 보도"는 틀렸다. Kandilli 관측소 목록은 00:36:20, Kösk Köyü–Muradiye(Van), **규모 5.6**, 깊이 5 km, 38.9155N 43.7252E다([Diken "AFAD'a göre 5,7 Kandilli'ye göre 5,6"](https://www.diken.com.tr/vanda-deprem-afada-gore-57-kandilliye-gore-56-buyuklugunde/), 2026-12-20). 이로써 원 보고서 4절의 "Kandilli 깊이 약 5 km"는 확인되었고, "진앙 진도 VII"는 여전히 미확인이다.
- 원 보고서 4절의 VolcanoDiscovery "M5.3 near Erciş"는 원 분석 시점(12-20 01:30Z)에 나온 것이라 12-21 지진일 수 없다. 본진의 다른 기관 추정치일 가능성이 높으나(추론) 확인하지 못했다.
- 그 밖에 발생 시각(00:36 TRT/21:36Z), AFAD 규모 5.7·깊이 10.16 km, USGS Mww 5.8, 진앙 Muradiye, Uluşar 수치에서 오류를 찾지 못했다.

**남은 미확인**: 피해 조사 최종 집계(경파 수 포함), 12-23 현재 입원자 수, 12-21 지진 부상자, 12-21 이후 누적 여진 수, 컨테이너·천막 거주 인원, DEM Parti 마을별 붕괴 주장의 공식 확인, 이란 측 영향.

### 갱신 3 (2026-12-27)

7일 차 재확인(detect as_of 2026-12-27T01:06Z, `QUIET`, `fire` 없음). 튀르키예 언론 원문(sondakika.com, vanhaber.tr, ahaber.com.tr)은 이 세션 network 허용 범위 밖이라 열지 못했다(DNS 실패). 아래 수치는 USGS를 빼면 모두 검색 발췌문 기준이며, 출처는 모두 Van주 Muradiye 지진(2026-12-20 00:36 TRT 규모 5.7, 2026-12-21 15:40 TRT 규모 5.4, AFAD)을 다룬 기사다. 날짜는 URL·검색 결과에 나온 기사 일자이고, 개별 게시 시각은 확인하지 못했다. 집계 단위가 기관마다 달라(건물 bina와 독립 구획 bağımsız bölüm, Muradiye와 Van주 전체) 서로 더하거나 직접 비교하지 않는다.

**바뀐 수치(공식 발표)**

- 건물 피해: 독립 구획 7곳 붕괴·103곳 중파(12-21 Kurum 장관) →
  - 12-24 환경도시부 장관 Murat Kurum: 독립 구획 6,724곳 조사, **813곳 중파**(그중 주거 283), **41곳 붕괴**(그중 흙벽돌 마을 주택 4, 나머지는 축사·창고·건초 창고 등)([TRT Haber "41 bağımsız bölümün yıkıldığını tespit ettik"](https://www.trthaber.com/haber/gundem/bakan-kurum-vanda-41-bagimsiz-bolumun-yikildigini-tespit-ettik-967763.html), [Takvim, 2026-12-24](https://www.takvim.com.tr/guncel/2026/12/24/van-muradiye-depreminde-813-agir-hasarli-41-yikik-bolum), [A Haber, 2026-12-24](https://www.ahaber.com.tr/gundem/2026/12/24/van-muradiyede-813-bagimsiz-bolum-agir-hasarli), [Posta](https://www.posta.com.tr/gundem/vandaki-depremlerin-ardindan-bilanco-aciklandi-813-agir-hasarli-41-yikik-3079889)).
  - 12-25 AFAD 정보 노트 보도: Muradiye에서 9,236동(독립 구획 11,962곳) 조사, **937동 중파, 39동 붕괴**, 6동 보통 피해(orta hasar)([sondakika "937 bina ağır hasarlı, 39 bina yıkık"](https://www.sondakika.com/cevre/haber-van-muradiye-de-deprem-sonrasi-937-bina-agir-20563043/), [A Haber "982 binada ağır hasar ve yıkım", 2026-12-26](https://www.ahaber.com.tr/gundem/2026/12/26/van-muradiyede-deprem-bilancosu-982-binada-agir-hasar-ve-yikim); 982 = 937+39+6로 보임, 추론). Van Haber가 전한 AFAD 보고서는 붕괴 39·중파 929·보통 6·경파 3,056·무피해 3,522동이다([vanhaber.tr "974 binada ağır hasar ve yıkık"](https://www.vanhaber.tr/afaddan-van-muradiye-deprem-raporu-974-binada-agir-hasar-ve-yikik-tespiti), 날짜 미확인, 조사 시점이 다른 집계로 보임). 같은 시기 Van 주 전체 집계로 중파 1,107·붕괴 40·보통 6동이라는 보도도 있다(haberet, 날짜 미확인; Muradiye 수치와 별개).
  - Van 주지사 Ozan Balcı는 그 전에 "주거·사업장 약 400, 축사 약 400, 모두 약 800개 구조물 중파"라고 했다([haberler.com](https://www.haberler.com/guncel/muradiye-depremlerinde-800-yapi-agir-hasar-gordu-20562070-haberi/), 12-25경 추정).
  - 최신: 주지사 Balcı·Van 광역시 발표로 약 1만 2천 동, 독립 구획 15,644곳 조사, **1,170동·독립 구획 1,308곳 중파 또는 붕괴**, 104개 팀 208명이 조사 계속([AA "1308 bağımsız bölümün ağır hasarlı ve yıkık olduğu belirlendi"](https://www.aa.com.tr/tr/gundem/vanda-depremlerin-ardindan-1308-bagimsiz-bolumun-agir-hasarli-ve-yikik-oldugu-belirlendi/4171956), [Habertürk](https://www.haberturk.com/ekonomi/van-da-1308-bagimsiz-bolumun-agir-hasarli-ve-yikik-oldugu-belirlendi-3938058), [sondakika "1170 bina ağır hasarlı veya yıkık"](https://www.sondakika.com/guncel/haber-1170-bina-agir-hasarli-veya-yikik-tespit-edildi-20564881/), 2026-12-26 보도). 중파와 붕괴를 나눈 수치와 경파 수는 이 발표 요약에 없다. **피해 조사 완료 발표는 없다.**
- 부상: 5명(2~3명 치료 중으로 엇갈림) → **5명 중 4명 퇴원, 1명 치료 계속, 며칠 안 퇴원 예상**(주지사 Balcı; [haberler.com "5 yaralıdan 4'ü taburcu edildi"](https://www.haberler.com/guncel/van-muradiye-deki-depremlerde-can-kaybi-yok-5-20554873-haberi/), 12-22~23경 추정, 날짜 미확인). 생후 23일 영아가 입원 치료 뒤 퇴원했다는 보도도 있다([CNN Türk](https://www.cnnturk.com/yerel-haberler/van/vandaki-depremde-yaralanan-23-gunluk-bebek-taburcu-edildi-3510114)). 사망 0명 유지. 12-21 지진의 별도 부상자 수는 여전히 찾지 못했다. 갱신 1의 "1명 중상" 요약은 여전히 출처 미확인.
- 대피·거처: AFAD 558명 거처 제공(12-21 이전) → AFAD **732명 임시 거처 제공**, 인력 1,601명·차량 584대, 담요 2,530장, Van 주 긴급구호 계정에 1천만 리라(TL) 송금([Milliyet "1601 personel sahada, 732 vatandaşa geçici barınma"](https://www.milliyet.com.tr/gundem/afad-vanda-1601-personel-sahada-732-vatandasa-gecici-barinma-saglandi-7728308), 12-23 보도). 12-25~26 보도로는 숙박 시설(교사 숙소·게스트하우스·호텔)에 **1,148명**(그중 아동 483명) 또는 **11개 시설에 1,331명**이 머문다(검색 요약, A Haber·bolgegazetesivan 등, 집계 시각이 달라 보임, 미확인).
- 컨테이너: 생활 컨테이너 24동 1차 발송 → AFAD 205동 발송(12-23, [TRT Haber](https://www.trthaber.com/haber/turkiye/afad-van-muradiyeye-205-yasam-konteyneri-sevk-edildi-967680.html)); Muradiye 군 중심 7개 동네(mahalle)에 각 150동 규모 **컨테이너 촌(konteyner kent) 7곳** 설치 결정, 시골 동네에는 붕괴·중파 가구에 개별 컨테이너([Habertürk "7 konteyner kent kurulacak"](https://www.haberturk.com/gundem/van-in-muradiye-ilcesinde-7-konteyner-kent-kurulacak-3937323), 12-23~24경). 12-25~26 보도로 목표 **700동 중 약 200동 설치**(시골 155·중심 45), 240동 현장 대기, 220동 발송 중([bolgegazetesivan "700 konteynerlik çalışma"](https://www.bolgegazetesivan.com/vanda-depremzedeler-icin-700-konteynerlik-calisma), [saraymedya](https://www.saraymedya.com/haber/muradiye-de-700-konteyner-icin-kurulum-suruyor_338436/)). 축사 천막 301동(중심 82·시골 219) 배포. 중파·붕괴 주택 거주자 257명에게 642만 5천 TL 현금 지원, AFAD 3천만 TL·가족사회서비스부 1천만 TL 배정(A Haber, 2026-12-26 검색 요약). 컨테이너에 실제 입주한 인원 수는 찾지 못했다. 주민 일부는 차 안에서 자며 컨테이너를 기다린다고 호소했다([Cumhuriyet "Bir konteyner istiyoruz, soğuktan öleceğiz"](https://www.cumhuriyet.com.tr/turkiye/muradiye-de-depremzedelerden-yetkililere-cagri-bir-konteyner-istiyoruz-soguktan-olecegiz-2568192), [İşçi Haber](https://www.iscihaber.net/gundem/van-muradiyede-depremzedeler-neden-araclarda-uyuyor-ve-konteyner-bekliyorlar/293367)).
- 여진: AFAD 248회(12-20) → 12-23 공유 기준 517회, **AFAD 12-25 정보 노트 기준 약 700회**(검색 요약, 원문 미확인). 최대 여진은 여전히 12-21 규모 5.4(AFAD)/mb 5.3(USGS). USGS 목록의 반경 100 km, 2026-12-19~12-27 지진은 본진(us7000u7bn)과 us7000u7lg 둘뿐이다(2026-12-27 01:2xZ 조회).
- 휴교: Muradiye 12-25까지 → 군청(kaymakamlık)이 **2026-12-28(월)~2027-01-01(금)** 까지 휴교 연장, 새 결정이 없으면 01-04 수업 재개 예정([Karar "Muradiye'de 28 Aralık okullar tatil mi?"](https://www.karar.com/guncel-haberler/deprem-sonrasi-muradiyede-28-aralik-okullar-tatil-mi-van-muradiyede-2092820), [Yeni Ankara](https://www.yeniankara.com.tr/guncel/vanda-deprem-sonrasi-yeni-karar-kimler-4-gun-idari-izinli-sayilacak-195238), 2026-12-26 군청 공지 보도).
- 야당 주장: DEM Parti의 마을별(Göktepe 등) 붕괴 주장과 bianet의 Zincirli·Korsot 붕괴 보도를 정부가 개별적으로 확인하거나 부인한 발표는 여전히 찾지 못했다. 다만 공식 집계가 1,170동 중파·붕괴로 크게 늘어, 초기 "큰 피해 없음"(주지사 첫 발표)보다 야당·현지 보도 쪽 규모에 가까워졌다(추론). 주지사 Balcı는 "중파는 대부분 옛 방식으로 지은 축사"라고 했다(검색 요약, 날짜 미확인).
- 이란: 페르시아어·영어 검색에서 이 두 지진의 이란 측 체감·피해 보도를 여전히 찾지 못했다(검색 결과는 2011 Van, 2020 Qotur–Khoy, 2023 Khoy 지진뿐).
- USGS 본진: DYFI 15건 → 16건, sig 661 → 662, PAGER yellow 유지(2026-12-27 조회).

**원 보고서 사실의 재확인**

발생 시각(00:36 TRT/21:36Z), AFAD 규모 5.7·깊이 10.16 km, USGS Mww 5.8, Kandilli 5.6(갱신 2 정정), 두 번째 지진 시각(12:40:37Z/15:40 TRT)·규모, 진앙 Muradiye, 사망 0명에서 새 오류를 찾지 못했다.

**남은 미확인**: 피해 조사 최종 집계(중파·붕괴 분리, 경파 수), 남은 입원자 1명의 퇴원 여부, 12-21 지진 부상자, 컨테이너 입주 인원·숙박 시설 수용 인원(1,148 vs 1,331), AFAD 여진 700회 원문, DEM Parti 마을별 붕괴 주장의 공식 확인, 이란 측 영향.
