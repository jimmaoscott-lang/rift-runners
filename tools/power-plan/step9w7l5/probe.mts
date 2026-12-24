// probe.mts PLAN DIFF H [WAVES]: one seed; which towers were bought and when, and the Overlord's health over time. Lab only.
import * as fs from 'fs';
import { apply } from './setup.mts';
const root = process.env.ROOT || '/home/claude/tests/scratch';
const [planPath, diff, h, waves] = process.argv.slice(2);
await apply(root, waves || './waves_draft.json');
const S: any = await import(`${root}/src/balance/sim.ts`);
const PLAN = JSON.parse(fs.readFileSync(planPath, 'utf8'));
const sim: any = new S.__Sim({ levelId: 'w7-l5', difficulty: diff, towerPlan: PLAN, readingAccuracy: Number(process.env.ACC || 0.95), dt: 0.05, seed: Number(process.env.SEED || 1), readMode: 'speak', playBonusSurge: false, maxWaves: 25, strictBuildOrder: false, validatePlacement: true, useHeroPowers: true, buyDuringWaves: true, spendLeftoverCrystals: true, preservePlanOrder: true, saveHeroPowersForFinal: false, overrideBalanceScale: Number(h) });
const orig = sim.damageCreature.bind(sim); const onBoss: Record<string, number> = {}; const all: Record<string, number> = {};
sim.damageCreature = (cr: any, dmg: number, opts: any) => { const before = cr.hp; const r = orig(cr, dmg, opts); const t = sim.curDef?.type || 'other'; const d = Math.max(0, before - Math.max(0, cr.hp)); all[t] = (all[t] || 0) + d; if (cr.type === 'vaultkeeper') { onBoss[t] = (onBoss[t] || 0) + d; (globalThis as any).__bossMax = cr.maxHp; (globalThis as any).__bossS = cr.s; const g = globalThis as any; g.__t0 ??= sim.simClock; g.__t1 = sim.simClock; } return r; };
const r = sim.run();
const bought = sim.defenders.map((d: any) => `${d.type}:L${d.level}${d.spec || ''}`).join(' ');
console.log(JSON.stringify({ bossMax: Math.round((globalThis as any).__bossMax), bossS: (globalThis as any).__bossS, bossSeconds: Math.round((globalThis as any).__t1 - (globalThis as any).__t0), crystals: Math.round(sim.crystals), win: r.win, anchor: r.finalAnchor, waves: r.waves.length, onBoss: Object.fromEntries(Object.entries(onBoss).map(([k, v]) => [k, Math.round(v)])), bought, leaked: Object.fromEntries(Object.entries<any>(r.leakedByType).map(([k, v]) => [k, v.count])) }));
