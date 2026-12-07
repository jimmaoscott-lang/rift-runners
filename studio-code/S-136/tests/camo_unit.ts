// S-136 camo unit test. Run from tests/: tsx camo_unit.ts   (works on the patched copy; on the base copy it shows "before").
// Synthetic level = World 3 Level 4 with one test wave. 'lens' and 'miststalker' come from the Lab-only planned files
// (test-only wiring, not in src).
import { __Sim } from './scratch/src/balance/sim';
import * as simMod from './scratch/src/balance/sim';
import { samplePlacementSpots } from './scratch/src/balance/bot';
import { LEVELS } from './scratch/src/data/level1';
import { PLANNED_DEFENDERS } from './scratch/src/balance/planned/plannedDefs';
import { PLANNED_CREATURES } from './scratch/src/balance/planned/plannedCreatures';

const base: any = (LEVELS as any)['w3-l4'];
const mk = (groups: any[]): any => ({ ...base, defenders: [...base.defenders, 'lens'], waves: [{ hp: 1, groups }], wavesByDifficulty: undefined, countScale: undefined, minWaves: 1, startCrystals: 5000 });
const extraDefenders: any = { lens: PLANNED_DEFENDERS.lens };
const extraCreatures: any = { miststalker: PLANNED_CREATURES.miststalker,
  // decoy = a visible (non-camo) creature that walks with the stalkers, so splash and chain have something to aim at
  decoy: { ...PLANNED_CREATURES.miststalker, id: 'decoy', name: 'Decoy', camo: false, hp: 400 } };
const spots = samplePlacementSpots('w3-l4' as any, 50, mk([]));
const tower = spots.filter((s) => s.kind === 'tower').sort((a, b) => b.coverage - a.coverage);
const trail = spots.filter((s) => s.kind === 'trail').sort((a, b) => b.coverage - a.coverage);
const pos = (s: any) => (s.padId ? s.padId : { u: s.u, v: s.v });
// Spread picks so they do not overlap (48 px minimum).
const far = (list: any[], n: number, used: any[] = []) => { const out: any[] = []; for (const s of list) { if ([...used, ...out].every((o) => Math.hypot(o.x - s.x, o.y - s.y) >= 60)) out.push(s); if (out.length === n) break; } return out; };
const archerSpots = far(tower, 3);
const lensSpot = far(tower, 1, archerSpots.slice(0, 1))[0] ?? tower[0];
const item = (type: string, s: any, extra: any = {}): any => ({ type, position: pos(s), buyBeforeWave: 1, upgrades: [], ...extra });
const stalkers = (n: number) => ({ type: 'miststalker', count: n, gap: 1.2 });

function run(label: string, groups: any[], plan: any[], seed = 5) {
  const lvl = mk(groups);
  const sim: any = new __Sim({ levelId: 'w3-l4', difficulty: 'normal', towerPlan: plan, readingAccuracy: 1, dt: 0.05, seed, readMode: 'tap',
    useHeroPowers: false, buyDuringWaves: false, validatePlacement: false, extraLevel: lvl, extraDefenders, extraCreatures, maxWaves: 1 } as any);
  // Count every damage call on a stalker, by the defender that made it (curDef), so splash/trail/chain are visible.
  const stalkerHits: Record<string, number> = {};
  const orig = sim.damageCreature.bind(sim);
  sim.damageCreature = (cr: any, d: number, o: any) => {
    if (cr.type === 'miststalker' && cr.alive) { const w = sim.curDef?.type ?? 'none'; stalkerHits[w] = (stalkerHits[w] || 0) + 1; }
    return orig(cr, d, o);
  };
  const r: any = sim.run();
  const leaks = (t: string) => r.leakedByType?.[t]?.count ?? 0;
  console.log(`${label.padEnd(40)} stalkerLeaks=${String(leaks('miststalker')).padStart(2)} decoyLeaks=${String(leaks('decoy')).padStart(2)} kills=${String(r.totalKills).padStart(2)} stalkerHitsBy=${JSON.stringify(stalkerHits)}`);
  return { r, leaks, hits: stalkerHits };
}

console.log('camoVisible exported:', typeof (simMod as any).camoVisible);
const A = archerSpots.map((s) => item('archer', s));
const N = 8;
console.log('--- 1. archers only vs 8 stalkers');
const a1 = run('3 archers, no lens', [stalkers(N)], A);
const a2 = run('3 archers + Lens at best-coverage spot', [stalkers(N)], [...A, item('lens', lensSpot)]);
console.log('--- 2. trail defenders still hit hidden stalkers (spike pit, golem)');
const t1 = run('spike pit alone', [stalkers(N)], [item('spike', trail[0])]);
const g1 = run('golem alone', [stalkers(N)], [item('golem', trail[0])]);
console.log('--- 3. splash: ember cannon vs decoys + stalkers in one pack');
const mix = [{ type: 'decoy', count: 6, gap: 1.2 }, { type: 'miststalker', count: 6, gap: 1.2, delay: 0.6 }];
const e0 = run('ember alone, stalkers only', [stalkers(N)], [item('ember', tower[0])]);
const e1 = run('ember alone, decoys + stalkers mixed', mix, [item('ember', tower[0])]);
console.log('--- 4. chain: tesla vs decoys + stalkers mixed');
const c1 = run('tesla alone, decoys + stalkers mixed', mix, [item('tesla', tower[0])]);
const c0 = run('tesla alone, stalkers only', [stalkers(N)], [item('tesla', tower[0])]);
console.log('--- 5. rail');
const r1 = run('rail alone, stalkers only', [stalkers(N)], [item('rail', tower[0])]);
const r2 = run('rail + Lens, stalkers only', [stalkers(N)], [item('rail', tower[0]), item('lens', lensSpot)]);

const ok = (c: boolean, m: string) => { console.log((c ? 'PASS ' : 'FAIL ') + m); if (!c) process.exitCode = 1; };
const h = (x: any, k: string) => x.hits[k] ?? 0;
if ((simMod as any).camoVisible) {
  ok(h(a1, 'archer') === 0 && a1.leaks('miststalker') === N, 'archers alone: 0 hits on stalkers, all leak');
  ok(h(a2, 'archer') > 0 && a2.leaks('miststalker') < N, 'archers + Lens: archers hit stalkers, fewer leaks');
  ok(h(t1, 'spike') > 0, 'spike pit hits hidden stalkers');
  ok(h(g1, 'golem') > 0, 'golem hits hidden stalkers');
  ok(Object.keys(e0.hits).length === 0 && e0.leaks('miststalker') === N, 'ember alone, stalkers only: nothing');
  ok(h(e1, 'ember') > 0, 'ember splash from a shot aimed at an imp reaches stalkers');
  ok(Object.keys(c1.hits).length === 0, 'tesla chain never jumps to a stalker');
  ok(Object.keys(c0.hits).length === 0, 'tesla alone vs stalkers only: nothing');
  ok(h(r1, 'rail') === 0 && h(r2, 'rail') > 0, 'rail needs a Lens');
}
