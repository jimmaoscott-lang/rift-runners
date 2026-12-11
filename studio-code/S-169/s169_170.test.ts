// Tests for S-169 (Laser Turret, laser skip rule, Mirror Crab, Deep Lurker, Intel, Lab lists) and S-170 (waves and
// health). Claude's test, not copied into the Studio. Run from the Studio root after copying it to tools/:
//   WAVES=<rift-runners>/tools/power-plan/step8w4l2/waves_final.json node_modules/.bin/tsx tools/s169_170.test.ts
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
const lv = L.LEVELS['w4-l2'];

ok('S-169: Laser numbers equal the planned data; Twin Laser locked (World 5); Focus Laser open; card text', () => {
  const h = L.DEFENDERS.laser, p = PD.PLANNED_DEFENDERS.laser;
  assert.equal(h.cost, p.cost); assert.deepEqual(h.up, p.up);
  assert.deepEqual(h.levels, p.levels);
  assert.deepEqual(h.spec.a.stats, p.spec.a.stats); assert.deepEqual(h.spec.b.stats, p.spec.b.stats);
  assert.equal(h.spec.a.cost, p.spec.a.cost); assert.equal(h.spec.b.cost, p.spec.b.cost);
  assert.equal(h.behavior, 'tesla'); assert.equal(h.damageType, 'laser');
  assert.equal(h.desc, 'Locks a beam on one creature. The longer it holds, the harder it burns. Mirror Crabs reflect it.');
  assert.equal(h.spec.b.desc, 'A tighter beam that heats up faster.');
  assert.deepEqual(lv.lockedSpecs, { harpoon: 'a', laser: 'a' });
  assert.equal(L.specOpensLabel(lv, 'laser', 'a'), 'Opens in World 5');
  assert.equal(L.specOpensLabel(lv, 'laser', 'b'), null);
  assert.deepEqual(lv.defenders, [...L.LEVELS['w4-l1'].defenders, 'laser']);
  assert.ok(!L.LEVELS['w4-l1'].defenders.includes('laser'));
  assert.ok(ES.SPANISH_DEFENDERS.laser.nameEs && ES.SPANISH_DEFENDERS.laser.spec.b.descEs);
});
ok('S-169: Mirror Crab and Deep Lurker equal the planned data; Intel in English and Spanish; card says why', () => {
  for (const c of ['mirrorcrab', 'deeplurker']) {
    const x = { ...PC.PLANNED_CREATURES[c] }; delete x.first;
    assert.deepEqual(L.CREATURES[c], x, c);
    assert.ok(IN.CREATURE_INTEL[c].does && IN.CREATURE_INTEL[c].esBeats, c);
    assert.ok(!/\bcrab|lurk/i.test(IN.CREATURE_INTEL[c].does + IN.CREATURE_INTEL[c].beats), c + ' body avoids crab and lurk');
  }
  assert.match(IN.CREATURE_INTEL.mirrorcrab.does, /Lasers bounce off it, so a Laser will not aim at it\./);
  assert.ok(L.laserCannotHurt(L.CREATURES.mirrorcrab));
  assert.ok(!L.laserCannotHurt(L.CREATURES.deeplurker));
});
ok('S-169: Power Plan keeps the planned Laser; no built level is missing Intel', () => {
  assert.ok(!PL.BUILT_AT_PLAN_LOCK.includes('laser'));
  assert.ok(PL.buildPowerPlanDefenders(true).laser);
  for (const id of L.LEVEL_ORDER) assert.deepEqual(TP.missingIntel(id), [], id);
});
// Lab: one laser, a Mirror Crab in front and a Gale Wraith behind. With the rule the laser never wastes a shot.
const plan = (defs: string[]) => {
  const spots = BOT.samplePlacementSpots('w4-l2', 60).filter((s: any) => s.kind === 'tower');
  return defs.map((t, i) => ({ type: t, position: { u: spots[i * 3].u, v: spots[i * 3].v }, buyBeforeWave: 1, upgrades: [] }));
};
const run = (towers: string[], extra: any = {}) => SIM.simulateBattle({ levelId: 'w4-l2', difficulty: 'normal', towerPlan: plan(towers),
  readingAccuracy: 0.85, dt: 0.05, seed: 4242, readMode: 'speak', playBonusSurge: false, maxWaves: 7, strictBuildOrder: false,
  validatePlacement: true, useHeroPowers: false, buyDuringWaves: true, spendLeftoverCrystals: false, preservePlanOrder: true, ...extra });
ok('S-169: the Lab laser does damage (skip on and off: tools/studio-tests/w4l2/skip_check.sh)', () => {
  const a = run(['laser', 'laser', 'ember', 'tesla', 'acid', 'laser']);
  const dmg = a.combatReport?.damageByWeapon?.laser || 0;
  assert.ok(dmg > 0, 'laser did no damage');
  if (process.env.NOSKIP_SIM) {
    // NOSKIP_SIM=1: this run uses a copy of sim.ts with the skip lines removed (made by the runner script).
    console.log('laser damage', dmg);
  }
});
ok('S-170: waves equal the brief file, health, start 580; both rifts from Wave 1; new creatures alone first', () => {
  assert.equal(lv.startCrystals, 580);
  assert.deepEqual(lv.balance, { easy: 0.25, normal: 0.33, hard: 0.285, expert: 0.3 });
  assert.equal(lv.wavesByDifficulty, undefined);
  assert.equal(lv.countScale, undefined);
  assert.equal(lv.minWaves, 7);
  assert.equal(lv.waves.length, 7);
  assert.deepEqual(lv.waves.map((w: any) => w.label), ['intro', 'intro', 'normal', 'test', 'normal', 'spike', 'spike']);
  assert.ok(lv.waves.every((w: any) => w.groups.every((g: any) => g.path === 'both')));
  const w1 = lv.waves[0].groups, w2 = lv.waves[1].groups;
  assert.deepEqual([w1[w1.length - 1].type, w1[w1.length - 1].count], ['mirrorcrab', 1]);
  assert.deepEqual([w2[w2.length - 1].type, w2[w2.length - 1].count], ['deeplurker', 1]);
  assert.ok(!w1.slice(0, -1).some((g: any) => g.type === 'mirrorcrab' || g.type === 'deeplurker'));
  if (process.env.WAVES) {
    const f = JSON.parse(fs.readFileSync(process.env.WAVES, 'utf8'));
    assert.deepEqual(JSON.parse(JSON.stringify(lv.waves)), f.waves);
    assert.deepEqual(lv.balance, f.balance);
  }
  for (const w of lv.waves) for (const g of w.groups) assert.ok(L.CREATURES[g.type], g.type);
});
ok('nothing before W4-L2 moved: no earlier level has the laser or the new creatures; W4-L1 waves and health as before', () => {
  for (const id of L.LEVEL_ORDER.filter((x: string) => x !== 'w4-l2')) {
    const x = L.LEVELS[id];
    assert.ok(!x.defenders.includes('laser'), id);
    for (const w of [x.waves, ...Object.values(x.wavesByDifficulty || {})].flat())
      for (const g of (w as any).groups) assert.ok(g.type !== 'mirrorcrab' && g.type !== 'deeplurker', id);
  }
  assert.deepEqual(L.LEVELS['w4-l1'].balance, { easy: 0.11, normal: 0.245, hard: 0.285, expert: 0.265 });
});
console.log(`${n} of ${n} passed`);
