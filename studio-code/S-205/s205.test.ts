// S-205 test (Claude, Dec 13): the Net Boat and deep water in the Balance Lab. Claude's test, not copied into the Studio.
// Run from the Studio root after copying it to tools/:  node_modules/.bin/tsx tools/s205.test.ts
import assert from 'node:assert/strict';
const L: any = await import('../src/data/level1');
const SIM: any = await import('../src/balance/sim');
const BOT: any = await import('../src/balance/bot');
const PD: any = await import('../src/balance/planned/plannedDefs');
const PL: any = await import('../src/balance/planned/plannedLevels');
const ES: any = await import('../src/data/ellSpanish');
let n = 0;
function ok(name: string, fn: () => void) { fn(); n++; console.log('PASS ' + name); }
const lv = L.LEVELS['w4-l4'];
const MAP_W = 1600, MAP_H = 900;

ok('Net Boat equals the planned Net Launcher (cost, upgrades, ranges, slow, specialties) and is a waterOnly tower, at most 2', () => {
  const h = L.DEFENDERS.net, p = PD.PLANNED_DEFENDERS.net;
  assert.equal(h.name, 'Net Boat'); assert.equal(h.kind, 'tower'); assert.equal(h.waterOnly, true);
  assert.equal(h.cost, p.cost); assert.deepEqual(h.up, p.up);
  for (let i = 0; i < 3; i++) { assert.equal(h.levels[i].range, p.levels[i].range); assert.equal(h.levels[i].slow, p.levels[i].slow); }
  for (const k of ['a', 'b']) { assert.deepEqual(h.spec[k].stats, p.spec[k].stats, k); assert.equal(h.spec[k].cost, p.spec[k].cost); }
  assert.equal(h.spec.a.name, 'Grounding Nets'); assert.equal(h.spec.b.name, 'Barbed Nets');
  assert.equal(h.desc, 'Goes on deep water. Its nets slow creatures. At most 2.');
  assert.equal(h.spec.a.desc, 'Nets pull fliers down to the ground.'); assert.equal(h.spec.b.desc, 'Nets that hurt.');
  assert.equal(SIM.DEFENDER_FIELD_LIMITS.net, 2);
  assert.ok(ES.SPANISH_DEFENDERS.net.nameEs && ES.SPANISH_DEFENDERS.net.descEs && ES.SPANISH_DEFENDERS.net.spec.a.nameEs && ES.SPANISH_DEFENDERS.net.spec.b.descEs);
  assert.ok(L.ALL_DEFENDER_ORDER.includes('net'));
  for (const id of L.LEVEL_ORDER) assert.ok(!L.LEVELS[id].defenders.includes('net'), id + ' must not offer the Net Boat yet');
});
ok('Power Plan keeps the planned Net Launcher', () => {
  assert.ok(!PL.BUILT_AT_PLAN_LOCK.includes('net')); assert.ok(PL.buildPowerPlanDefenders(true).net);
});
const spots = BOT.samplePlacementSpots('w4-l4', 60);
const tw = spots.filter((s: any) => s.kind === 'tower'), tr = spots.filter((s: any) => s.kind === 'trail');
// A test pond: a box 100 x 60 px (+-50, +-30) round the road point at 45% of the first road.
const roadPt = (() => { const pts = lv.pathUv; return pts[Math.floor(pts.length * 0.45)]; })();
const pond = { points: [[roadPt[0] - 50 / MAP_W, roadPt[1] - 30 / MAP_H], [roadPt[0] + 50 / MAP_W, roadPt[1] - 30 / MAP_H], [roadPt[0] + 50 / MAP_W, roadPt[1] + 30 / MAP_H], [roadPt[0] - 50 / MAP_W, roadPt[1] + 30 / MAP_H]], label: 'test pond' };
const POND = { u: roadPt[0], v: roadPt[1] };
const run = (towers: any[], diff = 'easy', waves = 2) => SIM.simulateBattle({ levelId: 'w4-l4', difficulty: diff, towerPlan: towers,
  readingAccuracy: 0.85, dt: 0.05, seed: 4242, readMode: 'speak', playBonusSurge: false, maxWaves: waves, strictBuildOrder: false,
  validatePlacement: true, useHeroPowers: false, buyDuringWaves: true, spendLeftoverCrystals: false, preservePlanOrder: true });
