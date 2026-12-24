// solo.mts TYPE [u,v] [level]: one tower of TYPE (Level 3) at the hub on Easy 0.10, Wave 1 to 3 only; damage and kills.
import { apply } from './setup.mts';
const root = process.env.ROOT || '/home/claude/tests/scratch';
await apply(root, process.env.WAVES || './waves_draft.json');
const S: any = await import(`${root}/src/balance/sim.ts`);
const [type, uv] = process.argv.slice(2); const [u, v] = (uv || '0.45,0.45').split(',').map(Number);
const plan = [{ id: 't1', type, position: { u, v }, buyBeforeWave: 1, upgrades: [{ level: 2, buyBeforeWave: 1 }, { level: 3, buyBeforeWave: 1 }], targetMode: 'first', order: 1 }];
const r = S.simulateBattle({ levelId: 'w7-l5', difficulty: 'easy', towerPlan: plan, readingAccuracy: 1, seed: 1, maxWaves: 3, validatePlacement: true, overrideStartCrystals: 5000, overrideBalanceScale: 0.10 });
console.log(type, JSON.stringify({ warn: r.placementWarnings, dmg: r.combatReport.damageByWeapon, kills: r.combatReport.killsByWeapon, leaked: Object.fromEntries(Object.entries<any>(r.leakedByType).map(([k, x]) => [k, x.count])) }));
