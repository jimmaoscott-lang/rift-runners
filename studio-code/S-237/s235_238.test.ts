// Tests for S-235 (Cryo Cannon), S-236 (Magma Slug, Ash Imp, fireproof, frost stops the slug's healing), S-237
// (Cinder Gate's map, lava pools, bridge rule, tower ground) and S-238 (waves, Easy flocks, health, towers).
// Claude's test, not copied into the Studio. Run from the Studio root after copying it to tools/:
//   UPTO=235|236|237|238 MAP=<rift-runners>/tools/power-plan/step9w5l1/map_traced.json \
//   WAVES=<rift-runners>/tools/power-plan/step9w5l1/waves_s2.json PLAN=<rift-runners>/tools/power-plan/step9w5l1/smart/A_traced.json \
//   GROUND=<rift-runners>/tools/placement/w5l1/buildGround_w5l1.ts node_modules/.bin/tsx tools/s235_238.test.ts
// UPTO: the last prompt that is built (default 238). The Lab battles run on Barnacle Wreck (w4-l4) with test waves.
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
const BG: any = await import('../src/data/buildGround');
const MX: any = await import('../src/lib/metrics');
const UPTO = Number(process.env.UPTO || 238);
let n = 0;
function ok(name: string, fn: () => void) { fn(); n++; console.log('PASS ' + name); }
const host = L.LEVELS['w4-l4'];
const plan = (lid: string, defs: string[]) => {
  const spots = BOT.samplePlacementSpots(lid, 60);
  const tw = spots.filter((s: any) => s.kind === 'tower'), tr = spots.filter((s: any) => s.kind === 'trail');
  let a = 0, b = 0;
  return defs.map((t) => { const s = L.DEFENDERS[t].kind === 'trail' ? tr[(b++) * 4] : tw[(a++) * 3];
    return { type: t, position: { u: s.u, v: s.v }, buyBeforeWave: 1, upgrades: [] }; });
};
const run = (lid: string, towers: string[], seed = 4242, extra: any = {}) => SIM.simulateBattle({ levelId: lid, difficulty: 'normal', towerPlan: plan(lid, towers),
  readingAccuracy: 0.85, dt: 0.05, seed, readMode: 'speak', playBonusSurge: false, maxWaves: 3, strictBuildOrder: false,
  validatePlacement: true, useHeroPowers: false, buyDuringWaves: true, spendLeftoverCrystals: false, preservePlanOrder: true,
  overrideStartCrystals: 5000, ...extra });
const withHost = (groups: any[], defenders: string[], fn: () => void) => {
  const kw = host.waves, kd = host.defenders;
  host.waves = [1, 2, 3].map(() => ({ hp: 1, label: 'normal', groups })); host.defenders = defenders;
  try { fn(); } finally { host.waves = kw; host.defenders = kd; }
};
const dmg = (r: any, t: string) => r.combatReport?.damageByWeapon?.[t] || 0;

