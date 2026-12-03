import { runBalanceBot } from './scratch/src/balance/bot';
import { getLabCellSeed, MAIN_RANDOM_PLANS, MAIN_TOP_K, MAIN_REFINE_ROUNDS, MAIN_MUTATIONS_PER_PLAN } from './scratch/src/balance/labRunner';
import { TARGET_ACCURACY_BY_DIFF, LAB_ACCURACIES, LAB_WORD_ROLL_SEEDS, getRampTarget, getAnyPlanWinTarget } from './scratch/src/balance/labTypes';
import { DIFFICULTY_ORDER, LEVELS } from './scratch/src/data/level1';
const G: any = globalThis;
if (process.env.RAIL_STEP) G.__railCost = (t: string, n: number, c: number) => t === 'rail' ? c + Number(process.env.RAIL_STEP) * n : c;
if (process.env.RAIL_FALLOFF) G.__railFalloff = Number(process.env.RAIL_FALLOFF);
if (process.env.IGNITE) G.__igniteDelay = Number(process.env.IGNITE);
if (process.env.BURNMULT) G.__burnMult = Number(process.env.BURNMULT);
const [levelId, diff, bal, seedsArg] = process.argv.slice(2) as any;
const L: any = (LEVELS as any)[levelId];
const P = process.env.PATCH_FILE ? require('fs').readFileSync(process.env.PATCH_FILE, 'utf8') : process.env.PATCH; if (P) { new Function('L', P)(L); }
const acc = Number(process.env.ACC || TARGET_ACCURACY_BY_DIFF[diff]);
const rows: string[] = []; const agg = { any: 0, ow: 0, oa: 0, gw: 0, ga: 0, a: 0, w: 0 }; const seeds = String(seedsArg||'101,202,303,404').split(',').map(Number);
const leaks: any = {};
for (const s of seeds) {
  const seed = getLabCellSeed(s, levelId, DIFFICULTY_ORDER.indexOf(diff), LAB_ACCURACIES.indexOf(TARGET_ACCURACY_BY_DIFF[diff]));
  const r: any = runBalanceBot({ levelId, difficulty: diff, readingAccuracy: acc, randomPlans: MAIN_RANDOM_PLANS, topK: MAIN_TOP_K,
    refineRounds: MAIN_REFINE_ROUNDS, mutationsPerPlan: MAIN_MUTATIONS_PER_PLAN, wordRollSeeds: LAB_WORD_ROLL_SEEDS,
    useHeroPowers: true, seed, robotMode: 'mr_scott', overrideBalanceScale: Number(bal) } as any);
  const v = { any: r.winRateRandom, ow: r.optimalWinRate, oa: r.optimalAnchorPct, gw: r.goodWinRate, ga: r.goodAnchorPct, a: r.balanceTarget.anchorPct, w: r.balanceTarget.winRate };
  for (const k in v) (agg as any)[k] += (v as any)[k] / seeds.length;
  if (r.mostLeakedCreature) leaks[r.mostLeakedCreature.type] = (leaks[r.mostLeakedCreature.type]||0)+1;
  if (process.env.MIX) { const mix=(p:any)=>{const c:any={}; for(const it of p.plan) c[it.type]=(c[it.type]||0)+1; return JSON.stringify(c);}; console.log(s,'best',mix(r.optimal),'good',mix(r.good)); }
  rows.push(`${s}: any ${Math.round(v.any*100)} best ${Math.round(v.ow*100)}w/${Math.round(v.oa*100)}a good ${Math.round(v.gw*100)}w/${Math.round(v.ga*100)}a => ${Math.round(v.w*100)}W/${Math.round(v.a*100)}A`);
}
const f = (x: number) => Math.round(x*100);
console.log(`${process.env.TAG||''} ${levelId} ${diff} ${bal} | any ${f(agg.any)} (t ${getAnyPlanWinTarget(levelId, diff).toFixed(0)}) | best ${f(agg.ow)}w/${f(agg.oa)}a | good ${f(agg.gw)}w/${f(agg.ga)}a | lab ${f(agg.w)}W/${f(agg.a)}A (t ${getRampTarget(levelId, diff)}) | leaked ${JSON.stringify(leaks)}`);
if (process.env.V) console.log(rows.join('\n'));
