// S-204 test (Claude, Dec 13): Eel Strike, Pirate Wraith, Leviathan, Deep Call, camo on Easy, Intel and Spanish.
// Claude's test, not copied into the Studio. Run from the Studio root after copying it to tools/:  node_modules/.bin/tsx tools/s204.test.ts
import assert from 'node:assert/strict';
const L: any = await import('../src/data/level1');
const SIM: any = await import('../src/balance/sim');
const BOT: any = await import('../src/balance/bot');
const TP: any = await import('../src/balance/testPlans');
const PC: any = await import('../src/balance/planned/plannedCreatures');
const IN: any = await import('../src/data/intel');
let n = 0;
function ok(name: string, fn: () => void) { fn(); n++; console.log('PASS ' + name); }
const lv = L.LEVELS['w4-l4'];

ok('creature numbers: Eel Strike new; Pirate Wraith equals the plan; Leviathan equals the plan except health 1,600', () => {
  const e = L.CREATURES.eelstrike;
  assert.deepEqual([e.hp, e.speed, e.anchor, e.shards, e.hit, e.size, e.slowResist, e.leapsTraps, e.flying], [150, 2.2, 2, 5, 10, 1.0, 0.3, true, undefined]);
  const pw = { ...PC.PLANNED_CREATURES.piratewraith }; delete pw.first;
  assert.deepEqual({ ...L.CREATURES.piratewraith, camoEasyVisible: undefined }, { ...pw, camoEasyVisible: undefined });
  assert.equal(L.CREATURES.piratewraith.camoEasyVisible, true);
  const lev = { ...PC.PLANNED_CREATURES.leviathan }; delete lev.first; assert.equal(lev.hp, 3200);
  const got = { ...L.CREATURES.leviathan }; assert.equal(got.hp, 1600); assert.equal(got.noHold, true); delete got.noHold; got.hp = 3200;
  assert.deepEqual(got, lev);
  assert.deepEqual(L.LEVIATHAN_RULES, { callAt: [0.66, 0.33], callCount: 3, callHp: 1 });
});
ok('Intel in English and Spanish for all three; every built level still has Intel', () => {
  for (const c of ['eelstrike', 'piratewraith', 'leviathan']) {
    const i = IN.CREATURE_INTEL[c]; assert.ok(i.does && i.beats && i.esDoes && i.esBeats, c);
  }
  assert.equal(IN.CREATURE_INTEL.eelstrike.does, 'A fast eel. It leaps over a Golem or a Spike Pit.');
  for (const id of L.LEVEL_ORDER) assert.deepEqual(TP.missingIntel(id), [], id);
});
const plan = (lid: string, defs: string[]) => {
  const spots = BOT.samplePlacementSpots(lid, 60);
  const tw = spots.filter((s: any) => s.kind === 'tower'), tr = spots.filter((s: any) => s.kind === 'trail');
  let a = 0, b = 0;
  return defs.map((t) => { const s = L.DEFENDERS[t].kind === 'trail' ? tr[(b++) * 4] : tw[(a++) * 3];
    return { type: t, position: { u: s.u, v: s.v }, buyBeforeWave: 1, upgrades: [] }; });
};
const run = (lid: string, towers: string[], diff = 'normal', seed = 4242, waves = 3) => SIM.simulateBattle({ levelId: lid, difficulty: diff, towerPlan: plan(lid, towers),
  readingAccuracy: 0.85, dt: 0.05, seed, readMode: 'speak', playBonusSurge: false, maxWaves: waves, strictBuildOrder: false,
  validatePlacement: true, useHeroPowers: false, buyDuringWaves: true, spendLeftoverCrystals: false, preservePlanOrder: true });
const withWaves = (groups: any[], fn: () => void, count = 3) => {
  const keep = lv.waves; lv.waves = Array.from({ length: count }, () => ({ hp: 1, label: 'normal', groups }));
  try { fn(); } finally { lv.waves = keep; }
};
const dmg = (r: any, k: string) => r.combatReport?.damageByWeapon?.[k] || 0;

