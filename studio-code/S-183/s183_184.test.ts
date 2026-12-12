// Tests for S-183 (Tide Mortar, healer rule, Siren, Tide Runner, Intel, Spanish, Lab lists) and S-184 (waves and
// health). Claude's test, not copied into the Studio. Run from the Studio root after copying it to tools/:
//   WAVES=<rift-runners>/tools/power-plan/step8w4l3/waves_draft.json node_modules/.bin/tsx tools/s183_184.test.ts
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
const L: any = await import('../src/data/level1');
const SIM: any = await import('../src/balance/sim');
const BOT: any = await import('../src/balance/bot');
const TP: any = await import('../src/balance/testPlans');
const PD: any = await import('../src/balance/planned/plannedDefs');
const PC: any = await import('../src/balance/planned/plannedCreatures');
const PL: any = await import('../src/balance/planned/plannedLevels');
const IN: any = await import('../src/data/intel');
const ES: any = await import('../src/data/ellSpanish');
let n = 0;
function ok(name: string, fn: () => void) { fn(); n++; console.log('PASS ' + name); }
const lv = L.LEVELS['w4-l3'];

ok('S-183: Tide Mortar numbers equal the planned data; ground only, physical, ember shot; Cluster locked (World 5); card text', () => {
  const h = L.DEFENDERS.mortar, p = PD.PLANNED_DEFENDERS.mortar;
  assert.equal(h.name, 'Tide Mortar');
  assert.equal(h.cost, p.cost); assert.deepEqual(h.up, p.up);
  assert.deepEqual(h.levels, p.levels);
  assert.deepEqual(h.spec.a.stats, p.spec.a.stats); assert.deepEqual(h.spec.b.stats, p.spec.b.stats);
  assert.equal(h.spec.a.cost, p.spec.a.cost); assert.equal(h.spec.b.cost, p.spec.b.cost);
  assert.equal(h.behavior, p.behavior); assert.equal(h.damageType, p.damageType); assert.equal(h.groundOnly, true);
  assert.equal(h.desc, 'Lobs a heavy shell a long way. The blast hits a whole group. Cannot hit fliers.');
  assert.equal(h.spec.b.name, 'Siege Mortar'); assert.equal(h.spec.b.desc, 'One huge shell. Slower, but it hits very hard.');
  assert.equal(h.spec.a.name, 'Cluster Mortar');
  assert.deepEqual(lv.lockedSpecs, { harpoon: 'a', laser: 'a', mortar: 'a' });
  assert.equal(L.specOpensLabel(lv, 'mortar', 'a'), 'Opens in World 5');
  assert.equal(L.specOpensLabel(lv, 'mortar', 'b'), null);
  assert.deepEqual(lv.defenders, [...L.LEVELS['w4-l2'].defenders, 'mortar']);
  assert.ok(ES.SPANISH_DEFENDERS.mortar.nameEs && ES.SPANISH_DEFENDERS.mortar.spec.b.descEs);
});
ok('S-183: Siren and Tide Runner equal the planned data (the Siren heals by the Weaver rule); Intel in English and Spanish', () => {
  const r = { ...PC.PLANNED_CREATURES.tiderunner }; delete r.first;
  assert.deepEqual(L.CREATURES.tiderunner, r);
  const s = { ...PC.PLANNED_CREATURES.siren }; delete s.first; delete s.healer; delete s.healRadius;
  const g = { ...L.CREATURES.siren }; delete g.healer;
  assert.deepEqual(g, s);
  assert.ok(L.isHealer('siren', L.CREATURES.siren) && L.isHealer('weaver', L.CREATURES.weaver));
  assert.ok(!L.isHealer('tiderunner', L.CREATURES.tiderunner));
  assert.deepEqual({ ...L.HEALER_RULES }, { firstPulse: 2.4, every: 3.4, range: 2.9, count: 3, healShare: 0.14, minHeal: 8, shieldSeconds: 3 });
  assert.equal(IN.CREATURE_INTEL.siren.does, 'Its song heals the creatures near it and shields them for a moment.');
  assert.equal(IN.CREATURE_INTEL.tiderunner.beats, 'Catch it with Tesla, flame or a wide blast.');
  for (const c of ['siren', 'tiderunner']) assert.ok(IN.CREATURE_INTEL[c].esDoes && IN.CREATURE_INTEL[c].esBeats, c);
});
ok('S-183: Power Plan keeps the planned Mortar; no built level is missing Intel; Lab lists', () => {
  assert.ok(!PL.BUILT_AT_PLAN_LOCK.includes('mortar'));
  assert.ok(PL.buildPowerPlanDefenders(true).mortar);
  for (const id of L.LEVEL_ORDER) assert.deepEqual(TP.missingIntel(id), [], id);
});
const plan = (lid: string, defs: string[]) => {
  const spots = BOT.samplePlacementSpots(lid, 60).filter((s: any) => s.kind === 'tower');
  return defs.map((t, i) => ({ type: t, position: { u: spots[i * 3].u, v: spots[i * 3].v }, buyBeforeWave: 1, upgrades: [] }));
};
const run = (lid: string, towers: string[], seed = 4242) => SIM.simulateBattle({ levelId: lid, difficulty: 'normal', towerPlan: plan(lid, towers),
  readingAccuracy: 0.85, dt: 0.05, seed, readMode: 'speak', playBonusSurge: false, maxWaves: 7, strictBuildOrder: false,
  validatePlacement: true, useHeroPowers: false, buyDuringWaves: true, spendLeftoverCrystals: false, preservePlanOrder: true });
