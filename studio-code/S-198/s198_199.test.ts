// Tests for S-198 (Poison Fog, Barnacle Brute, Jelly Drifter, the zap rule, Intel, Spanish, Lab lists) and S-199
// (Barnacle Wreck's waves and health). Claude's test, not copied into the Studio. Run from the Studio root after
// copying it to tools/:
//   WAVES=<rift-runners>/tools/power-plan/step8w4l4/waves_draft.json HEALTH=e,n,h,x node_modules/.bin/tsx tools/s198_199.test.ts
// (HEALTH: S-199's four health numbers; without it the file's.)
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
const lv = L.LEVELS['w4-l4'];
const r1 = (x: number) => Math.round(x * 10) / 10;

ok('S-198: Poison Fog is the planned tower with damage x0.7; trail, ground only, acid, Spike Pit fight; at most 2; both specialties open; card text', () => {
  const h = L.DEFENDERS.fog, p = PD.PLANNED_DEFENDERS.fog;
  assert.equal(h.name, 'Poison Fog'); assert.equal(h.kind, 'trail');
  assert.equal(h.cost, p.cost); assert.deepEqual(h.up, p.up);
  for (let i = 0; i < 3; i++) {
    assert.equal(h.levels[i].dps, r1(p.levels[i].dps * 0.7), 'level ' + (i + 1));
    assert.equal(h.levels[i].radius, p.levels[i].radius); assert.equal(h.levels[i].armorShred, p.levels[i].armorShred);
  }
  for (const k of ['a', 'b']) {
    assert.equal(h.spec[k].stats.dps, r1(p.spec[k].stats.dps * 0.7), k);
    assert.equal(h.spec[k].stats.radius, p.spec[k].stats.radius); assert.equal(h.spec[k].stats.armorShred, p.spec[k].stats.armorShred);
    assert.equal(h.spec[k].cost, p.spec[k].cost); assert.equal(h.spec[k].name, p.spec[k].name);
  }
  assert.equal(h.behavior, 'spike'); assert.equal(h.damageType, 'acid'); assert.equal(h.groundOnly, true);
  assert.equal(SIM.DEFENDER_FIELD_LIMITS.fog, 2);
  assert.equal(h.desc, 'Sits on the road. Creatures in the fog take damage, lose their armor and cannot heal. At most 2.');
  assert.equal(h.spec.a.desc, 'A wider cloud.'); assert.equal(h.spec.b.desc, 'Eats armor longer and hits harder.');
  assert.equal(L.specOpensLabel(lv, 'fog', 'a'), null); assert.equal(L.specOpensLabel(lv, 'fog', 'b'), null);
  assert.deepEqual(lv.lockedSpecs, { harpoon: 'a', laser: 'a', mortar: 'a' });
  assert.deepEqual(lv.defenders, [...L.LEVELS['w4-l3'].defenders, 'fog']);
  assert.ok(ES.SPANISH_DEFENDERS.fog.nameEs && ES.SPANISH_DEFENDERS.fog.spec.a.descEs && ES.SPANISH_DEFENDERS.fog.spec.b.descEs);
});
ok('S-198: Barnacle Brute and Jelly Drifter equal the planned data; zap rule; Intel in English and Spanish', () => {
  for (const c of ['barnaclebrute', 'jellydrifter']) {
    const p = { ...PC.PLANNED_CREATURES[c] }; delete p.first;
    assert.deepEqual(L.CREATURES[c], p, c);
    assert.ok(IN.CREATURE_INTEL[c].does && IN.CREATURE_INTEL[c].beats && IN.CREATURE_INTEL[c].esDoes && IN.CREATURE_INTEL[c].esBeats, c);
  }
  assert.ok(L.zapCannotHurt(L.CREATURES.jellydrifter));
  for (const c of Object.keys(L.CREATURES).filter((k) => k !== 'jellydrifter')) assert.ok(!L.zapCannotHurt(L.CREATURES[c]), c);
  assert.equal(IN.CREATURE_INTEL.jellydrifter.does, 'It floats over the road. Zap does nothing to it.');
  assert.equal(IN.CREATURE_INTEL.barnaclebrute.beats, 'Fire, acid or Poison Fog stop the healing. Fog also takes off its shell.');
});
ok('S-198: Power Plan keeps the planned Fog; no built level is missing Intel', () => {
  assert.ok(!PL.BUILT_AT_PLAN_LOCK.includes('fog'));
  assert.ok(PL.buildPowerPlanDefenders(true).fog);
  for (const id of L.LEVEL_ORDER) assert.deepEqual(TP.missingIntel(id), [], id);
});
const plan = (lid: string, defs: string[]) => {
  const spots = BOT.samplePlacementSpots(lid, 60);
  const tw = spots.filter((s: any) => s.kind === 'tower'), tr = spots.filter((s: any) => s.kind === 'trail');
  let a = 0, b = 0;
  return defs.map((t) => { const s = L.DEFENDERS[t].kind === 'trail' ? tr[(b++) * 4] : tw[(a++) * 3];
    return { type: t, position: { u: s.u, v: s.v }, buyBeforeWave: 1, upgrades: [] }; });
};
const run = (lid: string, towers: string[], seed = 4242) => SIM.simulateBattle({ levelId: lid, difficulty: 'normal', towerPlan: plan(lid, towers),
  readingAccuracy: 0.85, dt: 0.05, seed, readMode: 'speak', playBonusSurge: false, maxWaves: 3, strictBuildOrder: false,
  validatePlacement: true, useHeroPowers: false, buyDuringWaves: true, spendLeftoverCrystals: false, preservePlanOrder: true });
