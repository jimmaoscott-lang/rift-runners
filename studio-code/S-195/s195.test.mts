// S-195 and S-196 check (Claude). Run from a Studio folder with the S-195 changes:  node_modules/.bin/tsx <this file>
// 1. Lock rule by level and difficulty.  2. Hard and Expert pick words exactly as before S-195 (same rng calls).
// 3. Easy and Normal focus from the first word and lean to misses.  4. Missed words come back after 3 words.
// 5. Words a flat reader needs to close every lock, on every level's real word list (today against S-195).
const ST = process.cwd();
const L: any = await import(ST + '/src/data/level1.ts');
const R: any = await import(ST + '/src/lib/lockRule.ts');
let pass = 0, fail = 0;
const ok = (c: boolean, m: string) => { if (c) pass++; else { fail++; console.log('FAIL', m); } };
const rngOf = (seed: number) => { let s = seed >>> 0 || 1; return () => { s = (s + 0x6d2b79f5) >>> 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; };
const pat = (w: any, f: string) => w.pattern || (w.w.match(/[aeiou]/)?.[0] ?? f);
const ids = Object.keys(L.LEVELS).filter((k) => /^w\d-l\d$/.test(k));
// 1
for (const id of ids) {
  const lv = L.LEVELS[id];
  for (const d of ['normal', 'hard', 'expert']) { const r = R.lockRuleFor(lv, d); ok(r.window === lv.mastery.window && r.need === lv.mastery.need, `${id} ${d} keeps own rule`); }
  const e = R.lockRuleFor(lv, 'easy');
  ok(e.window === lv.mastery.window && e.need === Math.min(lv.mastery.need, Math.ceil(lv.mastery.window * 0.8 - 1e-9)), `${id} easy rule ${e.need}/${e.window}`);
}
ok(R.lockRuleFor({ mastery: { window: 6, need: 4 } }, 'easy').need === 4, 'easy never stricter than the level');
// 2: old rule, copied from RuneForgePanel.tsx and sim.ts before S-195
const oldFocus = (cands: any[], open: string[], k: number, f: string, rng: () => number) => {
  if (open.length > 0 && open.length < k && rng() < 0.75) { const fo = cands.filter((w) => open.includes(pat(w, f))); if (fo.length) return fo; }
  return cands;
};
for (const d of ['hard', 'expert']) for (const id of ids) {
  const lv = L.LEVELS[id]; const pool = [...lv.realWords, ...lv.runes];
  let same = true;
  for (let t = 0; t < 300; t++) {
    const pick = rngOf(t + 1)(); const open = lv.vowels.filter((_: any, i: number) => ((t * 7 + i * 3) % 5) > pick * 3);
    const a = rngOf(1000 + t), b = rngOf(1000 + t);
    const x = oldFocus(pool, open, lv.vowels.length, lv.vowels[0], a);
    const y = R.focusCandidates(pool, open, { [open[0]]: 4 }, lv.vowels.length, d, (w: any) => pat(w, lv.vowels[0]), b);
    if (x.length !== y.length || x.some((w: any, i: number) => w !== y[i]) || a() !== b()) { same = false; break; }
  }
  ok(same, `${id} ${d} picks exactly as before`);
}
// 3
{
  const lv = L.LEVELS['w2-l5']; const pool = lv.realWords; const f = (w: any) => pat(w, lv.vowels[0]);
  for (const d of ['easy', 'normal']) {
    const rng = rngOf(5); let inOpen = 0; const n = 20000; const cnt: Record<string, number> = {};
    const open = lv.vowels.slice(); // no lock closed yet
    for (let i = 0; i < n; i++) { const c = R.focusCandidates(pool, open.slice(0, 2), { [open[0]]: 3, [open[1]]: 0 }, lv.vowels.length, d, f, rng); const w = c[Math.floor(rng() * c.length)]; const p = f(w); if (open.slice(0, 2).includes(p)) inOpen++; cnt[p] = (cnt[p] || 0) + 1; }
    const share = R.FORGE_FOCUS[d].share; const base = pool.filter((w: any) => open.slice(0, 2).includes(f(w))).length / pool.length;
    const exp = share + (1 - share) * base;
    ok(Math.abs(inOpen / n - exp) < 0.015, `${d} open-lock share ${(inOpen / n).toFixed(3)} expected ${exp.toFixed(3)}`);
    ok(cnt[open[0]] > 2.5 * cnt[open[1]], `${d} leans to the lock with misses (${cnt[open[0]]} vs ${cnt[open[1]]})`);
    const r2 = rngOf(9); let first = 0; for (let i = 0; i < 4000; i++) { const c = R.focusCandidates(pool, open, {}, lv.vowels.length, d, f, r2); if (c.length < pool.length) first++; }
    ok(first > 4000 * share * 0.95, `${d} focuses from the first word (no lock closed)`);
  }
}
// 4
{
  const q = new R.ComebackQueue(); const w = { w: 'ship' } as any; const seen: number[] = [];
  for (let i = 1; i <= 12; i++) { const due = q.takeDue(); q.noteShown(); if (due) seen.push(i); if (i === 2) q.addMiss(w); if (due && seen.length === 1) q.addMiss(w); if (due && seen.length === 2) q.addMiss(w); }
  ok(seen[0] === 6 && seen[1] === 10 && seen.length === 2, `comeback at words 6 and 10, then stops (got ${seen})`);
  ok(!R.usesComeback('hard') && !R.usesComeback('expert') && R.usesComeback('easy') && R.usesComeback('normal'), 'comeback on Easy and Normal only');
}
console.log(`${pass} passed, ${fail} failed`);
// 5: flat reader, real word lists. Words to close every lock (median / 90th, 400 = cap).
const sim = (lv: any, p: number, d: string, mode: 'old' | 'new', seed: number) => {
  const rng = rngOf(seed); const f = (w: any) => pat(w, lv.vowels[0]);
  const rule = mode === 'old' ? lv.mastery : R.lockRuleFor(lv, d);
  const reads: Record<string, boolean[]> = {}; const done = new Set<string>(); lv.vowels.forEach((v: string) => (reads[v] = []));
  const q = new R.ComebackQueue(); let recent: string[] = [];
  for (let t = 1; t <= 400; t++) {
    let e: any = mode === 'new' && R.usesComeback(d) ? q.takeDue() : null;
    if (!e) {
      const pool = rng() < lv.runeRate ? lv.runes : lv.realWords; const fresh = pool.filter((w: any) => !recent.includes(w.w));
      let c = fresh.length ? fresh : pool; const open = lv.vowels.filter((v: string) => !done.has(v));
      if (mode === 'old') c = oldFocus(c, open, lv.vowels.length, lv.vowels[0], rng);
      else { const m: any = {}; for (const v of open) m[v] = reads[v].slice(-rule.window).filter((x) => !x).length; c = R.focusCandidates(c, open, m, lv.vowels.length, d, f, rng); }
      e = c[Math.floor(rng() * c.length)];
    }
    q.noteShown(); recent = [e.w, ...recent].slice(0, 6);
    const clean = rng() < p; if (!clean && mode === 'new' && R.usesComeback(d)) q.addMiss(e);
    const v = f(e); if (reads[v] && !done.has(v)) { reads[v].push(clean); const s = reads[v].slice(-rule.window); if (s.length >= rule.window && s.filter(Boolean).length >= rule.need) done.add(v); }
    if (done.size === lv.vowels.length) return t;
  }
  return 400;
};
if (process.env.LENGTH) {
  console.log('level        locks rule-now | Easy today 50% 60% 70% | Easy S-195 50% 60% 70%   (median/90th words)');
  for (const id of ids) {
    const lv = L.LEVELS[id]; const cell = (p: number, mode: 'old' | 'new') => { const xs = Array.from({ length: 400 }, (_, i) => sim(lv, p, 'easy', mode, i + 1)).sort((a, b) => a - b); return `${xs[200]}/${xs[360]}`; };
    console.log(`${id} ${String(lv.vowels.length).padStart(2)} ${lv.mastery.need}/${lv.mastery.window}  | ${[0.5, 0.6, 0.7].map((p) => cell(p, 'old').padStart(7)).join(' ')} | ${[0.5, 0.6, 0.7].map((p) => cell(p, 'new').padStart(7)).join(' ')}`);
  }
}
