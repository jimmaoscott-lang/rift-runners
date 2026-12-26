// S-469 to S-471 test (W8-L2 Null Field World batch) (Claude's, not copied into the Studio). Run from the Studio root:
//   BASE=<the Studio with S-466 on> node_modules/.bin/tsx <this file>     env REPO = the director's repo (default /home/user/rift-runners)
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
import * as path from 'node:path';
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const here = process.cwd(), REPO = process.env.REPO || '/home/user/rift-runners', BASE = process.env.BASE!, ID = 'w8-l2';
const imp = (r: string, f: string) => import(path.join(r, f)) as Promise<any>;
const L = await imp(here, 'src/data/level1.ts'), PC = await imp(here, 'src/balance/planned/plannedCreatures.ts'), PD = await imp(here, 'src/balance/planned/plannedDefs.ts');
const IN = await imp(here, 'src/data/intel.ts'), SR = await imp(here, 'src/data/scoutReports.ts'), SP = await imp(here, 'src/game/sprites.ts'), BG = await imp(here, 'src/data/buildGround.ts'), SIM = await imp(here, 'src/balance/sim.ts'), TP = await imp(here, 'src/balance/testPlans.ts');
const LB = await imp(BASE, 'src/data/level1.ts'), SB = await imp(BASE, 'src/data/scoutReports.ts'), LG = await imp(here, 'src/data/loadoutGroups.ts'), RE = await imp(here, 'src/balance/readingExtras.ts'), TB = await imp(BASE, 'src/balance/testPlans.ts'), BB = await imp(BASE, 'src/data/buildGround.ts');
let n = 0, pass = 0;
function ok(name: string, fn: () => void) { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message.slice(0, 600)); } }
const lv = L.LEVELS[ID], js = (a: any) => JSON.stringify(a, (_k, v) => (typeof v === 'function' ? String(v) : v)), J = (a: any) => JSON.parse(JSON.stringify(a));
const rd = (f: string) => fs.readFileSync(path.join(REPO, f), 'utf8'), src = (f: string) => fs.readFileSync(path.join(here, f), 'utf8');
const doc = rd('docs/W8-L2-ORDERS.md'), map = JSON.parse(rd('tools/power-plan/step9w8l2/map_traced.json')), wv = JSON.parse(rd('tools/power-plan/step9w8l2/waves_traced.json'));
const smart = (k: string) => JSON.parse(rd(`tools/power-plan/step9w8l2/smart/${k}_traced.json`));
const lists = [lv.waves, lv.wavesByDifficulty?.easy];
ok('Photon Spire: planned cost, reach, damage, rate, chain and jump, true damage, no limit, both specialties open, card text, Light group, target buttons', () => {
  const d = L.DEFENDERS.photonspire, p = PD.PLANNED_DEFENDERS.photonspire;
  for (const k of ['cost', 'up', 'damageType', 'behavior', 'kind']) assert.deepEqual(J(d[k]), J(p[k]), k);
  const F = ['dmg', 'range', 'rate', 'chain'], jump = (x: any) => x.chainRange || 3.4;
  d.levels.forEach((x: any, i: number) => { for (const k of F) assert.equal(x[k], p.levels[i][k], k + i); assert.equal(x.chainRange, jump(p.levels[i])); });
  for (const k of ['a', 'b']) { for (const f of F) assert.equal(d.spec[k].stats[f], p.spec[k].stats[f], k + f); assert.equal(d.spec[k].stats.chainRange, jump(p.spec[k].stats)); assert.equal(d.spec[k].cost, p.spec[k].cost); assert.equal(L.specOpensLabel(lv, 'photonspire', k), null); }
  assert.equal(SIM.DEFENDER_FIELD_LIMITS.photonspire, undefined); assert.equal(L.ALL_DEFENDER_ORDER.at(-1), 'photonspire');
  assert.ok(doc.includes(d.desc) && doc.includes(d.spec.b.desc) && doc.includes(d.spec.a.desc.replace('A longer', 'A longer')));
  assert.ok(src('src/data/ellSpanish.ts').includes("nameEs: 'Torre de Fotones'")); assert.ok(src('src/components/BattleHUD.tsx').includes("'photon', 'photonspire'].includes(snap.selectedDef.type)")); assert.ok(LG.LOADOUT_GROUPS.find((g: any) => g.id === 'light').members.includes('photonspire'));
  assert.deepEqual(L.ALL_DEFENDER_ORDER.filter((t: string) => LG.LOADOUT_GROUPS.filter((g: any) => g.members.includes(t)).length !== 1), []);
});
ok('Null Swarm and Mirror Knight: planned numbers, cards with Spanish, pictures, and the cards are true', () => {
  for (const id of ['nullswarm', 'mirrorknight']) {
    const g = J(L.CREATURES[id]), p = J(PC.PLANNED_CREATURES[id]); for (const k of ['hp', 'speed', 'anchor', 'shards', 'hit', 'size', 'flying', 'phase', 'armor', 'slowResist', 'camo', 'shielded', 'electricResist', 'laserResist']) assert.deepEqual(g[k], p[k], id + ' ' + k);
    const k = IN.getCreatureIntel(id); assert.ok(k.esDoes && k.esBeats); assert.ok(doc.includes(k.does + ' ' + k.beats), id);
  }
  assert.ok(L.zapCannotHurt(L.CREATURES.nullswarm) && !L.zapCannotHurt(L.CREATURES.mirrorknight)); assert.ok(L.laserCannotHurt(L.CREATURES.mirrorknight) && !L.laserCannotHurt(L.CREATURES.nullswarm));
  for (const id of ['photonspire', 'nullswarm', 'mirrorknight']) assert.ok(fs.existsSync(path.join(here, SP.SPRITE_URLS[id])), id); assert.deepEqual(TP.missingIntel(ID), []);
});
ok('map, ground, waves, health, crystals, towers as the Lab files', () => {
  assert.equal(SP.MAP_URLS[ID], lv.backdropImage); assert.ok(lv.backdropImage.includes('null_field') && fs.existsSync(path.join(here, lv.backdropImage)));
  for (const k of ['backdropImage', 'pathUv', 'extraPathsUv', 'riftUv', 'extraRiftsUv', 'campUv', 'wardenUv', 'riverUv', 'noBuildZones', 'noBuildPolys', 'bridgePolys', 'waterPolys']) assert.deepEqual(J(lv[k] ?? []), map[k] ?? [], k);
  const rows = rd('tools/placement/w8l2/buildGround_w8l2.ts'); assert.deepEqual(J(BG.BUILD_GROUND[ID]), J(new Function('return {' + rows.slice(rows.indexOf("'w8-l2':")) + '}')()[ID]));
  const clean = (x: any) => J(x).map((v: any) => ({ hp: v.hp, groups: v.groups }));
  assert.deepEqual(clean(lists[0]), clean(wv.waves)); assert.deepEqual(clean(lists[1]), clean(wv.wavesEasy)); assert.deepEqual(Object.keys(lv.wavesByDifficulty), ['easy']);
  assert.deepEqual(lv.balance, { easy: 0.16, normal: 0.4, hard: 0.52, expert: 0.56 }); assert.deepEqual(lv.balance, wv.balance); assert.deepEqual(lv.trapPower, wv.trapPower); assert.deepEqual(lv.countScale, wv.countScale); assert.equal(lv.startCrystals, 820);
  assert.deepEqual(lv.lockedSpecs, {}); assert.deepEqual(lv.defenders, [...L.LEVELS['w8-l1'].defenders, 'photonspire']); assert.equal(lv.waves.length, 7); assert.equal(lv.minWaves ?? 7, 7);
  for (const k of ['boss', 'seal', 'finalBoost', 'waterPolys', 'sharesFirstRift']) assert.ok(!lv[k] || !lv[k].length, k); assert.equal(Boolean(lv.separateRoads), false);
});
const order = (groups: any[]) => [...new Set([...groups].sort((a, b) => (a.delay || 0) - (b.delay || 0)).map((g) => g.type))];
ok('scout reports: Waves 2 to 7, pictures match the waves on both lists, 2, 4 and 6 are the ones that open, the creature named is in the wave on Easy too', () => {
  const rs = SR.SCOUT_REPORTS[ID]; assert.deepEqual(rs.map((r: any) => r.wave), [2, 3, 4, 5, 6, 7]); const all = Object.values<any>(SR.SCOUT_REPORTS).flat(); assert.equal(new Set(all.map((r: any) => r.id)).size, all.length, 'ids');
  const rule = RE.getReadingExtrasRule(lv); assert.deepEqual([1, 2, 3, 4, 5, 6, 7].filter((n) => RE.getGapExtra(rule, n, 7) === 'scout'), [2, 4, 6]);
  for (const r of rs) {
    assert.ok(!r.final); assert.ok(doc.includes('. ' + r.text), r.id); assert.equal(new Set([r.answer, ...r.others]).size, 3); assert.ok(r.questionEs); assert.ok(!r.text.toLowerCase().split(/[^a-z]+/).includes(r.answer), r.id + ' answer in the text');
    for (const list of lists) { const got = order(list[r.wave - 1].groups); if (list === lists[0]) assert.deepEqual(got, r.named, r.id); else assert.ok(got.every((t: string) => r.named.includes(t)), r.id + ' easy');
      if (/null swarm/i.test(r.text)) assert.ok(got.includes('nullswarm'), r.id); if (/glass knight/i.test(r.text)) assert.ok(got.includes('mirrorknight'), r.id); }
  }
});
const spots = smart('A').filter((t: any) => !['spike', 'shocktrap', 'fog', 'chrono'].includes(t.type));
function fight(type: string, towers: string[]) {
  const keep = lv.waves; lv.waves = [{ hp: 1, groups: [{ type, count: 1, gap: 2, path: 0 }] }, ...keep.slice(1)];
  const plan = towers.map((t, i) => ({ id: 'g' + i, type: t, position: J(spots[i].position), buyBeforeWave: 1, upgrades: [], targetMode: 'first', order: i }));
  try { return SIM.simulateBattle({ levelId: ID, difficulty: 'normal', towerPlan: plan, readingAccuracy: 1, seed: 1, maxWaves: 1, overrideStartCrystals: 99999, overrideBalanceScale: 1 }).combatReport.damageByWeapon; } finally { lv.waves = keep; }
}
ok('the Lab: a Tesla does nothing to a Null Swarm, light does nothing to a Mirror Knight, and nothing comes off a Photon Spire hit', () => {
  assert.equal(fight('nullswarm', ['tesla', 'tesla']).tesla || 0, 0); const n = fight('nullswarm', ['photonspire']).photonspire; assert.ok(n > 0, String(n));
  for (const t of ['laser', 'prism', 'orbital', 'ion']) assert.equal(fight('mirrorknight', [t, t])[t] || 0, 0, t);
  const h = fight('mirrorknight', ['photonspire']).photonspire; assert.ok(h > 0 && Math.abs(h / 16 - Math.round(h / 16)) < 1e-6, String(h)); assert.ok(fight('riftwraith', ['photonspire']).photonspire > 0);
});
ok('the Lab: a road trap on the crossing hurts a creature on both passes, and most of the crossing takes one', () => {
  const at = (u: number, v: number) => { const keep = lv.waves; lv.waves = [{ hp: 1, groups: [{ type: 'voidhulk', count: 1, gap: 2, path: 0 }] }, ...keep.slice(1)]; try { const r = SIM.simulateBattle({ levelId: ID, difficulty: 'normal', towerPlan: [{ id: 'g', type: 'spike', position: { u, v }, buyBeforeWave: 1, upgrades: [], targetMode: 'first', order: 0 }], readingAccuracy: 1, seed: 1, maxWaves: 1, overrideStartCrystals: 99999, overrideBalanceScale: 1 }); return [r.combatReport.damageByWeapon.spike || 0, r.placementWarnings.length]; } finally { lv.waves = keep; } };
  const [x, bad] = at(0.4687, 0.4128), [one] = at(0.4704, 0.6829); assert.equal(bad, 0); assert.ok(one > 0 && x > one * 1.6 && x < one * 2.6, `${x} on the crossing, ${one} on the flat`); console.log('     trap harm: crossing', Math.round(x), 'flat road', Math.round(one));
  const sim = new SIM.__Sim({ levelId: ID, difficulty: 'normal', towerPlan: [], readingAccuracy: 1, seed: 1 }); let ok_ = 0, n_ = 0; for (let a = 0; a < 12; a++) for (const r of [0, 12, 24]) { n_++; if (sim.evaluateFreePlacement(750 + r * Math.cos(a), 371.5 + r * Math.sin(a), 'spike').valid) ok_++; } assert.equal(ok_, n_, `${ok_} of ${n_}`);
});
ok("the Gamma Ray's glow does half here and full harm on Rift Edge (Lab); the game scales the same line", () => {
  const own = lv.trapPower; const half = fight('voidhulk', ['gammaray']).gammaray; lv.trapPower = { chrono: 0.4 }; const full = fight('voidhulk', ['gammaray']).gammaray; lv.trapPower = own; assert.ok(half < full * 0.75, `${half} of ${full}`);
  const e = src('src/game/CanvasBattleEngine.ts'); assert.equal(e.split("(cr.glowDps || 0) * trapPowerFor(this.level, 'gammaray') * dt").length, 2); assert.equal(L.trapPowerFor(L.LEVELS['w8-l1'], 'gammaray'), 1);
});
ok('older levels, towers, creatures, ground, scout reports and Test Plans unchanged', () => {
  for (const id of LB.LEVEL_ORDER) { if (id === ID) continue; assert.equal(js(L.LEVELS[id]), js(LB.LEVELS[id]), id); assert.equal(js(SR.SCOUT_REPORTS[id]), js(SB.SCOUT_REPORTS[id]), id); assert.equal(js(BG.BUILD_GROUND[id]), js(BB.BUILD_GROUND[id]), id); assert.equal(js(TP.plansFor(id, 'normal')), js(TB.plansFor(id, 'normal')), id); }
  for (const k in LB.DEFENDERS) assert.equal(js(L.DEFENDERS[k]), js(LB.DEFENDERS[k]), k); for (const k in LB.CREATURES) assert.equal(js(L.CREATURES[k]), js(LB.CREATURES[k]), k);
  for (const k of ['realWords', 'runes', 'vowels', 'cutscenes']) assert.equal(js(lv[k]), js(LB.LEVELS[ID][k]), k);
});
ok('the Lab: smart plans A, C and E are legal and win Normal', () => {
  for (const k of ['A', 'C', 'E']) { const r = SIM.simulateBattle({ levelId: ID, difficulty: 'normal', towerPlan: smart(k), readingAccuracy: 0.6, dt: 0.05, seed: 101, readMode: 'speak', playBonusSurge: false, maxWaves: 25, strictBuildOrder: false, validatePlacement: true, useHeroPowers: true, buyDuringWaves: true, spendLeftoverCrystals: true, preservePlanOrder: true, saveHeroPowersForFinal: false }); assert.equal(r.win, true, k); assert.equal(r.placementWarnings.length, 0, k); }
});
console.log(`${pass} of ${n} passed`); process.exit(pass === n ? 0 : 1);
