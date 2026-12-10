// Usage: ROOT=../scratch tsx score.mts LEVEL DIFF BAL [wavesFile]   (LEVEL w3-l6 gets the brief setup; others run as built)
// Prints the retune 'mix' score (random-plan wins + half of good win + good Anchor), random %, good, best, and the best plan.
import { apply } from '/home/claude/rift-runners/tools/power-plan/step8w4/setup.mts';
const root = process.env.ROOT || '/home/claude/tests/scratch';
const [levelId, diff, balS, wavesFile] = process.argv.slice(2);
if (levelId === 'w4-l1') await apply(root, wavesFile);
else if (process.env.EXCLUDE) { const LL: any = await import(`${root}/src/data/level1.ts`); LL.LEVELS[levelId].defenders = LL.LEVELS[levelId].defenders.filter((d: string) => !process.env.EXCLUDE!.split(',').includes(d)); }
const N: any = await import(`${root}/src/balance/bot.ts`);
const BL: any = await import(`${root}/src/balance/labRunner.ts`);
const BT: any = await import(`${root}/src/balance/labTypes.ts`);
const L: any = await import(`${root}/src/data/level1.ts`);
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
  const p = r.optimal.plan.map((t: any) => t.type + (t.upgrades?.find((u: any) => u.spec) ? '.' + t.upgrades.find((u: any) => u.spec).spec : '')).sort().join(' ');
  plans.push(p);
  const cr = r.optimal.result.combatReport?.damageByWeapon || {};
  for (const [k, v] of Object.entries(cr)) dmg[k] = (dmg[k] || 0) + (v as number);
  if (process.env.CLOSE) console.error("closest", JSON.stringify(r.optimal.result.closestByWave), "good", JSON.stringify(r.good?.result?.closestByWave ?? null));
  if (process.env.LEAK) console.error('leak', JSON.stringify(r.optimal.result.combatReport?.leakedByCreature), JSON.stringify(r.mostLeakedCreature));
}
if (process.env.TRIES) console.error("tries", JSON.stringify((globalThis as any).__tries));
const k = labSeeds.length;
const tot = Object.values(dmg).reduce((s, v) => s + v, 0) || 1;
const share = Object.fromEntries(Object.entries(dmg).sort((x, y) => y[1] - x[1]).map(([kk, v]) => [kk, Math.round(100 * v / tot)]));
const s = (rw + (w + a) / 2) / k;
const cc = process.env.CC ? {} : {}; console.log(JSON.stringify({ levelId, diff, bal, s: +s.toFixed(3), random: Math.round(rw / k * 100), good: [Math.round(w / k * 100), Math.round(a / k * 100)], best: [Math.round(ow / k * 100), Math.round(oa / k * 100)], share, plans }));