ok('S-183: the Lab Mortar does damage (ground only is the Lab's groundOnly rule)', () => {
  const a = run('w4-l3', ['mortar', 'mortar', 'tesla', 'mortar', 'flak']);
  const dmg = a.combatReport?.damageByWeapon?.mortar || 0;
  assert.ok(dmg > 0, 'mortar did no damage');
  console.log('  mortar damage', Math.round(dmg), 'won', a.won);
});
ok('S-184: waves equal the brief file, health, start 580; both rifts from Wave 1; new creatures alone first', () => {
  assert.equal(lv.startCrystals, 580);
  assert.deepEqual(lv.balance, { easy: 0.24, normal: 0.32, hard: 0.285, expert: 0.285 });
  assert.equal(lv.wavesByDifficulty, undefined);
  assert.equal(lv.countScale, undefined);
  assert.equal(lv.waves.length, 7);
  assert.deepEqual(lv.waves.map((w: any) => w.label), ['intro', 'intro', 'normal', 'test', 'normal', 'spike', 'spike']);
  assert.ok(lv.waves.every((w: any) => w.groups.every((g: any) => g.path === 'both')));
  const w1 = lv.waves[0].groups, w2 = lv.waves[1].groups;
  assert.deepEqual([w1[w1.length - 1].type, w1[w1.length - 1].count], ['siren', 1]);
  assert.deepEqual([w2[w2.length - 1].type, w2[w2.length - 1].count], ['tiderunner', 1]);
  assert.ok(!w1.slice(0, -1).some((g: any) => g.type === 'siren' || g.type === 'tiderunner'));
  assert.ok(!w2.slice(0, -1).some((g: any) => g.type === 'tiderunner'));
  if (process.env.WAVES) {
    const f = JSON.parse(fs.readFileSync(process.env.WAVES, 'utf8'));
    assert.deepEqual(JSON.parse(JSON.stringify(lv.waves)), f.waves);
    assert.deepEqual(lv.balance, f.balance);
  }
  for (const w of lv.waves) for (const g of w.groups) assert.ok(L.CREATURES[g.type], g.type);
});
ok('nothing before W4-L3 moved: no earlier level has the Mortar or the new creatures; W4-L2 waves and health as before', () => {
  for (const id of L.LEVEL_ORDER.filter((x: string) => x !== 'w4-l3')) {
    const x = L.LEVELS[id];
    assert.ok(!x.defenders.includes('mortar'), id);
    for (const w of [x.waves, ...Object.values(x.wavesByDifficulty || {})].flat())
      for (const g of (w as any).groups) assert.ok(g.type !== 'siren' && g.type !== 'tiderunner', id);
  }
  assert.deepEqual(L.LEVELS['w4-l2'].balance, { easy: 0.25, normal: 0.33, hard: 0.285, expert: 0.29 });
  assert.equal(L.LEVELS['w4-l2'].waves.length, 7);
});
console.log(`${n} of ${n} passed`);
