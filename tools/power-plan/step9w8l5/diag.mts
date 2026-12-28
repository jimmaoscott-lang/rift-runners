// diag.mts DIFF H WAVES: one Lab seed; the best plan's result: leaks by creature, waves cleared, damage share by tower,
// the plan's towers; plus the most-leaked creature. Lab only.
import { apply } from './setup.mts';
const root = process.env.ROOT || '/home/claude/lab-w8l5/scratch';
const [diff, h, waves] = process.argv.slice(2);
await apply(root, waves);
const N: any = await import(`${root}/src/balance/bot.ts`);
const BL: any = await import(`${root}/src/balance/labRunner.ts`);
const BT: any = await import(`${root}/src/balance/labTypes.ts`);
const L: any = await import(`${root}/src/data/level1.ts`);
const acc = BT.TARGET_ACCURACY_BY_DIFF[diff];
const seed = BL.getLabCellSeed(Number(process.env.LS || 101), 'w8-l5', L.DIFFICULTY_ORDER.indexOf(diff), BT.LAB_ACCURACIES.indexOf(acc));
const r = N.runBalanceBot({ levelId: 'w8-l5', difficulty: diff, readingAccuracy: acc, randomPlans: BL.MAIN_RANDOM_PLANS, topK: BL.MAIN_TOP_K,
  refineRounds: BL.MAIN_REFINE_ROUNDS, mutationsPerPlan: BL.MAIN_MUTATIONS_PER_PLAN, wordRollSeeds: BT.LAB_WORD_ROLL_SEEDS,
  useHeroPowers: true, seed, robotMode: 'mr_scott', overrideBalanceScale: Number(h) });
const o = r.optimal.result; const cr = o.combatReport;
const tot = Object.values<number>(cr.damageByWeapon).reduce((a, b) => a + b, 0) || 1;
const dmg = Object.fromEntries(Object.entries<number>(cr.damageByWeapon).sort((a, b) => b[1] - a[1]).map(([k, v]) => [k, Math.round(100 * v / tot)]));
const towers: Record<string, number> = {}; for (const p of r.optimal.plan) towers[p.type] = (towers[p.type] || 0) + 1;
const rl: Record<string, number> = {}; let rlost = 0; for (const e of r.randomPlansEvaluated) { if (e.result.outcome === 'win') continue; rlost++; for (const [k, v] of Object.entries<number>(e.result.combatReport.leakedByCreature || {})) rl[k] = (rl[k] || 0) + v; }
const randomLeaks = Object.fromEntries(Object.entries(rl).sort((a, b) => b[1] - a[1]).map(([k, v]) => [k, +(v / Math.max(1, rlost)).toFixed(1)]));
console.log(JSON.stringify({ diff, h, randomLost: rlost, randomLeaks, win: Math.round(100 * r.winRateAll), best: [Math.round(100 * r.optimalWinRate), Math.round(100 * r.optimalAnchorPct)],
  out: o.outcome, waves: o.wavesCleared, anchor: [o.finalAnchor, o.maxAnchor], leaked: cr.leakedByCreature, mostLeaked: r.mostLeakedCreature, dmg, towers }));
if (process.env.PLANOUT) (await import("fs")).writeFileSync(process.env.PLANOUT, JSON.stringify(r.optimal.plan));
if (process.env.PLAN) console.log(JSON.stringify(r.optimal.plan.map((p: any) => ({ type: p.type, u: +(p.position?.u ?? p.u ?? 0).toFixed(3), v: +(p.position?.v ?? p.v ?? 0).toFixed(3), w: p.buyBeforeWave, up: (p.upgrades || []).map((x: any) => x.spec ? x.spec + '@' + x.buyBeforeWave : 'L' + x.level + '@' + x.buyBeforeWave).join(' ') }))));
