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
console.log(fail ? `${fail} FAILED` : 'ALL PASS'); process.exit(fail ? 1 : 0);