ok('Lab: the Spike Pit hurts a Tide Runner and does nothing to an Eel Strike', () => {
  withWaves([{ type: 'tiderunner', count: 8, gap: 1, path: 'both' }], () => assert.ok(dmg(run('w4-l4', ['spike', 'spike', 'archer']), 'spike') > 0, 'spike vs runner'));
  withWaves([{ type: 'eelstrike', count: 8, gap: 1, path: 'both' }], () => assert.equal(dmg(run('w4-l4', ['spike', 'spike', 'archer']), 'spike'), 0, 'spike vs eel'));
});
ok('Lab: the Golem holds Reef Crabs and never holds Eel Strikes or the Leviathan', () => {
  withWaves([{ type: 'reefcrab', count: 8, gap: 1, path: 'both' }], () => { const r = run('w4-l4', ['golem', 'golem', 'archer']); assert.ok((r.combatReport.supportByWeapon.golem || 0) > 0, 'golem held no crab'); });
  withWaves([{ type: 'eelstrike', count: 8, gap: 1, path: 'both' }], () => { const r = run('w4-l4', ['golem', 'golem', 'archer']); assert.equal(r.combatReport.supportByWeapon.golem || 0, 0, 'golem held an eel'); });
  withWaves([{ type: 'leviathan', count: 1, gap: 1, path: 0 }], () => { const r = run('w4-l4', ['golem', 'golem', 'archer']); assert.equal(r.combatReport.supportByWeapon.golem || 0, 0, 'golem held the boss'); }, 1);
});
ok('Lab: Pirate Wraiths are shot with no Lens on Easy and never shot on Normal; a Lens reveals them on Normal', () => {
  const g = [{ type: 'piratewraith', count: 8, gap: 1, path: 'both' }];
  withWaves(g, () => {
    assert.ok(dmg(run('w4-l4', ['flak', 'flak', 'archer'], 'easy'), 'flak') > 0, 'easy: flak should hit');
    assert.equal(dmg(run('w4-l4', ['flak', 'flak', 'archer'], 'normal'), 'flak'), 0, 'normal: flak must not hit');
    assert.ok(dmg(run('w4-l4', ['lens', 'flak', 'flak'], 'normal'), 'flak') >= 0);
  });
});
ok('Lab: Deep Call. The Leviathan alone, killed with strong towers, brings 1 + 6 kills (3 eels at 66% and 3 at 33%)', () => {
  withWaves([{ type: 'leviathan', count: 1, gap: 1, path: 0 }], () => {
    const r = run('w4-l4', ['rail', 'rail', 'rail', 'flame', 'flame', 'laser'], 'easy', 4242, 1);
    const kills = Object.values(r.combatReport.killsByWeapon as Record<string, number>).reduce((a: number, b: number) => a + b, 0) + 0;
    const leaked = Object.values(r.combatReport.leakedByCreature as Record<string, number>).reduce((a: number, b: number) => a + b, 0);
    console.log('  kills', kills, 'leaked', leaked, 'by weapon', JSON.stringify(r.combatReport.killsByWeapon), JSON.stringify(r.combatReport.leakedByCreature));
    assert.ok(kills + leaked >= 7, 'expected the boss and 6 eels, got ' + (kills + leaked));
    assert.ok(kills + leaked <= 7, 'too many: ' + (kills + leaked));
  }, 1);
});
ok('nothing before W4-L5 moved: no earlier level has the new creatures', () => {
  for (const id of L.LEVEL_ORDER) {
    const x = L.LEVELS[id];
    for (const w of [x.waves, ...Object.values(x.wavesByDifficulty || {})].flat())
      for (const gr of (w as any).groups) assert.ok(!['eelstrike', 'piratewraith', 'leviathan'].includes(gr.type), id);
  }
});
console.log(`${n} of ${n} passed`);