const land = (type: string, i: number) => ({ type, position: { u: tw[i * 3].u, v: tw[i * 3].v }, buyBeforeWave: 1, upgrades: [] as any[] });
const boat = (spec: string | null, at = POND) => ({ type: 'net', position: at, buyBeforeWave: 1, upgrades: spec ? [{ spec }] : [] });
const withWorld = (groups: any[], fn: () => void) => {
  const kw = lv.waves, kd = lv.defenders, kp = lv.waterPolys;
  lv.waves = [1, 2].map(() => ({ hp: 1, label: 'normal', groups })); lv.defenders = [...kd, 'net']; lv.waterPolys = [pond];
  try { fn(); } finally { lv.waves = kw; lv.defenders = kd; lv.waterPolys = kp; }
};
const built = (r: any) => Object.keys(r.combatReport?.crystalsSpentByWeapon || {});
const dmg = (r: any, k: string) => r.combatReport?.damageByWeapon?.[k] || 0;
const sup = (r: any, k: string) => r.combatReport?.supportByWeapon?.[k] || 0;

ok('Lab: a Net Boat is built on the water and refused on land; an ordinary tower is refused on the water', () => {
  withWorld([{ type: 'reefcrab', count: 6, gap: 1, path: 0 }], () => {
    assert.ok(sup(run([boat(null), land('archer', 0)]), 'net') > 0, 'boat on water should slow crabs');
    assert.equal(sup(run([boat(null, { u: tw[5].u, v: tw[5].v }), land('archer', 0)]), 'net'), 0, 'boat on land must be refused');
    const r = run([{ type: 'archer', position: POND, buyBeforeWave: 1, upgrades: [] }]);
    assert.ok(!built(r).includes('archer') || (r.combatReport.crystalsSpentByWeapon.archer || 0) === 0, 'archer in water must be refused');
  });
});
ok('Lab: Grounding Nets bring Pirate Wraiths down so a Flamethrower hits them; without the boat it never does', () => {
  withWorld([{ type: 'piratewraith', count: 6, gap: 1.5, path: 0 }], () => {
    const withNet = run([boat('a'), land('flame', 0), land('flame', 1)]);
    const noNet = run([land('flame', 0), land('flame', 1)]);
    console.log('  flame damage with Grounding Nets', Math.round(dmg(withNet, 'flame')), 'without', Math.round(dmg(noNet, 'flame')));
    assert.ok(dmg(withNet, 'flame') > 0, 'flame should hit grounded wraiths');
    assert.equal(dmg(noNet, 'flame'), 0, 'flame can not hit fliers');
  });
});
ok('Lab: Barbed Nets do 10 damage a second to netted creatures; the plain boat does none', () => {
  withWorld([{ type: 'reefcrab', count: 6, gap: 1, path: 0 }], () => {
    const b = run([boat('b')]); const plain = run([boat(null)]);
    console.log('  barbed damage', Math.round(dmg(b, 'net')), 'plain', Math.round(dmg(plain, 'net')));
    assert.ok(dmg(b, 'net') > 20); assert.equal(dmg(plain, 'net'), 0);
  });
});
ok('the robot never samples a tower spot in deep water (control: the spot is legal without the pond)', () => {
  const c = tw[10]; const cx = c.u * MAP_W, cy = c.v * MAP_H;
  const near = (x: any) => Math.abs(x.u * MAP_W - cx) < 44 && Math.abs(x.v * MAP_H - cy) < 44;
  const before = BOT.samplePlacementSpots('w4-l4', 400).filter((x: any) => x.kind === 'tower' && near(x));
  assert.ok(before.length > 0, 'control: expected a legal spot there');
  const kp = lv.waterPolys;
  lv.waterPolys = [{ points: [[(cx - 60) / MAP_W, (cy - 40) / MAP_H], [(cx + 60) / MAP_W, (cy - 40) / MAP_H], [(cx + 60) / MAP_W, (cy + 40) / MAP_H], [(cx - 60) / MAP_W, (cy + 40) / MAP_H]] }];
  try {
    const after = BOT.samplePlacementSpots('w4-l4', 400).filter((x: any) => x.kind === 'tower' && near(x));
    assert.equal(after.length, 0, 'spots still inside the pond');
  } finally { lv.waterPolys = kp; }
});
ok('the robot leaves the Net Boat alone when the level offers it (no plan it tries has one)', () => {
  withWorld([{ type: 'reefcrab', count: 4, gap: 1, path: 0 }], () => {
    const rep = BOT.runBalanceBot({ levelId: 'w4-l4', difficulty: 'normal', readingAccuracy: 0.85, randomPlans: 200, topK: 5, refineRounds: 1, mutationsPerPlan: 2, wordRollSeeds: 1, seed: 7, maxWaves: 2 });
    const plans = [rep.optimal, rep.good, ...rep.top20, ...rep.randomPlansEvaluated];
    let seen = 0;
    for (const e of plans) for (const t of (e.towerPlan || e.plan || [])) { seen++; assert.notEqual(t.type, 'net'); }
    assert.ok(seen > 50, 'expected to inspect many towers, saw ' + seen);
  });
});
console.log(`${n} of ${n} passed`);
