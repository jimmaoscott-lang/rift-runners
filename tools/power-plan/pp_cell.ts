// Usage: tsx pp.ts LEVEL DIFF MODE SCALE  (MODE: tune|all|no_newest|no_rail|no_flame|no:<type,type>)
import { runPowerPlan } from './src/balance/powerPlanRunner';
import { PLANNED_LEVELS } from './src/balance/planned/plannedLevels';

const [levelId, diff, modeArg, scaleArg] = process.argv.slice(2);
let mode = modeArg as any;
if (modeArg.startsWith('no:')) {
  const ex = modeArg.slice(3).split(',');
  const lvl: any = (PLANNED_LEVELS as any)[levelId];
  lvl.defenders = lvl.defenders.filter((d: string) => !ex.includes(String(d)));
  mode = 'all';
}
const r = runPowerPlan({ config: { levelId: levelId as any, difficulty: diff as any, balanceScale: Number(scaleArg), mode, seeds: process.env.SEEDS ? process.env.SEEDS.split(',').map(Number) : undefined } });
const cs: any = r.combatSummary;
const share = cs.weapons.slice(0, 6).map((w: any) => `${w.weaponId}:${Math.round(w.damagePerCrystal ? w.damageSharePct : w.damageSharePct)}`).join(' ');
const leaks = (cs.leaked || []).slice(0, 4).map((l: any) => `${l.creatureId}:${l.avgLeaked.toFixed(1)}`).join(' ');
console.log(JSON.stringify({
  level: levelId, diff, mode: modeArg, scale: r.balanceScale, ramp: r.rampTargetPct, rampStatus: r.rampStatus,
  lab: [Math.round(r.labWinRate * 100), Math.round(r.labAnchorPct * 100)],
  best: [Math.round(r.bestWinRate * 100), Math.round(r.bestAnchorPct * 100)],
  good: [Math.round(r.goodWinRate * 100), Math.round(r.goodAnchorPct * 100)],
  plans: r.seedSummaries.map((s) => s.planSummary),
  share, leaks, ms: Math.round(r.elapsedMs),
}));
