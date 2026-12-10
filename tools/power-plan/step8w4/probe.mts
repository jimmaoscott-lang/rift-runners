import { apply } from './setup.mts';
const root = '/home/claude/tests/scratch';
await apply(root, process.argv[2]);
const { __Sim }: any = await import(`${root}/src/balance/sim.ts`);
const plan = (process.env.PLAN || 'harpoon:0.5,0.62;harpoon:0.56,0.66;flame:0.47,0.66;tesla:0.55,0.52').split(';').map((s) => { const [t, uv] = s.split(':'); const [u, v] = uv.split(',').map(Number); return { type: t, position: { u, v }, buyBeforeWave: 1 }; });
const sim: any = new __Sim({ levelId: 'w4-l1', difficulty: 'normal', towerPlan: plan, readingAccuracy: 0.8, overrideBalanceScale: 0.3, seed: 5 });
const r = sim.run ? sim.run() : sim.runToEnd();
console.log(JSON.stringify({ won: r.won, anchor: r.anchorLeft ?? r.anchor, dmg: r.combatReport?.damageByWeapon, warn: sim.placementWarnings?.slice(0, 5), closest: sim.closestByWave }));
