// towers.mts: every tower the scratch W8-L4 allows: kind, cost (full, with upgrades), reach at Level 3, damage type, behavior,
// whether it can hit fliers (groundOnly / airOnly / hitsAir flags), and its field limit.
import { apply } from './setup.mts';
const root = process.env.ROOT || '/home/claude/lab-w8l4/scratch';
const L: any = await apply(root); const S: any = await import(`${root}/src/balance/sim.ts`);
for (const t of L.LEVELS['w8-l4'].defenders) { const D = L.DEFENDERS[t]; const l3 = D.levels[2] || D.levels[D.levels.length - 1];
  console.log(t.padEnd(12), (D.name || '').padEnd(18), D.kind.padEnd(6), 'cost', String(D.cost).padStart(4), 'full', String(D.cost + (D.up || []).reduce((a: number, b: number) => a + b, 0)).padStart(4), 'reach', String(l3.range ?? '-').padStart(5), 'dmg', String(l3.dmg ?? '-').padStart(6), 'rate', String(l3.rate ?? '-').padStart(5), 'type', String(D.damageType || '-').padEnd(9), 'beh', String(D.behavior || t).padEnd(10), D.groundOnly ? 'GROUND ONLY' : D.airOnly ? 'AIR ONLY' : '', l3.hitsAir ? 'hitsAir' : '', l3.slow ? 'slow ' + l3.slow : '', l3.hold ? 'hold' : '', l3.splash ? 'blast ' + l3.splash : '', D.seesHidden ? 'seesHidden' : '', l3.detect ? 'detect' : '', 'limit', S.DEFENDER_FIELD_LIMITS[t] ?? '-'); }
