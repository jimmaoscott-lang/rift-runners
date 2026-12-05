// Probe: Grounding Nets and Overcharge armor pierce actually fire in the scratch sim.
import { simulateBattle } from './scratch/src/balance/sim';
import { CREATURES } from './scratch/src/data/level1';
import * as fs from 'fs';
const g: any[] = JSON.parse(fs.readFileSync('/home/claude/rift-runners/tools/studio-tests/golden_9fe0712.json', 'utf8'));
const base = g.find((e) => e.levelId === 'w2-l5' && e.diff === 'hard' && e.name === 'best').plan;
for (const spec of ['a', 'b']) {
  const plan = JSON.parse(JSON.stringify(base));
  plan.push({ id: 'n1', type: 'net', position: plan[0].position, buyBeforeWave: 1, upgrades: [{ level: 2, buyBeforeWave: 1 }, { level: 3, buyBeforeWave: 2 }, { spec, buyBeforeWave: 2 }] });
  plan[0].position = plan[1].position; // move first tower so net has its spot
  (globalThis as any).__G = 0;
  const r = simulateBattle({ levelId: 'w4-l5' as any, difficulty: 'hard' as any, towerPlan: plan, readingAccuracy: 0.8 as any, seed: 3 });
  console.log('net spec', spec, 'grounds', (globalThis as any).__G, 'win', r.win, 'anchor', r.finalAnchor, 'waves', r.wavesCleared);
}
// armor pierce: Overcharge vs Chain on an armored creature list
console.log('armored fliers in W4:', Object.entries(CREATURES as any).filter(([k, c]: any) => c.flying && c.armor).map(([k, c]: any) => k + ':' + c.armor).join(' '));
