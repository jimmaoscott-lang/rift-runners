// Tests for S-161 (two roads in the Balance Lab), S-163 (Harpoon, creatures, World 4 rules, Lab lists) and S-164
// (waves and health). Claude's test, not copied into the Studio. Run from the Studio root after copying it to tools/:
//   WAVES=<rift-runners>/tools/power-plan/step8w4/waves_final.json node_modules/.bin/tsx tools/s161_163_164.test.ts
// The S-161 two-road checks need a level with extraPathsUv: Saltglass Shore after S-162.
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
const L: any = await import('../src/data/level1');
const SIM: any = await import('../src/balance/sim');
const BOT: any = await import('../src/balance/bot');
const TP: any = await import('../src/balance/testPlans');
const PD: any = await import('../src/balance/planned/plannedDefs');
const PC: any = await import('../src/balance/planned/plannedCreatures');
const PL: any = await import('../src/balance/planned/plannedLevels');
const BO: any = await import('../src/data/battleOrders');
const IN: any = await import('../src/data/intel');
let n = 0;
function ok(name: string, fn: () => void) { fn(); n++; console.log('PASS ' + name); }
const lv = L.LEVELS['w4-l1'];

ok('S-163: Harpoon numbers equal the planned data; Chain Harpoon locked (World 5); Storm Flak and Firestorm open', () => {
  const h = L.DEFENDERS.harpoon, p = PD.PLANNED_DEFENDERS.harpoon;
  assert.equal(h.cost, p.cost); assert.deepEqual(h.up, p.up);
  assert.deepEqual(h.levels, p.levels);
  assert.deepEqual(h.spec.a.stats, p.spec.a.stats); assert.deepEqual(h.spec.b.stats, p.spec.b.stats);
  assert.equal(h.spec.a.cost, p.spec.a.cost); assert.equal(h.spec.b.cost, p.spec.b.cost);
  assert.equal(h.behavior, 'rail'); assert.equal(h.damageType, 'arrow'); assert.equal(h.airBonus, 1.6);
  assert.deepEqual(L.HARPOON_RULES, { pinSeconds: 1.5, pinCooldown: 4 });
  assert.deepEqual(lv.lockedSpecs, { harpoon: 'a' });
  assert.equal(L.specOpensLabel(lv, 'harpoon', 'a'), 'Opens in World 5');
  assert.equal(L.specOpensLabel(lv, 'flak', 'a'), null);
  assert.equal(L.specOpensLabel(lv, 'flame', 'a'), null);
  assert.equal(lv.defenders[lv.defenders.length - 1], 'harpoon');
  assert.ok(!L.LEVELS['w3-l6'].defenders.includes('harpoon'));
});
ok('S-163: Reef Crab and Gull Swarm equal the planned data; both have Intel (English and Spanish)', () => {
  for (const c of ['reefcrab', 'gullswarm']) {
    const x = { ...PC.PLANNED_CREATURES[c] }; delete x.first;
    assert.deepEqual(L.CREATURES[c], x, c);
    assert.ok(IN.CREATURE_INTEL[c].does && IN.CREATURE_INTEL[c].esBeats, c);
    assert.ok(!/\bcrab\b/i.test(IN.CREATURE_INTEL[c].does + IN.CREATURE_INTEL[c].beats), c + ' body text avoids the word crab');
  }
});
ok('S-163: Power Plan keeps the planned Harpoon (tower order as locked)', () => {
  assert.ok(!PL.BUILT_AT_PLAN_LOCK.includes('harpoon'));
  const d = PL.buildPowerPlanDefenders(true);
  assert.ok(d.harpoon);
});
ok('S-163: every creature in every built level has an Intel entry for the Lab (missing-Intel warning is empty)', () => {
  for (const id of L.LEVEL_ORDER) assert.deepEqual(TP.missingIntel(id), [], id);
  const fake = { ...lv, id: 'zz-test', waves: [{ hp: 1, groups: [{ type: 'nosuchcreature', count: 1, gap: 1 }] }], wavesByDifficulty: undefined };
  L.LEVELS['zz-test'] = fake;
  assert.deepEqual(TP.missingIntel('zz-test'), ['nosuchcreature']);
  delete L.LEVELS['zz-test'];
});
ok('S-163: World 4 rules: reading pay x1.15, kill cap 46; Worlds 1 to 3 unchanged', () => {
  assert.equal(BO.readingPayScale(lv), 1.15);
  assert.equal(BO.readingPayScale(L.LEVELS['w3-l6']), 1);
  assert.equal(SIM.waveKillCapForWorld('w4'), 46);
});
const plan = (defs: string[]) => {
  const spots = BOT.samplePlacementSpots('w4-l1', 60);
  const towers = spots.filter((s: any) => s.kind === 'tower');
  return defs.map((t, i) => ({ type: t, position: { u: towers[i * 3].u, v: towers[i * 3].v }, buyBeforeWave: 1, upgrades: [] }));
};
const run = (extra: any = {}) => SIM.simulateBattle({ levelId: 'w4-l1', difficulty: 'normal', towerPlan: plan(['harpoon', 'archer', 'tesla', 'ember', 'rail', 'flak']),
  readingAccuracy: 0.85, dt: 0.05, seed: 4242, readMode: 'speak', playBonusSurge: false, maxWaves: 9, strictBuildOrder: false,
  validatePlacement: true, useHeroPowers: true, buyDuringWaves: true, spendLeftoverCrystals: true, preservePlanOrder: true, ...extra });