ok('S-235: Cryo Cannon equals the planned numbers; ground only, frost, slow 50% for 1 s; Deep Freeze opens in World 6; card text; Spanish; Lab lists', () => {
  const h = L.DEFENDERS.cryo, p = PD.PLANNED_DEFENDERS.cryo;
  assert.equal(h.name, 'Cryo Cannon'); assert.equal(h.kind, 'tower'); assert.equal(h.cost, 150); assert.deepEqual(h.up, [100, 150]);
  assert.equal(h.cost, p.cost); assert.deepEqual(h.up, p.up);
  for (let i = 0; i < 3; i++) assert.deepEqual(h.levels[i], p.levels[i], 'level ' + (i + 1));
  assert.deepEqual(h.levels.map((x: any) => x.dmg), [40.6, 58.4, 81.2]);
  for (const k of ['a', 'b']) {
    assert.equal(h.spec[k].cost, 215); assert.equal(h.spec[k].name, p.spec[k].name);
    assert.deepEqual(h.spec[k].stats, { ...p.spec[k].stats, slow: 0.5 }, k);
  }
  assert.equal(h.behavior, 'ember'); assert.equal(h.damageType, 'frost'); assert.equal(h.groundOnly, true);
  assert.equal(L.CRYO_RULES.slowSeconds, 1);
  assert.equal(h.desc, 'Shoots frost that hurts and slows a ground beast. Frost stops a slug from healing.');
  assert.equal(h.spec.a.desc, 'Locks a beast in ice for a moment.'); assert.equal(h.spec.b.desc, 'A big frost shot that hits one spot hard.');
  assert.equal(L.SPEC_OPENS_IN.cryo, 'World 6');
  assert.equal(L.specOpensLabel({ lockedSpecs: { cryo: 'a' } }, 'cryo', 'a'), 'Opens in World 6');
  assert.ok(L.ALL_DEFENDER_ORDER.includes('cryo'));
  assert.ok(ES.SPANISH_DEFENDERS.cryo.nameEs && ES.SPANISH_DEFENDERS.cryo.spec.a.descEs && ES.SPANISH_DEFENDERS.cryo.spec.b.descEs);
  assert.ok(!PL.BUILT_AT_PLAN_LOCK.includes('cryo')); assert.ok(PL.buildPowerPlanDefenders(true).cryo);
  // The Cryo Cannon counts kills (it slows and does damage); every other tower counts what it counted before.
  assert.equal(MX.getDefenderTrackingKind('cryo'), 'kills');
  for (const k of Object.keys(L.DEFENDERS).filter((x) => x !== 'cryo')) {
    const b0 = L.DEFENDERS[k].levels[0];
    assert.equal(MX.getDefenderTrackingKind(k), (b0.hold ?? 0) > 0 ? 'held' : (b0.slow ?? 0) > 0 ? 'slowed' : 'kills', k);
  }
});
ok('S-235 Lab: the Cryo Cannon hurts ground creatures, never fliers, and its slow keeps Reef Crabs in range longer (more damage dealt)', () => {
  withHost([{ type: 'tiderunner', count: 10, gap: 1, path: 'both' }], ['cryo', 'archer'], () => {
    const a = run('w4-l4', ['cryo', 'cryo']);
    assert.ok(dmg(a, 'cryo') > 0, 'cryo did nothing to runners');
  });
  withHost([{ type: 'gullswarm', count: 10, gap: 1, path: 'both' }], ['cryo', 'archer'], () => {
    const a = run('w4-l4', ['cryo', 'cryo']);
    assert.equal(dmg(a, 'cryo'), 0, 'cryo hurt a flier');
  });
  // The slow: same battle with the slow turned off leaks more, or the same with less Anchor left.
  withHost([{ type: 'reefcrab', count: 14, gap: 0.8, path: 'both' }], ['cryo', 'archer'], () => {
    const go = () => run('w4-l4', ['cryo', 'cryo', 'archer', 'archer'], 4242, { overrideBalanceScale: Number(process.env.RUNH || 0.45) });
    const withSlow = go();
    const keep = L.DEFENDERS.cryo.levels.map((x: any) => x.slow);
    L.DEFENDERS.cryo.levels.forEach((x: any) => { x.slow = 0; });
    const noSlow = go();
    L.DEFENDERS.cryo.levels.forEach((x: any, i: number) => { x.slow = keep[i]; });
    const dealt = (r: any) => dmg(r, 'cryo') + dmg(r, 'archer');
    console.log('  damage with slow', Math.round(dealt(withSlow)), 'without', Math.round(dealt(noSlow)), 'Anchor', withSlow.finalAnchor, noSlow.finalAnchor);
    assert.ok(dealt(withSlow) > dealt(noSlow) * 1.05, 'the slow changed nothing');
  });
});
if (UPTO >= 236) {
  ok('S-236: Magma Slug and Ash Imp equal the planned data (plus frostStopsRegen); fireproof; Intel in English and Spanish; Lab Intel lists', () => {
    for (const c of ['magmaslug', 'ashimp']) {
      const p = { ...PC.PLANNED_CREATURES[c] }; delete p.first;
      const b = { ...L.CREATURES[c] }; delete b.frostStopsRegen;
      assert.deepEqual(b, p, c);
      assert.ok(IN.CREATURE_INTEL[c].does && IN.CREATURE_INTEL[c].beats && IN.CREATURE_INTEL[c].esDoes && IN.CREATURE_INTEL[c].esBeats, c);
      assert.ok(L.fireCannotHurt(L.CREATURES[c]), c);
    }
    assert.equal(L.CREATURES.magmaslug.frostStopsRegen, true); assert.equal(L.CREATURES.ashimp.frostStopsRegen, undefined);
    assert.deepEqual([L.CREATURES.magmaslug.hp, L.CREATURES.magmaslug.speed, L.CREATURES.magmaslug.regen], [380, 0.8, 0.05]);
    assert.deepEqual([L.CREATURES.ashimp.hp, L.CREATURES.ashimp.speed, L.CREATURES.ashimp.flying], [70, 2.7, true]);
    for (const c of Object.keys(L.CREATURES).filter((k) => k !== 'magmaslug' && k !== 'ashimp')) assert.ok(!L.fireCannotHurt(L.CREATURES[c]), c);
    assert.equal(L.MAGMA_RULES.coolSeconds, 2);
    assert.equal(IN.CREATURE_INTEL.magmaslug.does, 'A slug of hot rock. Flame can not harm it. It heals fast.');
    assert.equal(IN.CREATURE_INTEL.magmaslug.beats, 'Frost or fog will stop the heal.');
    assert.equal(IN.CREATURE_INTEL.ashimp.does, 'A small imp with wings of ash. It is quick and comes in a flock.');
    assert.equal(IN.CREATURE_INTEL.ashimp.beats, 'Flame can not harm it. Use Flak, a Harpoon or a Tesla.');
    for (const id of L.LEVEL_ORDER) assert.deepEqual(TP.missingIntel(id), [], id);
  });
  ok('S-236 Lab: fire does nothing to a Magma Slug or an Ash Imp and still burns Tide Runners', () => {
    withHost([{ type: 'magmaslug', count: 4, gap: 2, path: 'both' }, { type: 'ashimp', count: 6, gap: 1, path: 'both' }], ['flame', 'ember', 'archer'], () => {
      const a = run('w4-l4', ['flame', 'ember', 'flame', 'ember']);
      assert.equal(dmg(a, 'flame') + dmg(a, 'ember'), 0, 'fire hurt a fireproof creature');
    });
    withHost([{ type: 'tiderunner', count: 8, gap: 1, path: 'both' }], ['flame', 'ember', 'archer'], () => {
      const a = run('w4-l4', ['flame', 'ember', 'flame', 'ember']);
      assert.ok(dmg(a, 'flame') + dmg(a, 'ember') > 0, 'fire did nothing to runners');
    });
  });
  ok('S-236 Lab: a frost hit stops the slug healing (the same slugs die to less damage with the rule than without)', () => {
    withHost([{ type: 'magmaslug', count: 5, gap: 2.5, path: 'both' }], ['cryo', 'archer'], () => {
      const go = () => run('w4-l4', ['cryo', 'cryo', 'archer'], 4242, { overrideBalanceScale: Number(process.env.SLUGH || 0.5) });
      const on = go();
      L.CREATURES.magmaslug.frostStopsRegen = false;
      const off = go();
      L.CREATURES.magmaslug.frostStopsRegen = true;
      // Healing gives the towers more health to chew through: with the rule on, the same slugs die to less damage.
      const dealt = (r: any) => Object.values<number>(r.combatReport?.damageByWeapon || {}).reduce((x, y) => x + y, 0);
      console.log('  damage needed with the rule', Math.round(dealt(on)), 'without', Math.round(dealt(off)), 'Anchor', on.finalAnchor, off.finalAnchor);
      assert.ok(on.finalAnchor >= off.finalAnchor && dealt(on) < dealt(off), 'the frost rule changed nothing');
    });
  });
}
const inPoly = (u: number, v: number, pts: number[][]) => { let c = false; for (let i = 0, j = pts.length - 1; i < pts.length; j = i++) { const [xi, yi] = pts[i], [xj, yj] = pts[j]; if ((yi > v) !== (yj > v) && u < ((xj - xi) * (v - yi)) / (yj - yi) + xi) c = !c; } return c; };
if (UPTO >= 237) {
  const M = JSON.parse(fs.readFileSync(process.env.MAP!, 'utf8'));
  const lv = L.LEVELS['w5-l1'];
  ok('S-237: Cinder Gate has its own map: every map field equals the traced map, the painting is wired, the stand-ins are gone', () => {
    for (const k of ['backdropImage', 'pathUv', 'extraPathsUv', 'riftUv', 'extraRiftsUv', 'campUv', 'wardenUv', 'riverUv', 'noBuildZones', 'noBuildPolys', 'bridgePolys', 'waterPolys']) assert.deepEqual(lv[k], M[k], k);
    assert.equal(lv.separateRoads, false);
    const SP = fs.readFileSync(new URL('../src/game/sprites.ts', import.meta.url), 'utf8');
    assert.ok(SP.includes(`'w5-l1': '${M.backdropImage}'`) && !SP.includes("MAP_URLS['w5-l1'] ="), 'MAP_URLS');
    assert.ok(fs.existsSync(new URL('..' + M.backdropImage, import.meta.url)), 'the painting file');
    assert.notDeepEqual(BG.BUILD_GROUND['w5-l1'], BG.BUILD_GROUND['w4-l4']);
    assert.equal(BG.BUILD_GROUND['w5-l1'].length, 90);
    if (process.env.GROUND) { const g = fs.readFileSync(process.env.GROUND, 'utf8'); assert.deepEqual(BG.BUILD_GROUND['w5-l1'], JSON.parse(g.slice(g.indexOf('[')).trim().replace(/,\s*$/, '').replace(/,(\s*\])/g, '$1'))); }
    for (const id of L.LEVEL_ORDER) if (id !== 'w5-l1') assert.equal(L.LEVELS[id].bridgePolys, undefined, id);
    // every older level's map fields are untouched (W4-L4 was the stand-in)
    assert.equal(L.LEVELS['w4-l4'].backdropImage, '/src/assets/images/map_w4_l4_barnacle_wreck_1797127991217.jpg');
  });
  ok('S-237 Lab: no tower spot on lava, no trail spot on a bridge, and the robot still finds both kinds', () => {
    const spots = BOT.samplePlacementSpots('w5-l1', 400);
    const tw = spots.filter((s: any) => s.kind === 'tower'), tr = spots.filter((s: any) => s.kind === 'trail');
    assert.ok(tw.length >= 30 && tr.length >= 10, `${tw.length} tower, ${tr.length} trail`);
    for (const s of tw) for (const p of lv.noBuildPolys) assert.ok(!inPoly(s.u, s.v, p.points), `tower spot on ${p.label}`);
    for (const s of tr) for (const p of lv.bridgePolys) assert.ok(!inPoly(s.u, s.v, p.points), `trail spot on ${p.label}`);
    const probe = (plan: any[]) => SIM.simulateBattle({ levelId: 'w5-l1', difficulty: 'easy', towerPlan: plan, readingAccuracy: 1, seed: 1, maxWaves: 1, validatePlacement: true, overrideStartCrystals: 99999, overrideBalanceScale: 0.01 }).placementWarnings as string[];
    const at = (type: string, u: number, v: number) => [{ type, position: { u, v }, buyBeforeWave: 1, upgrades: [] }];
    assert.ok(probe(at('fog', 0.5, 0.341)).length > 0, 'the Lab let a Poison Fog sit on the upper bridge');
    assert.ok(probe(at('golem', 0.5, 0.605)).length > 0, 'the Lab let a Stone Golem sit on the lower bridge');
    assert.ok(probe(at('archer', 0.5, 0.30)).length > 0, 'the Lab let a tower sit on the lava');
    assert.equal(probe(at('fog', tr[0].u, tr[0].v)).length, 0, 'a legal trail spot was refused');
  });
}
if (UPTO >= 238) {
  const W = JSON.parse(fs.readFileSync(process.env.WAVES!, 'utf8'));
  const lv = L.LEVELS['w5-l1'];
  const strip = (ws: any[]) => ws.map((w) => ({ hp: w.hp, groups: w.groups.map((g: any) => ({ type: g.type, count: g.count, gap: g.gap, delay: g.delay || 0, path: g.path })) }));
  ok('S-238: waves, Easy flocks, health, start crystals and towers equal the stage 2 Lab file', () => {
    assert.deepEqual(strip(lv.waves), strip(W.waves));
    assert.deepEqual(strip(lv.wavesByDifficulty.easy), strip(W.wavesEasy));
    assert.equal(Object.keys(lv.wavesByDifficulty).join(), 'easy');
    assert.deepEqual(lv.balance, { easy: 0.08, normal: 0.17, hard: 0.26, expert: 0.29 });
    assert.deepEqual(lv.balance, W.balance);
    assert.equal(lv.startCrystals, 640); assert.equal(lv.minWaves, 7); assert.equal(lv.countScale, undefined);
    assert.deepEqual(lv.defenders, [...L.LEVELS['w4-l4'].defenders, 'cryo']);
    assert.deepEqual(lv.lockedSpecs, { cryo: 'a' });
    assert.equal(lv.waves.length, 7);
    const count = (ws: any[], t: string) => ws.map((w) => w.groups.filter((g: any) => g.type === t).reduce((a: number, g: any) => a + g.count, 0));
    assert.deepEqual(count(lv.waves, 'ashimp'), [0, 4, 5, 6, 7, 8, 10]);
    assert.deepEqual(count(lv.waves, 'gullswarm'), [0, 6, 4, 6, 6, 8, 8]);
    assert.deepEqual(count(lv.wavesByDifficulty.easy, 'ashimp'), [0, 2, 3, 3, 4, 4, 5]);
    assert.deepEqual(count(lv.waves, 'magmaslug'), [1, 3, 4, 5, 6, 7, 8]);
    for (const w of [...lv.waves, ...lv.wavesByDifficulty.easy]) for (const g of w.groups) assert.ok(L.CREATURES[g.type], g.type);
    // Barnacle Wreck, the old stand-in, keeps its own battle
    assert.deepEqual(L.LEVELS['w4-l4'].balance, { easy: 0.16, normal: 0.30, hard: 0.28, expert: 0.30 });
    assert.equal(L.LEVELS['w4-l4'].defenders.includes('cryo'), false);
  });
  ok('S-238 Lab: the smart plan wins Expert with a 95% reader on the built level (2 rolls), every spot legal', () => {
    const PLAN = JSON.parse(fs.readFileSync(process.env.PLAN!, 'utf8'));
    for (const seed of TP.TEST_PLAN_REPORT_SEEDS.slice(0, 2)) {
      const r = SIM.simulateBattle({ levelId: 'w5-l1', difficulty: 'expert', towerPlan: JSON.parse(JSON.stringify(PLAN)), readingAccuracy: 0.95, dt: 0.05, seed, readMode: 'speak', playBonusSurge: false, maxWaves: 25, strictBuildOrder: false, validatePlacement: true, useHeroPowers: true, buyDuringWaves: true, spendLeftoverCrystals: true, preservePlanOrder: true, saveHeroPowersForFinal: false });
      console.log('  seed', seed, 'win', r.win, 'Anchor', r.finalAnchor, 'warnings', (r.placementWarnings || []).length);
      assert.ok(r.win && (r.placementWarnings || []).length === 0);
    }
  });
}
console.log(`${n} of ${n} passed`);
