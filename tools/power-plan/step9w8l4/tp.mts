// tp.mts WAVES : Test Plans (8 rolls each) on the scratch W7-L5 with the brief waves and health. Lab only.
import { apply } from './setup.mts';
const root = process.env.ROOT || '/home/claude/lab-w8l4/scratch';
if (!process.env.BUILT) await apply(root, process.argv[2]); // BUILT=1: the level as the game file has it
const TP: any = await import(`${root}/src/balance/testPlans.ts`);
const r = TP.runTestPlans({ runId: 1, levelIds: ['w8-l4'] });
const res = r.resultsByLevel['w8-l4'];
const rows: any = {};
for (const [, byD] of Object.entries<any>(res.plans)) for (const [d, c] of Object.entries<any>(byD)) {
  if (!c.available) continue; (rows[c.planName] ||= {})[d] = `${c.wins}/${c.total} a${Math.round(c.anchorPct * 100)} ${c.verdict}`;
}
console.log(JSON.stringify({ level: 'w8-l4', ms: Math.round(r.elapsedMs), alarms: res.alarms || [], rows }, null, 1));