ok('S-161: the robot samples spots along both roads', () => {
  if (!lv.extraPathsUv?.length) return;
  const spots = BOT.samplePlacementSpots('w4-l1', 80);
  const nearB = spots.filter((s: any) => {
    const b = lv.extraPathsUv[0];
    return b.slice(0, 5).some(([u, v]: number[]) => Math.hypot(s.x - u * 1600, s.y - v * 900) < 110);
  });
  assert.ok(nearB.length > 0, 'no spot near the new road');
});
ok('S-161: every wave snapshot has a closest call (0 to 1); a level with two roads plays differently from one road', () => {
  const r = run();
  assert.ok(r.waves.length >= 1);
  for (const w of r.waves) assert.ok(typeof w.closest === 'number' && w.closest >= 0 && w.closest <= 1, JSON.stringify(w.closest));
  if (!lv.extraPathsUv?.length) return;
  const save = lv.extraPathsUv; lv.extraPathsUv = undefined;
  const one = run();
  lv.extraPathsUv = save;
  assert.notDeepEqual(JSON.stringify(one.waves.map((w: any) => w.closest)), JSON.stringify(r.waves.map((w: any) => w.closest)));
});
ok('S-163: the Lab pins: with pinSeconds 0 the same battle comes out different', () => {
  const a = run();
  const keep = L.HARPOON_RULES.pinSeconds;
  (L.HARPOON_RULES as any).pinSeconds = 0;
  const b = run();
  (L.HARPOON_RULES as any).pinSeconds = keep;
  assert.notEqual(JSON.stringify(a.combatReport?.damageByWeapon), JSON.stringify(b.combatReport?.damageByWeapon));
});
ok('S-164: waves equal the brief file (paths and labels), health and start 580', () => {
  assert.equal(lv.startCrystals, 580);
  assert.deepEqual(lv.balance, { easy: 0.11, normal: 0.23, hard: 0.265, expert: 0.25 });
  assert.equal(lv.wavesByDifficulty, undefined);
  assert.equal(lv.countScale, undefined);
  assert.equal(lv.minWaves, 7);
  assert.equal(lv.waves.length, 7);
  assert.deepEqual(lv.waves.map((w: any) => w.label), ['intro', 'intro', 'normal', 'test', 'normal', 'spike', 'spike']);
  assert.ok(lv.waves[0].groups.every((g: any) => g.path === 0));
  assert.ok(lv.waves[1].groups.every((g: any) => g.path === 1));
  assert.ok(lv.waves.slice(2).every((w: any) => w.groups.every((g: any) => g.path === 'both')));
  if (process.env.WAVES) {
    const f = JSON.parse(fs.readFileSync(process.env.WAVES, 'utf8'));
    assert.deepEqual(JSON.parse(JSON.stringify(lv.waves)), f.waves);
  }
  for (const w of lv.waves) for (const g of w.groups) assert.ok(L.CREATURES[g.type], g.type);
});
ok('nothing in Worlds 1 to 3 moved: no level there has extraPathsUv, harpoon, path or label', () => {
  for (const id of L.LEVEL_ORDER.filter((x: string) => x !== 'w4-l1')) {
    const x = L.LEVELS[id];
    assert.ok(!x.extraPathsUv && !x.defenders.includes('harpoon'), id);
    for (const w of [x.waves, ...Object.values(x.wavesByDifficulty || {})].flat()) {
      assert.ok(!(w as any).label, id);
      for (const g of (w as any).groups) assert.equal(g.path, undefined, id);
    }
  }
});
console.log(`${n} of ${n} passed`);
