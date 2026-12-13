// Golem variants on W4-L4 Test Plans. Usage: ROOT=<copy> tsx tpv.mts VARIANT
const root = process.env.ROOT!; const v = process.argv[2];
const L: any = await import(`${root}/src/data/level1.ts`);
const S: any = await import(`${root}/src/balance/sim.ts`);
const g = L.DEFENDERS.golem;
if (v === 'limit1') S.DEFENDER_FIELD_LIMITS.golem = 1;
if (v.startsWith('hp')) { const k = Number(v.slice(2)); g.levels.forEach((l: any) => l.hp = Math.round(l.hp * k)); for (const s of Object.values<any>(g.spec)) s.stats.hp = Math.round(s.stats.hp * k); }
if (v === 'noregen') { g.regen = 0; g.respawn = 20; for (const s of Object.values<any>(g.spec)) if (s.stats.respawn) s.stats.respawn = 20; }
if (v === 'nogolem') { g.levels.forEach((l: any) => { l.hp = 1; l.hold = 0; }); for (const s of Object.values<any>(g.spec)) { s.stats.hp = 1; s.stats.hold = 0; } }
if (v === 'hold') { g.levels.forEach((l: any) => l.hold = 2); g.spec.a.stats.hold = 3; g.spec.b.stats.hold = 2; }
const TP: any = await import(`${root}/src/balance/testPlans.ts`);
const r = TP.runTestPlans({ runId: 1, levelIds: ['w4-l4'] });
const res = r.resultsByLevel['w4-l4']; const rows: any = {};
for (const [, byD] of Object.entries<any>(res.plans)) for (const [d, c] of Object.entries<any>(byD)) {
  if (!c.available || c.wins === 0) continue; (rows[c.planName] ||= {})[d] = `${c.wins}/${c.total} a${Math.round(c.anchorPct * 100)}`;
}
console.log(v, JSON.stringify(rows));
