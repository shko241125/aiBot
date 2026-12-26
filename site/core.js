/* Detector core: a line-for-line port of sentinel/behaviour.py, run on a synthetic world.
   Shared by the page (window.SENTINEL) and by the Node test (module.exports). */
const SENTINEL = (() => {
  const DAY = 48, WEEK = 336;
  const REF_WEEKS = 10, REF_USE = 4, REF_NEED = 2;
  const LEVEL_WINDOW = DAY, LEVEL_GUARD = 4, LEVEL_STRIDE = 4, LEVEL_NEED = DAY / 2;
  const TAIL_QUANTILE = 0.99, KAPPA = 3.2;
  const LN_BLACKOUT = Math.log(0.4), STEP = Math.log(1 / 0.6);
  const MASS_STEP = 8, MIN_OFFSETS = 4, HOLD_BINS = DAY;
  const QUARANTINE_BINS = 14 * DAY, REPEAT_SLACK = 3, REPEAT_RATIO = 1.5, MIN_PANEL = 0.8;
  const PRODUCTS = ['search', 'youtube', 'maps', 'gmail'];
  const GROUPS = [['search', 'maps'], ['youtube'], ['gmail']];
  const TH = { breadth: { notable: 4, major: 8 }, country: { notable: 2.5, major: 3.8 } };
  const HISTORY = 6 * WEEK;

  // 24 synthetic countries; offsets in 30-minute bins from UTC (no clock changes in the model)
  const PANEL = [['US', -10], ['MX', -12], ['CO', -10], ['BR', -6], ['AR', -6], ['GB', 0], ['ES', 2], ['DE', 2],
    ['FR', 2], ['NG', 2], ['EG', 4], ['ZA', 4], ['TR', 6], ['SA', 6], ['PK', 10], ['IN', 11], ['BD', 12], ['TH', 14],
    ['ID', 14], ['VN', 14], ['PH', 16], ['JP', 18], ['KR', 18], ['AU', 20]];
  const SHAPE = { search: [14, 1.2, 0.3, 0.85], youtube: [20, 1.5, 0.25, 1.1], maps: [17, 2, 0.15, 0.9], gmail: [11, 2.5, 0.1, 0.45] };
  const NOISE = { search: 0.04, youtube: 0.04, maps: 0.05, gmail: 0.03 };

  const median = (a) => { const s = a.slice().sort((x, y) => x - y), m = s.length >> 1; return s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2; };
  const bounded = (d) => { const r = Math.exp(d); return (r - 1) / Math.max(r, 1); };

  function rand(w) { // mulberry32, state kept in the world so a clone continues the same stream
    w.seed = (w.seed + 0x6D2B79F5) | 0; let t = w.seed;
    t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  }
  const gauss = (w) => Math.sqrt(-2 * Math.log(1 - rand(w))) * Math.cos(2 * Math.PI * rand(w));

  function expected(p, c, t, w) { // the rhythm of one product in one country, in its own local time
    const [peak, k, floor, weekend] = SHAPE[p];
    const local = t + w.off[c], hour = (((local % DAY) + DAY) % DAY) / 2, dow = ((Math.floor(local / DAY) % 7) + 7) % 7;
    const daily = floor + (1 - floor) * Math.pow(0.5 + 0.5 * Math.cos(2 * Math.PI * (hour - peak) / 24), k);
    return w.scale[p][c] * daily * (dow >= 5 ? weekend : 1);
  }
  function effect(w, p, c, t) { // injected changes, as a log factor; a ramp spreads the onset over bins
    let f = 0;
    for (const e of w.effects) {
      if (t < e.start || t >= e.end) continue;
      const g = e.factor(p, c, t); if (!g || g === 1) continue;
      const up = e.ramp ? Math.min(1, (t - e.start + 1) / e.ramp) : 1;
      const down = e.ramp && e.end < Infinity ? Math.min(1, (e.end - t) / e.ramp) : 1;
      f += Math.log(g) * Math.min(up, down);
    }
    return f;
  }
  function grow(w) { // generate one more bin of data for every product and country
    const t = w.n;
    for (const p of PRODUCTS) for (let c = 0; c < w.C; c++)
      w.X[p][c].push(expected(p, c, t, w) * Math.exp(NOISE[p] * gauss(w) + effect(w, p, c, t)));
    w.n++;
  }
  function makeWorld(seed) {
    const w = { seed: seed | 0, C: PANEL.length, codes: PANEL.map((x) => x[0]), off: PANEL.map((x) => x[1]), n: 0, effects: [], scale: {}, X: {} };
    PRODUCTS.forEach((p, k) => { w.scale[p] = w.codes.map((_, c) => 100 * (k + 1) * (1 + c % 5)); w.X[p] = w.codes.map(() => []); });
    return w;
  }

  function isDark(values) { // three products collapsed, or every product that reports (a holiday morning takes only two)
    const vals = Object.values(values).filter((v) => v !== null && v !== undefined);
    const low = vals.filter((v) => v <= LN_BLACKOUT).length;
    return low >= 3 || (low >= 2 && low === vals.length);
  }
  function references(row, soft, hard, t) {
    const clean = [], lit = [];
    for (let k = 1; k <= REF_WEEKS; k++) {
      const i = t - WEEK * k; if (i < 0) break;
      if (hard[i]) continue;
      if (lit.length < REF_USE) lit.push(row[i]);
      if (!soft[i]) { clean.push(row[i]); if (clean.length === REF_USE) break; }
    }
    return [clean.length >= REF_NEED ? median(clean) : null, lit.length >= REF_NEED ? median(lit) : null];
  }
  function logRatios(x, usual, recent) {
    if (!(x > 0)) return [null, null];
    const a = usual > 0 ? Math.log(x / usual) : null, b = recent > 0 ? Math.log(x / recent) : null;
    if (a === null || b === null) { const one = a === null ? b : a; return [one, one]; }
    return [a, Math.abs(a) <= Math.abs(b) ? a : b];
  }
  function agreement(devs, tails) { // second largest evidence group, in own-tail units
    const mags = [];
    for (const group of GROUPS) {
      let best = 0, present = false;
      for (const p of group) {
        const v = devs[p]; if (v === undefined || v === null) continue;
        present = true;
        const q = tails[p]; if (q) { const u = Math.abs(v) / q; if (u >= 1 && u > best) best = u; }
      }
      if (present) mags.push(best);
    }
    if (mags.length < 2) return [0, mags.length];
    mags.sort((x, y) => x - y);
    return [mags[mags.length - 2], mags.length];
  }

  function newState(w, tails) {
    const per = () => w.codes.map(() => []);
    const s = { tails, t: 0, lq: {}, dev: {}, hold: {}, lf: {}, faint: per(), dark: per(), soft: per(), level: per(), groups: per(),
      quar: per(), beh: per(), nov: per(), lastDark: w.codes.map(() => null), breadth: [], peak: [] };
    for (const p of PRODUCTS) { s.lq[p] = per(); s.dev[p] = per(); s.hold[p] = []; s.lf[p] = w.codes.map(() => null); }
    return s;
  }
  function step(w, s) { // judge bin s.t with what was known before it
    const t = s.t, C = w.C, usualGap = {};
    for (const p of PRODUCTS) {
      const ups = [], downs = []; usualGap[p] = [];
      for (let c = 0; c < C; c++) {
        const row = w.X[p][c]; let a = null, b = null;
        if (t >= WEEK) [a, b] = logRatios(row[t], ...references(row, s.soft[c], s.dark[c], t));
        usualGap[p].push(a); s.lq[p][c].push(b);
        const prev = t ? s.lq[p][c][t - 1] : null;
        if (b !== null && prev !== null) { const d = b - prev; if (d >= STEP) ups.push(w.off[c]); else if (d <= -STEP) downs.push(w.off[c]); }
      }
      if (s.hold[p][t] === undefined) s.hold[p][t] = false;
      for (const offs of [ups, downs]) // many countries across time zones in one half hour: a data source being re-based
        if (offs.length >= MASS_STEP && new Set(offs).size >= MIN_OFFSETS) for (let i = t; i < t + HOLD_BINS; i++) s.hold[p][i] = true;
    }
    for (let c = 0; c < C; c++) { const v = {}; for (const p of PRODUCTS) v[p] = s.lq[p][c][t]; s.faint[c].push(isDark(v)); }
    if (t % LEVEL_STRIDE === 0 && t >= LEVEL_WINDOW + LEVEL_GUARD) {
      for (const p of PRODUCTS) for (let c = 0; c < C; c++) {
        const vals = [];
        for (let i = t - LEVEL_WINDOW - LEVEL_GUARD; i < t - LEVEL_GUARD; i++) {
          const v = s.lq[p][c][i];
          if (v !== null && (s.hold[p][i] || !(s.faint[c][i] || s.soft[c][i]))) vals.push(v);
        }
        s.lf[p][c] = vals.length >= LEVEL_NEED ? median(vals) : null;
      }
    }
    let judged = 0, odd = 0, top = 0;
    for (let c = 0; c < C; c++) {
      const here = {}, usual = {};
      for (const p of PRODUCTS) {
        const v = s.lq[p][c][t], f = s.lf[p][c];
        if (v === null || f === null || s.hold[p][t]) { s.dev[p][c].push(null); continue; }
        s.dev[p][c].push(v - f); here[p] = v - f; usual[p] = usualGap[p][c] - f;
      }
      const dark = isDark(here);
      let level = 0, groups = 0, soft = dark;
      if (s.tails) {
        const tc = {}; for (const p of PRODUCTS) tc[p] = s.tails[p][c];
        [level, groups] = agreement(here, tc);
        soft = dark || agreement(usual, tc)[0] > 0;
      }
      s.dark[c].push(dark); s.soft[c].push(soft); s.level[c].push(level); s.groups[c].push(groups);
      if (dark) s.lastDark[c] = t;
      const quar = s.lastDark[c] !== null && t - s.lastDark[c] < QUARANTINE_BINS; // dark, or dark within the last 14 days
      const beh = quar ? 0 : level; let nov = 0;
      if (beh > 0) { // the same clock time yesterday: a regime, not news
        let prior = 0;
        for (let lag = DAY - REPEAT_SLACK; lag <= DAY + REPEAT_SLACK; lag++) if (t >= lag) prior = Math.max(prior, s.beh[c][t - lag]);
        if (beh >= REPEAT_RATIO * prior) nov = beh;
      }
      s.quar[c].push(quar); s.beh[c].push(beh); s.nov[c].push(nov);
      if (groups >= 2 || quar) judged++;
      if (nov > 0) odd++; if (nov > top) top = nov;
    }
    const ok = judged > MIN_PANEL * C;
    s.breadth.push(ok ? odd : null); s.peak.push(ok ? top : null);
    s.t++;
  }
  function ownTail(devs) {
    if (devs.length < 2 * WEEK) return null;
    const m = median(devs), sigma = 1.4826 * median(devs.map((v) => Math.abs(v - m)));
    const a = devs.map(Math.abs).sort((x, y) => x - y), pos = (a.length - 1) * TAIL_QUANTILE, lo = Math.floor(pos), hi = Math.min(lo + 1, a.length - 1);
    return Math.max(a[lo] + (a[hi] - a[lo]) * (pos - lo), KAPPA * sigma);
  }
  function estimateTails(w, s) {
    const out = {};
    for (const p of PRODUCTS) out[p] = w.codes.map((_, c) => ownTail(s.dev[p][c].filter((v, t) => v !== null && !s.soft[c][t])));
    return out;
  }
  function scan(w, tails) { const s = newState(w, tails); while (s.t < w.n) step(w, s); return s; }

  /* A calibrated quiet world: six weeks of history, three scans as in the Python calibration. */
  function baseline(seed) {
    const w = makeWorld(seed);
    while (w.n < HISTORY) grow(w);
    let tails = estimateTails(w, scan(w, null));
    tails = estimateTails(w, scan(w, tails));
    return { w, s: scan(w, tails), start: HISTORY };
  }
  const clone = (sim) => { const effects = sim.w.effects; sim.w.effects = []; const c = structuredClone(sim); sim.w.effects = effects; c.w.effects = effects.slice(); return c; };
  function advance(sim, bins = 1) { for (let i = 0; i < bins; i++) { grow(sim.w); step(sim.w, sim.s); } }

  /* Events: runs of >= 2 bins at or above the notable threshold, merged when closer than 4 h. */
  function runs(series, first, k, persist = 2, merge = 8) {
    const out = []; let a = -1;
    for (let t = first; t <= series.length; t++) {
      const hit = t < series.length && series[t] !== null && series[t] >= k;
      if (hit && a < 0) a = t;
      if (!hit && a >= 0) { if (t - a >= persist) { if (out.length && a - out[out.length - 1].end <= merge) out[out.length - 1].end = t - 1; else out.push({ onset: a, end: t - 1 }); } a = -1; }
    }
    return out;
  }
  function events(sim, upto) {
    const s = sim.s, last = upto === undefined ? s.t : upto, all = [];
    for (const [stat, series] of [['breadth', s.breadth], ['country', s.peak]]) {
      for (const r of runs(series.slice(0, last), sim.start, TH[stat].notable)) {
        let peak = 0; for (let t = r.onset; t <= r.end; t++) peak = Math.max(peak, series[t] || 0);
        all.push({ ...r, stat, peak, tier: peak >= TH[stat].major ? 'major' : 'notable' });
      }
    }
    all.sort((x, y) => x.onset - y.onset);
    const merged = [];
    for (const e of all) {
      const m = merged[merged.length - 1];
      if (m && e.onset - m.end <= 8) { m.end = Math.max(m.end, e.end); m.stats.push(e); if (e.tier === 'major') m.tier = 'major'; }
      else merged.push({ onset: e.onset, end: e.end, tier: e.tier, stats: [e] });
    }
    return merged.map((m) => describe(sim, m));
  }
  const clock = (bins) => { const m = (((bins % DAY) + DAY) % DAY) * 30; return String(Math.floor(m / 60)).padStart(2, '0') + ':' + String(m % 60).padStart(2, '0'); };
  function fingerprint(sim, c, t) { const fp = {}; for (const p of PRODUCTS) { const v = sim.s.dev[p][c][t]; fp[p] = v === null || v === undefined ? null : Math.round(bounded(v) * 100); } return fp; }
  function describe(sim, m) {
    const s = sim.s, w = sim.w, rows = [];
    for (let c = 0; c < w.C; c++) {
      let best = -1; for (let t = m.onset; t <= m.end; t++) if (s.nov[c][t] > 0 && (best < 0 || s.nov[c][t] > s.nov[c][best])) best = t;
      if (best >= 0) rows.push({ code: w.codes[c], c, level: s.nov[c][best], bin: best, local: clock(best + w.off[c]), hour: ((((best + w.off[c]) % DAY) + DAY) % DAY) / 2, fp: fingerprint(sim, c, best) });
    }
    rows.sort((x, y) => y.level - x.level);
    return { ...m, id: 'SIM-D' + Math.floor((m.onset - sim.start) / DAY) + '-' + clock(m.onset).replace(':', ''), countries: rows };
  }

  /* Reading the pattern, as the first step of the analysis playbook does. No ground truth is used. */
  function readPattern(ev) {
    const rows = ev.countries, n = rows.length; if (!n) return { cls: '미확인', why: '판정할 나라가 없음' };
    const sign = (r) => { const v = PRODUCTS.map((p) => r.fp[p]).filter((x) => x !== null && Math.abs(x) >= 10); const up = v.filter((x) => x > 0).length; return up === v.length ? 1 : up === 0 ? -1 : 0; };
    const night = rows.filter((r) => r.hour < 6).length, allUp = rows.filter((r) => sign(r) > 0).length, allDown = rows.filter((r) => sign(r) < 0).length;
    const watching = rows.filter((r) => r.fp.maps !== null && r.fp.maps <= -15 && (r.fp.youtube === null || r.fp.youtube > r.fp.maps + 15)).length;
    if (n >= 4) {
      if (watching + rows.filter((r) => r.hour < 6 && sign(r) > 0).length >= 0.6 * n && watching >= 2)
        return { cls: '사회 이벤트', why: `${n}개국이 같은 시각에 이동·업무는 줄고 시청은 유지: 방송 시청 패턴` };
      if (allUp >= 0.7 * n && night >= 0.5 * n) return { cls: '달력·종교 또는 야간 중계', why: `${n}개국이 현지 새벽에 전 제품 증가: 사람들이 깨어 있음` };
      if (allDown >= 0.7 * n) return { cls: '달력·종교', why: `${n}개국에서 전 제품 감소: 공휴일 패턴` };
      return { cls: '미확인', why: `${n}개국이 서로 다른 방향으로 움직임: 원인이 섞였을 가능성` };
    }
    const r = rows[0];
    if (sign(r) > 0) return { cls: '돌발 사건', why: `${r.code} 한 나라가 현지 ${r.local}에 전 제품 급증: 속보·돌발 패턴` };
    if (sign(r) < 0) return { cls: '인프라 장애', why: `${r.code} 한 나라에서 전 제품 급감: 정전·통신 장애 패턴` };
    return { cls: '미확인', why: `${r.code}의 제품별 방향이 엇갈림` };
  }

  /* Scenarios: what is injected into the synthetic world, and what the detector is expected to do. */
  const pick = (sim, codes) => codes.map((x) => sim.w.codes.indexOf(x));
  const SCENARIOS = {
    quiet: { name: '아무 일 없음', days: 2, inject() {}, expect: '이벤트 0건 (오경보 없음)',
      check: (r) => r.events.length === 0 },
    final: { name: '전세계 결승전 중계', days: 1, expect: 'major 1건, breadth 8개국 이상',
      inject(sim, at) {
        const who = pick(sim, ['US', 'MX', 'CO', 'BR', 'AR', 'GB', 'ES', 'DE', 'FR', 'NG', 'EG', 'ZA', 'TR', 'SA', 'BD', 'ID', 'JP', 'KR']), off = sim.w.off;
        sim.w.effects.push({ start: at, end: at + 7, ramp: 3, factor: (p, c, t) => {
          if (!who.includes(c)) return 1;
          const hour = ((((t + off[c]) % DAY) + DAY) % DAY) / 2;
          return hour >= 7 ? { search: 1, youtube: 1.35, maps: 0.45, gmail: 0.7 }[p] : { search: 1.7, youtube: 1.8, maps: 1.4, gmail: 1.15 }[p];
        } });
      },
      check: (r) => r.events.length === 1 && r.events[0].tier === 'major' && r.events[0].stats.some((x) => x.stat === 'breadth' && x.peak >= 8) },
    breaking: { name: '한 나라의 돌발 속보', days: 1, target: 'CO', expect: 'CO 한 나라, country 통계량 초과 1건',
      inject(sim, at) { const [c0] = pick(sim, ['CO']); sim.w.effects.push({ start: at, end: at + 6, ramp: 2, factor: (p, c) => (c === c0 ? { search: 2.2, youtube: 1.9, maps: 1.6, gmail: 1.45 }[p] : 1) }); },
      check: (r) => r.events.length === 1 && r.events[0].stats.some((x) => x.stat === 'country') && r.events[0].countries[0].code === 'CO' },
    rebase: { name: 'Google 데이터 재조정', days: 2, expect: '이벤트 0건, Search·YouTube hold 작동',
      inject(sim, at) { sim.w.effects.push({ start: at, end: Infinity, ramp: 0, factor: (p) => (p === 'search' || p === 'youtube' ? 2 : 1) }); },
      check: (r) => r.events.length === 0 && r.held.includes('search') && r.held.includes('youtube') },
    single: { name: '한 제품만 급변', days: 1, expect: '이벤트 0건 (증거 그룹 1개뿐)',
      inject(sim, at) { const who = pick(sim, ['GB', 'ES', 'DE', 'FR', 'NG', 'EG']); sim.w.effects.push({ start: at, end: at + 6, ramp: 0, factor: (p, c) => (p === 'maps' && who.includes(c) ? 0.3 : 1) }); },
      check: (r) => r.events.length === 0 && r.held.length === 0 },
    blackout: { name: '전국 차단 (정전·shutdown)', days: 2, target: 'EG', expect: '이벤트 0건, EG는 dark 후 격리',
      inject(sim, at) { const [c0] = pick(sim, ['EG']); sim.w.effects.push({ start: at, end: at + 8, ramp: 0, factor: (p, c) => (c === c0 ? 0.05 : 1) }); },
      check: (r) => r.events.length === 0 && r.dark.includes('EG') && r.quarantined.includes('EG') },
    regime: { name: '사흘 밤 반복 (라마단형)', days: 3, expect: '첫날 밤만 1건, 둘째·셋째 밤은 반복으로 억제',
      inject(sim, at) {
        const who = pick(sim, ['EG', 'TR', 'SA', 'PK', 'BD', 'ID']);
        for (let d = 0; d < 3; d++) sim.w.effects.push({ start: at + d * DAY, end: at + d * DAY + 5, ramp: 2, factor: (p, c) => (who.includes(c) ? { search: 1.7, youtube: 1.75, maps: 1.5, gmail: 1.3 }[p] : 1) });
      },
      check: (r) => r.events.length === 1 && r.events[0].onset < r.at + 12 && r.suppressed >= 8 },
  };
  function summarise(sim, at) {
    const s = sim.s, w = sim.w;
    const held = PRODUCTS.filter((p) => s.hold[p].slice(sim.start, s.t).some(Boolean));
    const dark = w.codes.filter((_, c) => s.dark[c].slice(sim.start).some(Boolean));
    const quarantined = w.codes.filter((_, c) => s.quar[c][s.t - 1]);
    let suppressed = 0; // country-bins that were unusual but judged a repeat of yesterday
    for (let c = 0; c < w.C; c++) for (let t = sim.start; t < s.t; t++) if (s.beh[c][t] > 0 && s.nov[c][t] === 0) suppressed++;
    return { at, events: events(sim), held, dark, quarantined, suppressed };
  }
  function runScenario(base, key) {
    const sim = clone(base), sc = SCENARIOS[key], at = sim.s.t + 4;
    sc.inject(sim, at); advance(sim, sc.days * DAY);
    const r = summarise(sim, at);
    return { key, name: sc.name, expect: sc.expect, pass: !!sc.check(r), ...r };
  }

  /* ---- is the real sensor still observing? ----
     The sensor session writes status/sensor in the site store after every scheduled tick:
     last_ok (as_of of the last QUIET or FIRE, 'YYYY-MM-DDTHH:MMZ'), last_try, last_result, note.
     Observations run every 6 hours and take up to ~10 minutes, so:
       late    the last try failed, or one tick missed or still running late (no success for 7 h)
       stopped two ticks in a row missed               (13 h)
       gap     older than detect's 36 h look-back: the next good tick can no longer re-judge it all */
  const HEALTH = { LATE_H: 7, STOP_H: 13, GAP_H: 36 };
  const parseUtc = (v) => {
    const m = /^(\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2})(?::(\d{2}))?Z$/.exec(String(v || ''));
    return m ? Date.UTC(+m[1], +m[2] - 1, +m[3], +m[4], +m[5], +(m[6] || 0)) : null;
  };
  const span = (h) => (h < 1 ? `${Math.max(0, Math.round(h * 60))}분` : h < 48 ? `${Math.floor(h)}시간 ${Math.floor((h % 1) * 60)}분` : `${Math.floor(h / 24)}일 ${Math.floor(h % 24)}시간`);
  function sensorHealth(doc, nowMs) {
    const ok = parseUtc(doc && doc.last_ok), tried = parseUtc(doc && doc.last_try);
    const failed = tried !== null && (ok === null || tried > ok) ? String(doc.last_result || '실패') : null;
    const failNote = failed ? ` 마지막 시도(${String(doc.last_try).slice(11, 16)} UTC)는 ${failed}${doc.note ? ': ' + String(doc.note).slice(0, 120) : ''}.` : '';
    if (ok === null) return { level: 'unknown', ageH: null, last: null, text: '관측 기록이 아직 없습니다.' + failNote };
    const ageH = Math.max(0, (nowMs - ok) / 3600000), last = String(doc.last_ok);
    const base = { ageH, last, ago: span(ageH) };
    if (ageH >= HEALTH.GAP_H) return { ...base, level: 'gap', text: `관측이 ${span(ageH)}째 멈춰 있습니다. 감지는 36시간까지만 되돌아보므로, 다시 돌아도 그 앞 구간은 판정되지 않습니다(--lookback-hours를 늘려 다시 판정 필요).` + failNote };
    if (ageH >= HEALTH.STOP_H) return { ...base, level: 'stopped', text: `관측이 ${span(ageH)}째 성공하지 못했습니다. 정기 관측이 두 번 이상 연달아 빠졌습니다.` + failNote };
    if (ageH >= HEALTH.LATE_H) return { ...base, level: 'late', text: `마지막 성공 관측이 ${span(ageH)} 전입니다. 정기 관측 한 번이 빠졌거나 늦어지고 있습니다.` + failNote };
    if (failed) return { ...base, level: 'late', text: `마지막 관측 시도가 실패했습니다. 성공한 관측은 ${span(ageH)} 전입니다.` + failNote };
    return { ...base, level: 'ok', text: '' };
  }

  return { DAY, WEEK, PRODUCTS, TH, HISTORY, SCENARIOS, HEALTH, baseline, clone, advance, events, runScenario, readPattern, fingerprint, bounded, clock, parseUtc, sensorHealth };
})();
if (typeof module !== 'undefined') module.exports = SENTINEL;
