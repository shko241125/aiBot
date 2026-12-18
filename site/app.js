(() => {
  const S = SENTINEL, $ = (id) => document.getElementById(id);
  const el = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text !== undefined) e.textContent = text; return e; };
  const pad = (n) => String(n).padStart(2, '0');

  /* ---- wall clock and the next scheduled observation (cron 59 0,6,12,18 UTC) ---- */
  function tick() {
    const now = new Date();
    $('utc').textContent = `${pad(now.getUTCHours())}:${pad(now.getUTCMinutes())}:${pad(now.getUTCSeconds())}`;
    const next = new Date(now); next.setUTCSeconds(0, 0); next.setUTCMinutes(59);
    next.setUTCHours(Math.floor(now.getUTCHours() / 6) * 6);
    while (next <= now) next.setUTCHours(next.getUTCHours() + 6);
    const mins = Math.round((next - now) / 60000);
    $('next').textContent = `${pad(next.getUTCHours())}:59`;
    $('nextIn').textContent = mins >= 60 ? `${Math.floor(mins / 60)}시간 ${mins % 60}분 뒤` : `${mins}분 뒤`;
  }
  tick(); setInterval(tick, 1000);

  /* ---- simulation ---- */
  const SENSOR_EVERY = 12, LOOKBACK = 24, SETTLE = 2, ANALYSIS_TAKES = 3, WINDOW = 96;
  let base = null, live = null, playing = false, timer = null, seed = 2026;
  let ledger = [], pending = [], lines = [], stage = {};
  const simTime = (t) => `D+${Math.floor((t - live.start) / S.DAY)} ${S.clock(t)} UTC`;
  function say(text, cls) { lines.push({ text: `${simTime(live.s.t)}  ${text}`, cls }); if (lines.length > 120) lines.shift(); }
  const sizeOf = (ev) => ev.stats.map((x) => (x.stat === 'breadth' ? `${x.peak}개국` : `수준 ${x.peak.toFixed(1)}`)).join(' / ');
  const known = (ev) => ledger.some((l) => Math.abs(l.onset - ev.onset) <= 12 || (l.onset <= ev.onset && ev.onset <= l.end + 8));

  function sensor() { // what the scheduled observation does: judge the settled bins of the last 12 hours
    const t = live.s.t, seen = S.events(live, t - SETTLE).filter((e) => e.end >= t - LOOKBACK - SETTLE);
    const fresh = seen.filter((e) => !known(e));
    stage = { observe: 'on', detect: fresh.length ? 'fire' : 'ok' };
    if (!fresh.length) { say('관측: QUIET' + (seen.length ? ' (이미 기록된 이벤트만 있음)' : ''), 'g'); return; }
    for (const ev of fresh) {
      ledger.push({ onset: ev.onset, end: ev.end, id: ev.id });
      pending.push({ ev, due: t + ANALYSIS_TAKES });
      say(`관측: FIRE ${ev.id} ${ev.tier}, ${sizeOf(ev)}. 분석 예약에 실행 시각을 줌`, 'f');
    }
  }
  function analyse() {
    const t = live.s.t, due = pending.filter((p) => p.due <= t); if (!due.length) return;
    pending = pending.filter((p) => p.due > t);
    for (const { ev } of due) {
      const now = S.events(live, t - SETTLE).find((e) => Math.abs(e.onset - ev.onset) <= 8) || ev, read = S.readPattern(now);
      const entry = ledger.find((l) => l.id === ev.id); entry.end = now.end; entry.done = { ev: now, read };
      stage = { observe: 'on', detect: 'fire', analyse: 'on', record: 'on' };
      say(`분석: ${ev.id} → ${read.cls}. ${read.why}`, 'a');
      say(`기록: ledger와 이력 표에 ${ev.id} 추가`, 'a');
    }
    drawSimEvents();
  }
  function advance() {
    S.advance(live, 1);
    const since = live.s.t - live.start;
    if (stage.record) stage = {};
    analyse();
    if (since % SENSOR_EVERY === 0) sensor();
    else if (!pending.length && !stage.record) stage = { observe: stage.observe && since % SENSOR_EVERY < 2 ? 'on' : '' };
  }
  function loop() {
    if (!playing) return;
    advance(); draw();
    timer = setTimeout(loop, 1000 / Number($('speed').value));
  }
  function setPlaying(on) { playing = on; $('play').textContent = on ? '일시정지' : '재생'; clearTimeout(timer); if (on) loop(); }

  /* ---- drawing ---- */
  function chart(host, series, th, yMax, fmt) {
    const W = 640, H = 132, L = 34, R = 8, T = 8, B = 20, s = live.s, t1 = s.t, t0 = Math.max(live.start - 48, t1 - WINDOW);
    const top = Math.max(yMax, ...series.slice(t0, t1).map((v) => v || 0)) * 1.08;
    const x = (t) => L + (t - t0) / WINDOW * (W - L - R), y = (v) => T + (1 - v / top) * (H - T - B);
    let d = '';
    for (let t = t0; t < t1; t++) { const v = series[t] || 0; d += `${t === t0 ? 'M' : 'L'}${x(t).toFixed(1)} ${y(v).toFixed(1)}L${x(t + 1).toFixed(1)} ${y(v).toFixed(1)}`; }
    let marks = '';
    for (const l of ledger) if (l.end >= t0) marks += `<rect x="${x(Math.max(l.onset, t0)).toFixed(1)}" y="${T}" width="${Math.max(2, x(Math.min(l.end + 1, t1)) - x(Math.max(l.onset, t0))).toFixed(1)}" height="${H - T - B}" fill="var(--tint)"/>`;
    let ticks = '';
    for (let t = Math.ceil(t0 / 12) * 12; t <= t1; t += 12) ticks += `<line x1="${x(t).toFixed(1)}" x2="${x(t).toFixed(1)}" y1="${H - B}" y2="${H - B + 4}" stroke="var(--line)"/><text x="${x(t).toFixed(1)}" y="${H - 5}" text-anchor="middle" font-size="10" fill="var(--muted)">${S.clock(t)}</text>`;
    const rule = (v, name, color) => `<line x1="${L}" x2="${W - R}" y1="${y(v).toFixed(1)}" y2="${y(v).toFixed(1)}" stroke="${color}" stroke-dasharray="4 3"/><text x="${W - R - 2}" y="${(y(v) - 5).toFixed(1)}" text-anchor="end" font-size="10" fill="${color}">${name} ${fmt(v)}</text>`;
    host.innerHTML = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="최근 48시간의 통계량과 임계값" font-family="var(--mono)">${marks}
      <line x1="${L}" x2="${W - R}" y1="${H - B}" y2="${H - B}" stroke="var(--line)"/><text x="${L - 5}" y="${(y(0) + 3).toFixed(1)}" text-anchor="end" font-size="10" fill="var(--muted)">0</text>
      ${rule(th.notable, 'notable', 'var(--warn)')}${rule(th.major, 'major', 'var(--crit)')}${ticks}
      <path d="${d}" fill="none" stroke="var(--accent)" stroke-width="1.8" stroke-linejoin="round"/>
      <circle cx="${x(t1).toFixed(1)}" cy="${y(series[t1 - 1] || 0).toFixed(1)}" r="3" fill="var(--accent)"/></svg>`;
  }
  function drawTiles() {
    const s = live.s, w = live.w, t = s.t - 1, host = $('tiles');
    if (!host.children.length) for (let c = 0; c < w.C; c++) {
      const tile = el('div', 'tile'); tile.append(el('span', 'cc', w.codes[c]), el('span', 'lt'));
      const box = el('div'); box.style.gridColumn = '1 / -1'; tile.append(box, el('span', 'lv')); host.append(tile);
    }
    for (let c = 0; c < w.C; c++) {
      const tile = host.children[c], fp = S.fingerprint(live, c, t), level = s.beh[c][t], nov = s.nov[c][t];
      tile.className = 'tile' + (s.dark[c][t] ? ' dark' : s.quar[c][t] ? ' quar' : nov > 0 ? ' odd' : level > 0 ? ' rep' : '');
      tile.children[1].textContent = S.clock(t + w.off[c]);
      let bars = '<line x1="0" x2="100" y1="17" y2="17" stroke="var(--line)"/>';
      S.PRODUCTS.forEach((p, i) => {
        const v = fp[p], x = 8 + i * 23;
        if (v === null) { bars += `<text x="${x + 8}" y="21" text-anchor="middle" font-size="9" fill="var(--muted)">·</text>`; return; }
        const hgt = Math.min(16, Math.abs(v) * 0.16);
        bars += `<rect x="${x}" y="${v >= 0 ? 17 - hgt : 17}" width="16" height="${Math.max(0.8, hgt).toFixed(1)}" fill="${Math.abs(v) < 10 ? 'var(--muted)' : v > 0 ? 'var(--up)' : 'var(--down)'}"/>`;
      });
      tile.children[2].innerHTML = `<svg viewBox="0 0 100 34" preserveAspectRatio="none" aria-hidden="true">${bars}</svg>`;
      tile.children[3].textContent = s.dark[c][t] ? '차단' : s.quar[c][t] ? '격리 중' : nov > 0 ? `수준 ${nov.toFixed(1)}` : level > 0 ? '반복' : '평소';
    }
  }
  function draw() {
    const s = live.s;
    $('simClock').textContent = '모의 시각 ' + simTime(s.t);
    chart($('chartB'), s.breadth, S.TH.breadth, 10, (v) => v + '개국');
    chart($('chartC'), s.peak, S.TH.country, 5, (v) => v.toFixed(1));
    drawTiles();
    for (const k of ['observe', 'detect', 'analyse', 'record']) $('st-' + k).className = 'chip' + (stage[k] ? ' ' + stage[k] : '');
    const log = $('log'); log.textContent = '';
    for (const l of lines.slice(-60)) log.append(el('div', l.cls, l.text));
    log.scrollTop = log.scrollHeight;
  }
  function drawSimEvents() {
    const body = $('simEvents'), done = ledger.filter((l) => l.done); body.textContent = '';
    if (!done.length) { const td = el('td', 'empty', '아직 없습니다. 위에서 사건을 주입해 보세요.'); td.colSpan = 6; const tr = el('tr'); tr.append(td); body.append(tr); return; }
    for (const l of done.slice().reverse()) {
      const { ev, read } = l.done, tr = el('tr'), tier = el('td'); tier.append(el('span', 'chip ' + ev.tier, ev.tier));
      const top = ev.countries.slice(0, 4).map((c) => `${c.code} ${c.local}`).join(', ') + (ev.countries.length > 4 ? ` 외 ${ev.countries.length - 4}` : '');
      const pat = el('td', 'w'); pat.append(el('b', '', read.cls), document.createTextNode(' · ' + read.why));
      tr.append(el('td', 'n', ev.id), el('td', 'n', simTime(ev.onset)), tier, el('td', 'n', sizeOf(ev)), el('td', 'n', top), pat);
      body.append(tr);
    }
  }

  /* ---- controls ---- */
  const inject = $('inject');
  for (const [key, sc] of Object.entries(S.SCENARIOS)) {
    if (key === 'quiet') continue;
    const b = el('button', '', sc.name); b.id = 'inj-' + key; b.disabled = true;
    b.addEventListener('click', () => { sc.inject(live, live.s.t + 2); say(`주입: ${sc.name} (1시간 뒤부터). 기대: ${sc.expect}`); if (!playing) setPlaying(true); draw(); });
    inject.append(b);
  }
  $('play').addEventListener('click', () => setPlaying(!playing));
  $('speed').addEventListener('change', () => { if (playing) setPlaying(true); });
  function reset() {
    live = S.clone(base); ledger = []; pending = []; lines = []; stage = {};
    say('가상 세계 준비: 24개국, 6주 이력으로 보정 완료. 관측은 모의 6시간마다');
    drawSimEvents(); draw();
  }
  $('reset').addEventListener('click', () => { reset(); setPlaying(!matchMedia('(prefers-reduced-motion: reduce)').matches); });

  /* ---- verification: run every scenario headless and compare with what was injected ---- */
  function verify(done) {
    const body = $('tests'), keys = Object.keys(S.SCENARIOS); body.textContent = ''; let passed = 0, i = 0;
    $('verdict').textContent = '검증 중'; $('verdict').className = 'small';
    const next = () => {
      if (i === keys.length) {
        $('verdict').textContent = `${passed}/${keys.length} 통과 (난수 ${seed})`; $('verdict').className = 'small ' + (passed === keys.length ? 'pass' : 'fail');
        $('verify').disabled = false; if (done) done(); return;
      }
      const r = S.runScenario(base, keys[i++]), tr = el('tr'); if (r.pass) passed++;
      const got = [];
      got.push(r.events.length ? r.events.map((e) => `${e.tier} ${sizeOf(e)} · ${e.countries.length}개국 · ${S.readPattern(e).cls}`).join('; ') : '이벤트 0건');
      if (r.held.length) got.push('hold: ' + r.held.join(', '));
      if (r.dark.length) got.push('dark: ' + r.dark.join(', '));
      if (r.quarantined.length) got.push('격리: ' + r.quarantined.join(', '));
      if (r.suppressed) got.push(`반복으로 억제된 나라·구간 ${r.suppressed}`);
      tr.append(el('td', '', r.name), el('td', '', r.expect), el('td', 'w', got.join(' / ')), el('td', r.pass ? 'pass' : 'fail', r.pass ? '통과' : '실패'));
      body.append(tr); setTimeout(next, 0);
    };
    setTimeout(next, 0);
  }
  $('verify').addEventListener('click', () => {
    $('verify').disabled = true; setPlaying(false); seed = 1 + Math.floor(Math.random() * 99999);
    $('simClock').textContent = '보정 중'; setTimeout(() => { base = S.baseline(seed); reset(); verify(() => setPlaying(!matchMedia('(prefers-reduced-motion: reduce)').matches)); }, 30);
  });
  setTimeout(() => { // calibrate after first paint, then verify, then let the quiet world run
    base = S.baseline(seed); reset();
    for (const b of document.querySelectorAll('#inject button, #play, #reset')) b.disabled = false;
    verify(() => setPlaying(!matchMedia('(prefers-reduced-motion: reduce)').matches));
  }, 60);

  /* ---- the real event history, kept outside the page and read live ---- */
  const CLASSES = ['전체', '사회 이벤트', '달력·종교', '돌발 사건', '재난', '기상', '인프라 장애', '미확인'];
  let rows = [], filter = '전체';
  function drawHistory() {
    const body = $('history'); body.textContent = '';
    const shown = rows.filter((r) => filter === '전체' || r.cls === filter);
    if (!shown.length) { const td = el('td', 'empty', rows.length ? '이 분류의 이벤트가 없습니다.' : '아직 기록된 이벤트가 없습니다. 분석이 끝난 이벤트가 여기에 쌓입니다.'); td.colSpan = 7; const tr = el('tr'); tr.append(td); body.append(tr); }
    for (const r of shown) {
      const tr = el('tr'), tier = el('td'); tier.append(el('span', 'chip ' + (r.tier === 'major' ? 'major' : 'notable'), String(r.tier || '')));
      const cause = el('td', 'w', (r.drill ? '[연습] ' : '') + String(r.cause || ''));
      if (r.conclusion) { cause.append(el('br'), el('span', 'muted small', '분석: ' + String(r.conclusion))); }
      const revs = Array.isArray(r.revisions) ? r.revisions : [];
      if (revs.length) {
        const last = revs[revs.length - 1] || {};
        cause.append(el('br'), el('span', 'rev', `갱신 ${Number(last.n) || revs.length} (${String(last.at || '').slice(5, 10)}): ${String(last.summary || r.latest || '')}`));
        if (revs.length > 1) cause.append(el('span', 'muted small', ` · 이전 갱신 ${revs.length - 1}건`));
      }
      tr.append(el('td', 'n', String(r.onset || '').replace('T', ' ').slice(0, 16)), tier, el('td', 'n', String(r.size || '')), el('td', 'n', String(r.countries || '')), el('td', '', String(r.cls || '')), cause, el('td', '', String(r.confidence || '')));
      body.append(tr);
    }
    $('kTotal').textContent = rows.length ? `${rows.length}건` : '–';
    $('kMajor').textContent = rows.length ? `그중 major ${rows.filter((r) => r.tier === 'major').length}건` : ' ';
    const count = {}; for (const r of rows) count[r.cls] = (count[r.cls] || 0) + 1;
    const mix = Object.entries(count).sort((a, b) => b[1] - a[1]);
    $('kTop').textContent = mix.length ? `${mix[0][0]} ${mix[0][1]}` : '–';
    $('kMix').textContent = mix.slice(1, 4).map(([k, v]) => `${k} ${v}`).join(' · ') || ' ';
  }
  const filters = $('filters');
  for (const c of CLASSES) {
    const b = el('button', '', c); b.setAttribute('aria-pressed', String(c === filter));
    b.addEventListener('click', () => { filter = c; for (const x of filters.children) x.setAttribute('aria-pressed', String(x.textContent === c)); drawHistory(); });
    filters.append(b);
  }
  /* ---- is the real sensor still observing? status/sensor is written by the sensor session every tick ---- */
  let sensorDoc, sensorRead = 'wait';
  const HEAD = { late: '관측 지연', stopped: '관측 멈춤', gap: '관측 멈춤: 판정 빈 구간', unknown: '관측 기록 없음' };
  function drawHealth() {
    const box = $('okBox'), banner = $('health');
    if (sensorRead !== 'ok') {
      $('lastOk').textContent = '--:--';
      $('lastOkAgo').textContent = sensorRead === 'wait' ? '불러오는 중' : sensorRead === 'none' ? '저장소 연결 안 됨' : '읽지 못함';
      box.className = ''; banner.hidden = true; return;
    }
    const h = S.sensorHealth(sensorDoc, Date.now());
    $('lastOk').textContent = h.last ? `${h.last.slice(5, 10)} ${h.last.slice(11, 16)}` : '--:--';
    $('lastOkAgo').textContent = h.last ? `${h.ago} 전` : '기록 없음';
    const crit = h.level === 'stopped' || h.level === 'gap';
    box.className = h.level === 'ok' ? '' : crit ? 'crit' : 'late';
    banner.hidden = h.level === 'ok';
    banner.className = 'health' + (crit ? ' crit' : '');
    $('healthHead').textContent = HEAD[h.level] || '';
    $('healthText').textContent = h.text;
  }
  setInterval(drawHealth, 60000);

  (async () => {
    const stateEl = $('dbState');
    const db = window.claude && window.claude.use ? await window.claude.use('db') : null;
    if (!db) { stateEl.textContent = '이력 저장소에 연결되지 않음 (로그인한 사용자에게만 보입니다)'; sensorRead = 'none'; drawHealth(); drawHistory(); return; }
    db.collection('status').doc('sensor').onSnapshot((snap) => {
      sensorDoc = snap && snap.exists ? snap.data() : null; sensorRead = 'ok'; drawHealth();
    }, () => { sensorRead = 'error'; drawHealth(); });
    const slow = setTimeout(() => { stateEl.textContent = '이력 응답이 늦어지고 있습니다'; }, 10000);
    db.collection('events').orderBy('onset', 'desc').limit(300).onSnapshot((snap) => {
      clearTimeout(slow);
      rows = snap.docs.map((d) => d.data() || {});
      stateEl.textContent = `이력 ${rows.length}건, 실시간 연결됨`;
      drawHistory();
    }, () => { clearTimeout(slow); stateEl.textContent = '이력을 읽지 못했습니다'; drawHistory(); });
  })();
})();
