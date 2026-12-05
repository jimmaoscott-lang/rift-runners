// Robot fix plan step 6: win and Anchor curve over creature health for fixed golden plans, spread off vs on.
// env CELLS (level:diff:name list), SEEDS count, GRID (comma list of multipliers on the level's health), HPSPREAD
import * as fs from 'fs';
import { simulateBattle } from './scratch/src/balance/sim';
import { TARGET_ACCURACY_BY_DIFF } from './scratch/src/balance/labTypes';
import { LEVELS } from './scratch/src/data/level1';
const saved = JSON.parse(fs.readFileSync('/home/claude/rift-runners/tools/studio-tests/golden_b046104.json', 'utf8'));
const cells = (process.env.CELLS || '').split(',');
const nSeeds = Number(process.env.SEEDS || 16);
const grid = (process.env.GRID || '0.8,0.85,0.9,0.95,1,1.05,1.1,1.15,1.2,1.25,1.3').split(',').map(Number);
for (const c of cells) {
  const [levelId, diff, name] = c.split(':');
  const g = saved.find((x: any) => x.levelId === levelId && x.diff === diff && x.name.startsWith(name));
  const L: any = (LEVELS as any)[levelId];
  const base = L.balance?.[diff] ?? 1;
  const acc = (TARGET_ACCURACY_BY_DIFF as any)[diff];
  const row: string[] = [];
  for (const k of grid) {
    let w = 0, a = 0; const ends = new Set<number>();
    for (let i = 0; i < nSeeds; i++) {
      const r: any = simulateBattle({ levelId, difficulty: diff, towerPlan: g.plan, readingAccuracy: acc, dt: 0.05, seed: 7001 + i * 7919, readMode: 'speak',
        playBonusSurge: false, maxWaves: 25, strictBuildOrder: false, validatePlacement: true, useHeroPowers: true, overrideBalanceScale: base * k,
        buyDuringWaves: true, spendLeftoverCrystals: true, preservePlanOrder: true, saveHeroPowersForFinal: g.save } as any);
      if (r.win) w++; a += r.finalAnchor / L.anchor; ends.add(Math.round(r.finalAnchor));
    }
    row.push(`${k}:${Math.round(100 * w / nSeeds)}/${Math.round(100 * a / nSeeds)}d${ends.size}`);
  }
  console.log(`${levelId} ${diff} ${name} sp${process.env.HPSPREAD || 0} | ${row.join(' ')}`);
}
