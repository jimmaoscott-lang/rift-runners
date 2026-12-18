// groundhold.mts LEVEL PLAN_A.json WALL.json [WALL.json ...]: the ground-hold check ("no tower holds the ground alone",
// Mr. Scott, Dec 18). Expert at the level's own health, 95% reader. A wall is the most trap-heavy plan a player can
// build: every road trap at its field limit with its best specialty, plus four of one shooter (with and without a
// Sentinel Lens). Three parts, all must pass:
//   1 WALL   each wall wins at most 3 of 10 (seeds 1..10)
//   2 SHARE  no road trap type (Spike Pit, Poison Fog, Shock Trap) deals more than 35% of a wall's damage
//   3 PLAN A the smart plan wins 8 of 8 (report seeds) and no single tower type deals more than 60% of its damage
// Env ROOT (scratch copy of the built Studio) and the what-if switches in patch.mts. Lab only.
import * as fs from 'fs';
const root = process.env.ROOT || '/home/claude/tests/scratch';
const [levelId, planA, ...walls] = process.argv.slice(2);
const L1: any = await import(`${root}/src/data/level1.ts`);
const S: any = await import(`${root}/src/balance/sim.ts`);
const TP: any = await import(`${root}/src/balance/testPlans.ts`);
(await import('./patch.mts')).applyPatch(L1, S, levelId);
const h = L1.LEVELS[levelId].balance.expert; const TRAPS = ['spike', 'fog', 'shocktrap'];
function play(path: string, seeds: number[]) {
  const PLAN = JSON.parse(fs.readFileSync(path, 'utf8')); let wins = 0, anc = 0; const dmg: Record<string, number> = {};
  for (const seed of seeds) {
    const r = S.simulateBattle({ levelId, difficulty: 'expert', towerPlan: JSON.parse(JSON.stringify(PLAN)), readingAccuracy: 0.95, dt: 0.05, seed, readMode: 'speak', playBonusSurge: false, maxWaves: 25, strictBuildOrder: false, validatePlacement: true, useHeroPowers: true, buyDuringWaves: true, spendLeftoverCrystals: true, preservePlanOrder: true, saveHeroPowersForFinal: false, overrideBalanceScale: h });
    if (r.win) wins++; anc += r.finalAnchor;
    for (const [k, v] of Object.entries<any>(r.combatReport.damageByWeapon || {})) dmg[k] = (dmg[k] || 0) + v;
  }
  const tot = Object.values(dmg).reduce((a, b) => a + b, 0) || 1;
  const share = Object.fromEntries(Object.entries(dmg).sort((a, b) => b[1] - a[1]).map(([k, v]) => [k, Math.round(100 * v / tot)]));
  return { wins, n: seeds.length, anchor: +(anc / seeds.length).toFixed(1), share };
}
let ok = true; const name = (p: string) => p.split('/').pop()!.replace('.json', '');
console.log(`Ground-hold check, ${levelId}, Expert health ${h}, trapPower ${JSON.stringify(L1.LEVELS[levelId].trapPower || {})}`);
for (const w of walls) {
  const r = play(w, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]);
  const top = TRAPS.map((t) => [t, r.share[t] || 0] as [string, number]).sort((a, b) => b[1] - a[1])[0];
  const p1 = r.wins <= 3, p2 = top[1] <= 35; ok = ok && p1 && p2;
  console.log(`${p1 ? 'PASS' : 'FAIL'} wall  ${name(w)}: wins ${r.wins}/${r.n}, Anchor ${r.anchor}`);
  console.log(`${p2 ? 'PASS' : 'FAIL'} share ${name(w)}: top trap ${top[0]} ${top[1]}%  ${JSON.stringify(r.share)}`);
}
const a = play(planA, [...TP.TEST_PLAN_REPORT_SEEDS]); const topA = Object.entries<number>(a.share)[0];
const p3 = a.wins === a.n && topA[1] <= 60; ok = ok && p3;
console.log(`${p3 ? 'PASS' : 'FAIL'} plan A ${name(planA)}: wins ${a.wins}/${a.n}, Anchor ${a.anchor}, top tower ${topA[0]} ${topA[1]}%  ${JSON.stringify(a.share)}`);
console.log(ok ? 'GROUND-HOLD CHECK PASSES' : 'GROUND-HOLD CHECK FAILS'); process.exit(ok ? 0 : 1);
