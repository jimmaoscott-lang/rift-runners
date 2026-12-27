// S-483 to S-485 test (W8-L3 Hydra Pools World batch) (Claude's, not copied into the Studio). Run from the Studio root:
//   BASE=<the Studio with S-480 on> node_modules/.bin/tsx <this file>     env REPO = the director's repo (default /home/user/rift-runners)
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
import * as path from 'node:path';
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const here = process.cwd(), REPO = process.env.REPO || '/home/user/rift-runners', BASE = process.env.BASE!, ID = 'w8-l3';
const imp = (r: string, f: string) => import(path.join(r, f)) as Promise<any>;
const L = await imp(here, 'src/data/level1.ts'), PC = await imp(here, 'src/balance/planned/plannedCreatures.ts'), PD = await imp(here, 'src/balance/planned/plannedDefs.ts');
const IN = await imp(here, 'src/data/intel.ts'), SR = await imp(here, 'src/data/scoutReports.ts'), SP = await imp(here, 'src/game/sprites.ts'), BG = await imp(here, 'src/data/buildGround.ts'), SIM = await imp(here, 'src/balance/sim.ts'), TP = await imp(here, 'src/balance/testPlans.ts');
const LB = await imp(BASE, 'src/data/level1.ts'), SB = await imp(BASE, 'src/data/scoutReports.ts'), LG = await imp(here, 'src/data/loadoutGroups.ts'), RE = await imp(here, 'src/balance/readingExtras.ts'), TB = await imp(BASE, 'src/balance/testPlans.ts'), BB = await imp(BASE, 'src/data/buildGround.ts');
let n = 0, pass = 0;
function ok(name: string, fn: () => void) { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message.slice(0, 600)); } }
const lv = L.LEVELS[ID], js = (a: any) => JSON.stringify(a, (_k, v) => (typeof v === 'function' ? String(v) : v)), J = (a: any) => JSON.parse(JSON.stringify(a));
const rd = (f: string) => fs.readFileSync(path.join(REPO, f), 'utf8'), src = (f: string) => fs.readFileSync(path.join(here, f), 'utf8');
const doc = rd('docs/W8-L3-ORDERS.md'), map = JSON.parse(rd('tools/power-plan/step9w8l3/map_traced.json')), wv = JSON.parse(rd('tools/power-plan/step9w8l3/waves_traced.json'));
const smart = (k: string) => JSON.parse(rd(`tools/power-plan/step9w8l3/smart/${k}_traced.json`));
const lists = [lv.waves, lv.wavesByDifficulty?.easy];
ok('Starfall Array: planned cost, reach, damage, rate and blast, true damage, no limit, both specialties open, card text, Light group, target buttons', () => {
  const d = L.DEFENDERS.starfall, p = PD.PLANNED_DEFENDERS.starfall; for (const k of ['cost', 'up', 'damageType', 'behavior', 'kind']) assert.deepEqual(J(d[k]), J(p[k]), k);
  assert.deepEqual(J(d.levels), J(p.levels)); for (const k of ['a', 'b']) { assert.deepEqual(J(d.spec[k].stats), J(p.spec[k].stats)); assert.equal(d.spec[k].cost, p.spec[k].cost); assert.equal(L.specOpensLabel(lv, 'starfall', k), null); assert.ok(doc.includes('> ' + (k === 'a' ? 'Rain' : 'Spear') + ': ' + d.spec[k].desc)); }
  assert.equal(SIM.DEFENDER_FIELD_LIMITS.starfall, undefined); assert.equal(L.ALL_DEFENDER_ORDER.at(-1), 'starfall'); assert.ok(doc.includes('> Star tower: ' + d.desc));
  assert.ok(src('src/data/ellSpanish.ts').includes("nameEs: 'Lluvia de Estrellas'")); assert.ok(src('src/components/BattleHUD.tsx').includes("'photonspire', 'starfall'].includes(snap.selectedDef.type)"));
  assert.deepEqual(L.ALL_DEFENDER_ORDER.filter((t: string) => LG.LOADOUT_GROUPS.filter((g: any) => g.members.includes(t)).length !== 1), []); assert.ok(LG.LOADOUT_GROUPS.find((g: any) => g.id === 'light').members.includes('starfall'));
});
ok('Rift Hydra and Shade Lord: planned numbers, cards with Spanish, pictures, plainly visible on Easy', () => {
  for (const [id, name] of [['rifthydra', 'Hydra'], ['shadelord', 'Shade lord']]) {
    const g = J(L.CREATURES[id]), p = J(PC.PLANNED_CREATURES[id]); for (const k of ['hp', 'speed', 'anchor', 'shards', 'hit', 'size', 'flying', 'phase', 'armor', 'slowResist', 'camo', 'shielded', 'electricResist', 'laserResist', 'splitsInto']) assert.deepEqual(g[k], p[k], id + ' ' + k);
    const k = IN.getCreatureIntel(id); assert.ok(k.esDoes && k.esBeats); assert.ok(doc.includes(`> ${name}: ${k.does} ${k.beats}`), id); }
  assert.equal(L.CREATURES.shadelord.camoEasyVisible, true); for (const id of ['starfall', 'rifthydra', 'shadelord']) assert.ok(fs.existsSync(path.join(here, SP.SPRITE_URLS[id])), id); assert.deepEqual(TP.missingIntel(ID), []);
  if (process.env.ART) for (const [id, f] of [['starfall', 'sprite_starfall_array_'], ['rifthydra', 'sprite_rift_hydra_'], ['shadelord', 'sprite_shade_lord_']]) assert.ok(SP.SPRITE_URLS[id].includes(f), id);
});
ok('map, ground, waves, health, crystals, towers as the Lab files', () => {
  assert.equal(SP.MAP_URLS[ID], lv.backdropImage); assert.ok(lv.backdropImage.includes('hydra_pools') && fs.existsSync(path.join(here, lv.backdropImage)));
  for (const k of ['backdropImage', 'pathUv', 'extraPathsUv', 'riftUv', 'extraRiftsUv', 'campUv', 'wardenUv', 'riverUv', 'noBuildZones', 'noBuildPolys', 'bridgePolys']) assert.deepEqual(J(lv[k] ?? []), map[k] ?? [], k);
  const rows = rd('tools/placement/w8l3/buildGround_w8l3.ts'); assert.deepEqual(J(BG.BUILD_GROUND[ID]), J(new Function('return {' + rows.slice(rows.indexOf("'w8-l3':")) + '}')()[ID]));
  const clean = (x: any) => J(x).map((v: any) => ({ hp: v.hp, groups: v.groups }));
  assert.deepEqual(clean(lists[0]), clean(wv.waves)); assert.deepEqual(clean(lists[1]), clean(wv.wavesEasy)); assert.deepEqual(Object.keys(lv.wavesByDifficulty), ['easy']);
  assert.deepEqual(lv.balance, { easy: 0.28, normal: 0.42, hard: 0.56, expert: 0.56 }); assert.deepEqual(lv.balance, wv.balance); assert.deepEqual(lv.trapPower, wv.trapPower); assert.deepEqual(lv.countScale, wv.countScale); assert.equal(lv.startCrystals, 820);
  assert.deepEqual(lv.lockedSpecs, {}); assert.deepEqual(lv.defenders, [...L.LEVELS['w8-l2'].defenders, 'net', 'starfall']); assert.equal(lv.waves.length, 7); assert.equal(lv.minWaves ?? 7, 7);
  for (const k of ['boss', 'seal', 'finalBoost', 'sharesFirstRift']) assert.ok(!lv[k] || !lv[k].length, k); assert.equal(lv.waterPolys.length, 1); assert.equal(lv.waterPolys[0].points.length, 32); /* S-490 */ assert.equal(Boolean(lv.separateRoads), false);
});
const order = (groups: any[]) => [...new Set([...groups].sort((a, b) => (a.delay || 0) - (b.delay || 0)).map((g) => g.type))];
ok('scout reports: Waves 2 to 7, pictures match the waves on both lists, 2, 4 and 6 are the ones that open, the creature named is in the wave on Easy too', () => {
  const rs = SR.SCOUT_REPORTS[ID]; assert.deepEqual(rs.map((r: any) => r.wave), [2, 3, 4, 5, 6, 7]); const all = Object.values<any>(SR.SCOUT_REPORTS).flat(); assert.equal(new Set(all.map((r: any) => r.id)).size, all.length, 'ids');
  const rule = RE.getReadingExtrasRule(lv); assert.deepEqual([1, 2, 3, 4, 5, 6, 7].filter((n) => RE.getGapExtra(rule, n, 7) === 'scout'), [2, 4, 6]);
  for (const r of rs) {
    assert.ok(!r.final); assert.ok(doc.includes('. ' + r.text), r.id); assert.equal(new Set([r.answer, ...r.others]).size, 3); assert.ok(r.questionEs); assert.ok(!r.text.toLowerCase().split(/[^a-z]+/).includes(r.answer), r.id + ' answer in the text');
    for (const list of lists) { const got = order(list[r.wave - 1].groups); if (list === lists[0]) assert.deepEqual(got, r.named, r.id); else assert.ok(got.every((t: string) => r.named.includes(t)), r.id + ' easy');
      if (/shade lord|radar is beeping/i.test(r.text + r.question)) assert.ok(got.includes('shadelord'), r.id); if (/hydra/i.test(r.text)) assert.ok(got.includes('rifthydra'), r.id); }
  }
});
const spots = smart('A').filter((t: any) => !['golem', 'spike', 'shocktrap', 'fog', 'chrono'].includes(t.type));
function fight(type: string, towers: string[]) {
  const keep = lv.waves; lv.waves = [{ hp: 1, groups: [{ type, count: 1, gap: 2, path: 0 }] }, ...keep.slice(1)];
  const plan = towers.map((t, i) => ({ id: 'g' + i, type: t, position: J(spots[i].position), buyBeforeWave: 1, upgrades: [], targetMode: 'first', order: i }));
  try { return SIM.simulateBattle({ levelId: ID, difficulty: 'normal', towerPlan: plan, readingAccuracy: 1, seed: 1, maxWaves: 1, overrideStartCrystals: 99999, overrideBalanceScale: 1 }).combatReport.damageByWeapon; } finally { lv.waves = keep; }
}
ok('the Lab: nothing comes off a Starfall hit, it hurts a wraith, and it can not aim at a Shade Lord without a Radar (it can on Easy)', () => {
  const near = (x: number, d: number) => Math.abs(x / d - Math.round(x / d)) < 1e-6;
  const h = fight('mirrorknight', ['starfall']).starfall; assert.ok(h > 0 && near(h, 31), String(h)); assert.ok(fight('riftwraith', ['starfall']).starfall > 0); assert.equal(fight('shadelord', ['starfall']).starfall || 0, 0);
  const keep = lv.waves, ke = lv.wavesByDifficulty; lv.wavesByDifficulty = undefined; lv.waves = [{ hp: 1, groups: [{ type: 'shadelord', count: 1, gap: 2, path: 0 }] }, ...keep.slice(1)];
  try { const run = (difficulty: string, types: string[]) => SIM.simulateBattle({ levelId: ID, difficulty, towerPlan: types.map((t, i) => ({ id: 'g' + i, type: t, position: J(spots[i].position), buyBeforeWave: 1, upgrades: [], targetMode: 'first', order: i })), readingAccuracy: 1, seed: 1, maxWaves: 1, overrideStartCrystals: 99999, overrideBalanceScale: 1 }).combatReport.damageByWeapon.starfall || 0;
    assert.ok(run('easy', ['starfall']) > 0, 'easy'); assert.ok(run('normal', ['starfall', 'radar']) > 0, 'radar'); } finally { lv.waves = keep; lv.wavesByDifficulty = ke; }
});
ok('the Lab: a Rift Hydra leaves three Null Swarm (one ahead, one behind since S-491), and a zap can not hurt them; the game has the same line', () => {
  const sim: any = new SIM.__Sim({ levelId: ID, difficulty: 'normal', towerPlan: [], readingAccuracy: 1, seed: 1 }); sim.spawnCreature('rifthydra', 1, 0.4, 0, true); const h = sim.creatures.at(-1); assert.equal(h.type, 'rifthydra'); sim.damageCreature(h, 1e6, { damageType: 'true' }); const kids = sim.creatures.filter((c: any) => c.type === 'nullswarm' && c.alive); assert.equal(kids.length, 3); assert.deepEqual(kids.map((c: any) => c.lane).sort((a: number, b: number) => a - b), [-18, 0, 18]); if (src('src/balance/sim.ts').includes('S-491')) assert.ok(kids.every((c: any, i: number) => Math.abs(c.s - (0.4 + (1 - i) * 0.022)) < 1e-6) && src('src/game/CanvasBattleEngine.ts').includes("cr.s + (cr.type === 'rifthydra' ? (1 - i) * 0.022 : 0)"));
  const line = "cr.type === 'crystalspider' || cr.type === 'rifthydra' ? (i - 1) * 18"; assert.ok(src('src/game/CanvasBattleEngine.ts').includes(line) && src('src/balance/sim.ts').includes(line)); assert.ok(L.zapCannotHurt(L.CREATURES.nullswarm));
});
ok('older levels, towers, creatures, ground, scout reports and Test Plans unchanged', () => {
  for (const id of LB.LEVEL_ORDER) { if (id === ID) continue; assert.equal(js(L.LEVELS[id]), js(LB.LEVELS[id]), id); assert.equal(js(SR.SCOUT_REPORTS[id]), js(SB.SCOUT_REPORTS[id]), id); assert.equal(js(BG.BUILD_GROUND[id]), js(BB.BUILD_GROUND[id]), id); assert.equal(js(TP.plansFor(id, 'normal')), js(TB.plansFor(id, 'normal')), id); }
  for (const k in LB.DEFENDERS) assert.equal(js(L.DEFENDERS[k]), js(LB.DEFENDERS[k]), k); for (const k in LB.CREATURES) assert.equal(js(L.CREATURES[k]), js(LB.CREATURES[k]), k);
  for (const k of ['realWords', 'runes', 'vowels', 'lockGroups', 'lockNames', 'cutscenes']) assert.equal(js(lv[k]), js(LB.LEVELS[ID][k]), k);
});
ok('the Lab: smart plans A, C and E are legal and win Normal', () => {
  for (const k of ['A', 'A_hard', 'C', 'E']) { const r = SIM.simulateBattle({ levelId: ID, difficulty: 'normal', towerPlan: smart(k), readingAccuracy: 0.6, dt: 0.05, seed: 101, readMode: 'speak', playBonusSurge: false, maxWaves: 25, strictBuildOrder: false, validatePlacement: true, useHeroPowers: true, buyDuringWaves: true, spendLeftoverCrystals: true, preservePlanOrder: true, saveHeroPowersForFinal: false }); assert.equal(r.win, true, k); assert.equal(r.placementWarnings.length, 0, k); }
});
console.log(`${pass} of ${n} passed`); process.exit(pass === n ? 0 : 1);
