// tp_one.mts WAVES DIFF HEALTH: tp.mts for one difficulty at one health, so several can run side by side. The alarms need
// all four difficulties: use tp.mts for those. Lab only (Dec 22, stage 1b).
import { apply } from './setup.mts';
const root = process.env.ROOT || '/home/claude/lab-w8l3/scratch';
const [waves, diff, h] = process.argv.slice(2);
const L: any = await apply(root, waves); L.LEVELS['w8-l3'].balance[diff] = Number(h);
L.DIFFICULTY_ORDER.splice(0, L.DIFFICULTY_ORDER.length, diff);
const TP: any = await import(`${root}/src/balance/testPlans.ts`);
const r = TP.runTestPlans({ runId: 1, levelIds: ['w8-l3'] }).resultsByLevel['w8-l3'];
console.log(diff, h, Object.values<any>(r.plans).map((b: any) => b[diff]).filter((c: any) => c?.available).map((c: any) => `${c.planName} ${c.wins}/${c.total}`).join(', '));
