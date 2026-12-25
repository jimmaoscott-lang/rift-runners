// plandump.mts DIFF NAME: the towers a fixed Test Plan builds here, in buying order. Lab only.
import { apply } from './setup.mts';
const root = process.env.ROOT!; const [diff, name] = process.argv.slice(2); await apply(root, './waves_draft.json');
const TP: any = await import(`${root}/src/balance/testPlans.ts`);
const d = TP.plansFor('w8-l1', diff).find((x: any) => x.name === name); const p = TP.buildTestPlan('w8-l1', d.wants, 'wide', false, d.noUp);
console.log(p.map((t: any) => `${t.type}@${t.position.u.toFixed(2)},${t.position.v.toFixed(2)} w${t.buyBeforeWave}`).join(' | '));