const withWaves = (groups: any[], fn: () => void) => {
  const keep = lv.waves; lv.waves = [1, 2, 3].map(() => ({ hp: 1, label: 'normal', groups }));
  try { fn(); } finally { lv.waves = keep; }
};
ok('S-198 Lab: a Tesla does no damage to Jelly Drifters and still zaps Reef Crabs; the Fog damages Brutes', () => {
  withWaves([{ type: 'jellydrifter', count: 8, gap: 1, path: 'both' }], () => {
    const a = run('w4-l4', ['tesla', 'tesla', 'tesla']);
    assert.equal(a.combatReport?.damageByWeapon?.tesla || 0, 0, 'tesla hurt a jelly');
  });
  withWaves([{ type: 'reefcrab', count: 8, gap: 1, path: 'both' }], () => {
    const a = run('w4-l4', ['tesla', 'tesla', 'tesla']);
    assert.ok((a.combatReport?.damageByWeapon?.tesla || 0) > 0, 'tesla did nothing to crabs');
  });
  withWaves([{ type: 'barnaclebrute', count: 6, gap: 2, path: 'both' }], () => {
    const a = run('w4-l4', ['fog', 'fog', 'archer', 'archer']);
    const d = a.combatReport?.damageByWeapon?.fog || 0;
    assert.ok(d > 0, 'fog did nothing'); console.log('  fog damage', Math.round(d));
  });
});
ok('S-199: waves equal the brief file, health, start 580; both rifts from Wave 1; new creatures alone first', () => {
  assert.equal(lv.startCrystals, 580);
  assert.equal(lv.wavesByDifficulty, undefined); assert.equal(lv.countScale, undefined);
  assert.equal(lv.waves.length, 7);
  assert.deepEqual(lv.waves.map((w: any) => w.label), ['intro', 'intro', 'normal', 'test', 'normal', 'spike', 'spike']);
  assert.ok(lv.waves.every((w: any) => w.groups.every((g: any) => g.path === 'both')));
  const last = (w: any) => w.groups[w.groups.length - 1];
  assert.deepEqual([last(lv.waves[0]).type, last(lv.waves[0]).count], ['barnaclebrute', 1]);
  assert.deepEqual([last(lv.waves[1]).type, last(lv.waves[1]).count], ['jellydrifter', 1]);
  assert.deepEqual([last(lv.waves[2]).type, last(lv.waves[2]).count], ['miststalker', 1]);
  assert.ok(!lv.waves[0].groups.slice(0, -1).some((g: any) => g.type === 'barnaclebrute'));
  assert.ok(!lv.waves.slice(0, 2).some((w: any) => w.groups.slice(0, -1).some((g: any) => g.type === 'jellydrifter')));
  if (process.env.WAVES) {
    const f = JSON.parse(fs.readFileSync(process.env.WAVES, 'utf8'));
    assert.deepEqual(JSON.parse(JSON.stringify(lv.waves)), f.waves);
    const h = process.env.HEALTH ? process.env.HEALTH.split(',').map(Number) : null;
    assert.deepEqual(lv.balance, h ? { easy: h[0], normal: h[1], hard: h[2], expert: h[3] } : f.balance);
  }
});
ok('nothing before W4-L4 moved: no earlier level has the Fog or the new creatures; Siren Reef as closed', () => {
  for (const id of L.LEVEL_ORDER.filter((x: string) => x !== 'w4-l4')) {
    const x = L.LEVELS[id];
    assert.ok(!x.defenders.includes('fog'), id);
    for (const w of [x.waves, ...Object.values(x.wavesByDifficulty || {})].flat())
      for (const g of (w as any).groups) assert.ok(g.type !== 'barnaclebrute' && g.type !== 'jellydrifter', id);
  }
  assert.deepEqual(L.LEVELS['w4-l3'].balance, { easy: 0.24, normal: 0.32, hard: 0.285, expert: 0.285 });
});
console.log(`${n} of ${n} passed`);
