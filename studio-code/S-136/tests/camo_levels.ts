import { PLANNED_LEVELS } from './scratch/src/balance/planned/plannedLevels';
import { PLANNED_CREATURES } from './scratch/src/balance/planned/plannedCreatures';
import { PLANNED_DEFENDERS } from './scratch/src/balance/planned/plannedDefs';
import { getLevelWaves } from './scratch/src/data/level1';
const camo = new Set(Object.values(PLANNED_CREATURES).filter((c: any) => c.camo).map((c: any) => c.id));
const det = new Set(Object.values(PLANNED_DEFENDERS).filter((d: any) => d.detects).map((d: any) => d.id));
console.log('camo creatures', [...camo].join(','), '| detecting defenders', [...det].join(','));
for (const [id, L] of Object.entries(PLANNED_LEVELS) as any) {
  for (const diff of ['easy','normal','hard','expert']) {
    let waves: any[]; try { waves = getLevelWaves(L, diff as any); } catch (e) { continue; }
    const hits: Record<string, number> = {};
    waves.forEach((w: any, i: number) => w.groups.forEach((g: any) => { if (camo.has(g.type)) hits[g.type] = (hits[g.type] || 0) + g.count; }));
    const n = Object.keys(hits).length;
    if (n && diff === 'hard') console.log(id, 'camo:', JSON.stringify(hits), 'detectors in list:', L.defenders.filter((d: string) => det.has(d as any)).join(',') || 'NONE');
  }
}
