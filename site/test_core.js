const S = require('./core.js');
let fail = 0;
for (const seed of [7, 11, 2026, 31337]) {
  const t0 = Date.now(); const base = S.baseline(seed); const ms = Date.now() - t0;
  const tails = S.PRODUCTS.map((p) => (base.s.tails[p].reduce((a, b) => a + b, 0) / base.s.tails[p].length).toFixed(3));
  console.log(`seed ${seed}: calibrated in ${ms} ms, mean own tail S/Y/M/G = ${tails.join(' / ')}`);
  for (const key of Object.keys(S.SCENARIOS)) {
    const r = S.runScenario(base, key);
    const ev = r.events.map((e) => `${e.id} ${e.tier} [${e.stats.map((x) => x.stat + ' ' + (+x.peak.toFixed(2))).join(', ')}] ${e.countries.length}c top ${e.countries.slice(0, 3).map((c) => c.code + '@' + c.local).join(',')} -> ${S.readPattern(e).cls}`);
    console.log(`  ${r.pass ? 'PASS' : 'FAIL'} ${key.padEnd(9)} events=${r.events.length} held=[${r.held}] dark=[${r.dark}] quar=[${r.quarantined}] suppressed=${r.suppressed}${ev.length ? '\n        ' + ev.join('\n        ') : ''}`);
    if (!r.pass) fail++;
  }
}
// sensor health: what the header and warning show for a given status/sensor document
const at = (iso) => Date.parse(iso);
const NOW = at('2026-12-17T19:10:00Z'); // the 2026-12-17 outage: last good observation 12-16 18:59
const health = [
  ['no document', null, 'unknown'],
  ['bad date', { last_ok: 'yesterday' }, 'unknown'],
  ['just observed', { last_ok: '2026-12-17T18:59Z', last_try: '2026-12-17T18:59Z', last_result: 'QUIET' }, 'ok'],
  ['next tick still running', { last_ok: '2026-12-17T12:59Z' }, 'ok'],
  ['first failure', { last_ok: '2026-12-17T12:59Z', last_try: '2026-12-17T18:59Z', last_result: 'ERROR', note: 'HTTP 400' }, 'late'],
  ['one tick missed', { last_ok: '2026-12-17T06:59Z' }, 'late'],
  ['two ticks missed', { last_ok: '2026-12-17T00:59Z' }, 'stopped'],
  ['12-17 outage at its end', { last_ok: '2026-12-16T18:59Z', last_try: '2026-12-17T18:59Z', last_result: 'ERROR' }, 'stopped'],
  ['past the 36 h look-back', { last_ok: '2026-12-16T06:59Z' }, 'gap'],
  ['clock ahead of viewer', { last_ok: '2026-12-17T19:30Z' }, 'ok'],
];
for (const [name, doc, want] of health) {
  const h = S.sensorHealth(doc, NOW), pass = h.level === want;
  console.log(`  ${pass ? 'PASS' : 'FAIL'} health ${name.padEnd(26)} ${h.level}${h.text ? ' · ' + h.text : ''}`);
  if (!pass) fail++;
}
if (!S.sensorHealth({ last_ok: '2026-12-17T12:59Z', last_try: '2026-12-17T18:59Z', last_result: 'ERROR', note: 'HTTP 400' }, NOW).text.includes('HTTP 400')) { console.log('  FAIL health note not shown'); fail++; }

console.log(fail ? `${fail} FAILED` : 'ALL PASS'); process.exit(fail ? 1 : 0);
