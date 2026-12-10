// S-145 scoring on a scratch copy that already has S-144 and the S-145 waves. The map is a stand-in until S-143's trace:
// MAP=../map_h2.json (the brief's sketched road) or MAP=<json with pathUv, noBuildPolys, ...> from the traced level.
// Usage: ROOT=... LABSEEDS=101,202 MAP=... tsx score145.mts LEVEL DIFF BAL     (BAL 'cur' = the level's own number)
import * as fs from 'fs';
const root = process.env.ROOT!;
const [levelId, diff, balS] = process.argv.slice(2);
const L: any = await import(`${root}/src/data/level1.ts`);
if (process.env.MAP) Object.assign(L.LEVELS['w3-l5'], JSON.parse(fs.readFileSync(process.env.MAP, 'utf8')));
if (process.env.EXCLUDE) L.LEVELS[levelId].defenders = L.LEVELS[levelId].defenders.filter((d: string) => !process.env.EXCLUDE!.split(',').includes(d));
const N: any = await import(`${root}/src/balance/bot.ts`);
const BL: any = await import(`${root}/src/balance/labRunner.ts`);
const BT: any = await import(`${root}/src/balance/labTypes.ts`);
const acc = BT.TARGET_ACCURACY_BY_DIFF[diff];
const labSeeds = (process.env.LABSEEDS || '101,202').split(',').map(Number);
const bal = balS === 'cur' ? L.LEVELS[levelId].balance[diff] : Number(balS);
let w = 0, a = 0, ow = 0, oa = 0, rw = 0; const plans: any[] = []; const dmg: Record<string, number> = {};
for (const ls of labSeeds) {
  const seed = BL.getLabCellSeed(ls, levelId, L.DIFFICULTY_ORDER.indexOf(diff), BT.LAB_ACCURACIES.indexOf(acc));
  const r = N.runBalanceBot({ levelId, difficulty: diff, readingAccuracy: acc, randomPlans: BL.MAIN_RANDOM_PLANS, topK: BL.MAIN_TOP_K,
    refineRounds: BL.MAIN_REFINE_ROUNDS, mutationsPerPlan: BL.MAIN_MUTATIONS_PER_PLAN, wordRollSeeds: BT.LAB_WORD_ROLL_SEEDS,
    useHeroPowers: true, seed, robotMode: 'mr_scott', overrideBalanceScale: bal });
  rw += r.winRateRandom; w += r.goodWinRate; a += r.goodAnchorPct; ow += r.optimalWinRate; oa += r.optimalAnchorPct;
  plans.push(r.optimal.plan.map((t: any) => t.type + (t.upgrades?.find((u: any) => u.spec) ? '.' + t.upgrades.find((u: any) => u.spec).spec : '')).sort().join(' '));
  for (const [k, v] of Object.entries(r.optimal.result.combatReport?.damageByWeapon || {})) dmg[k] = (dmg[k] || 0) + (v as number);
}
const k = labSeeds.length, tot = Object.values(dmg).reduce((s, v) => s + v, 0) || 1;
const share = Object.fromEntries(Object.entries(dmg).sort((x, y) => y[1] - x[1]).map(([kk, v]) => [kk, Math.round(100 * v / tot)]));
console.log(JSON.stringify({ levelId, diff, bal, ex: process.env.EXCLUDE || '', s: +((rw + (w + a) / 2) / k).toFixed(3), random: Math.round(rw / k * 100),
  good: [Math.round(w / k * 100), Math.round(a / k * 100)], best: [Math.round(ow / k * 100), Math.round(oa / k * 100)], share, plans }));
