// S-420 to S-422 test (W7-L4 Shifting Sands World batch) (Claude's, not copied into the Studio). Run from the Studio root:
//   BASE=<the Studio with S-416 on> node_modules/.bin/tsx <this file>     env REPO = the director's repo (default /home/user/rift-runners)
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
import * as path from 'node:path';
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const here = process.cwd(), REPO = process.env.REPO || '/home/user/rift-runners', BASE = process.env.BASE!;
const imp = (r: string, f: string) => import(path.join(r, f)) as Promise<any>;
const L = await imp(here, 'src/data/level1.ts'), PC = await imp(here, 'src/balance/planned/plannedCreatures.ts'), PD = await imp(here, 'src/balance/planned/plannedDefs.ts');
const IN = await imp(here, 'src/data/intel.ts'), ES = await imp(here, 'src/data/ellSpanish.ts'), SR = await imp(here, 'src/data/scoutReports.ts'), RX = await imp(here, 'src/balance/readingExtras.ts');
const SP = await imp(here, 'src/game/sprites.ts'), BG = await imp(here, 'src/data/buildGround.ts'), SIM = await imp(here, 'src/balance/sim.ts'), TP = await imp(here, 'src/balance/testPlans.ts');
const LB = await imp(BASE, 'src/data/level1.ts'), SB = await imp(BASE, 'src/data/scoutReports.ts'), TB = await imp(BASE, 'src/balance/testPlans.ts'), BB = await imp(BASE, 'src/data/buildGround.ts');
let n = 0, pass = 0;
function ok(name: string, fn: () => void) { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message.slice(0, 600)); } }
const lv = L.LEVELS['w7-l4'], l1 = L.LEVELS['w7-l3'], js = (a: any) => JSON.stringify(a, (_k, v) => (typeof v === 'function' ? String(v) : v)), J = (a: any) => JSON.parse(JSON.stringify(a));
const doc = fs.readFileSync(path.join(REPO, 'docs/W7-L4-ORDERS.md'), 'utf8');
const eng = fs.readFileSync(path.join(here, 'src/game/CanvasBattleEngine.ts'), 'utf8'), hud = fs.readFileSync(path.join(here, 'src/components/BattleHUD.tsx'), 'utf8');
const map = JSON.parse(fs.readFileSync(path.join(REPO, 'tools/power-plan/step9w7l4/map_traced.json'), 'utf8')), wv = JSON.parse(fs.readFileSync(path.join(REPO, 'tools/power-plan/step9w7l4/waves_traced.json'), 'utf8'));
ok('Ion Beam: planned cost, reach, damage, growth and break time, Ion Storm opens in World 8, card text, target buttons', () => {
  const d = L.DEFENDERS.ion, p = PD.PLANNED_DEFENDERS.ion;
  for (const k of ['cost', 'up', 'behavior', 'damageType', 'breaksPhase']) assert.deepEqual(J(d[k]), J(p[k]), k);
  d.levels.forEach((x: any, i: number) => assert.deepEqual(J(x), { ...p.levels[i], hitsAir: true })); for (const k of ['a', 'b']) { assert.deepEqual(J(d.spec[k].stats), { ...p.spec[k].stats, hitsAir: true }); assert.equal(d.spec[k].cost, p.spec[k].cost); }
  assert.equal(L.specOpensLabel(lv, 'ion', 'a'), 'Opens in World 8'); assert.equal(L.specOpensLabel(lv, 'ion', 'b'), null); assert.equal(L.specOpensLabel(lv, 'gammaray', 'a'), 'Opens in World 8');
  for (const [n, t] of [['Ion Beam', d.desc], ['Ion Storm', d.spec.a.desc], ['Ion Spear', d.spec.b.desc]]) assert.ok(doc.includes(`> ${n}: ${t}`), t);
  assert.ok(ES.SPANISH_DEFENDERS?.ion || fs.readFileSync(path.join(here, 'src/data/ellSpanish.ts'), 'utf8').includes("nameEs: 'Rayo de Iones'"));
  assert.equal(L.ALL_DEFENDER_ORDER.at(-1), 'ion'); assert.ok(/'gammaray', 'ion'\]\.includes\(snap\.selectedDef\.type\)/.test(hud));
});
ok('the sand rule: light and true damage always, everything once solid; other creatures never stopped', () => {
  const c = L.CREATURES.sandwraith; for (const t of ['arrow', 'fire', 'electric', 'frost', 'gravity', 'physical', 'rail', 'acid', undefined]) { assert.equal(L.phaseStops(c, t, false), true, String(t)); assert.equal(L.phaseStops(c, t, true), false); }
  for (const t of ['laser', 'true']) assert.equal(L.phaseStops(c, t, false), false); for (const k in L.CREATURES) if (k !== 'sandwraith') assert.equal(L.phaseStops(L.CREATURES[k], 'arrow', false), false, k);
});
ok('Sand Wraith and Shadow Twin: planned numbers, cards, pictures', () => {
  for (const id of ['sandwraith', 'shadowtwin']) {
    const g = J(L.CREATURES[id]), p = J(PC.PLANNED_CREATURES[id]); delete p.first; if (id === 'shadowtwin') p.camoEasyVisible = true; assert.deepEqual(g, p, id);
    const k = IN.getCreatureIntel(id); assert.ok(k.esDoes && k.esBeats); assert.ok(doc.includes(`> ${L.CREATURES[id].name}: ${k.does} ${k.beats}`), id);
  }
  for (const id of ['ion', 'sandwraith', 'shadowtwin']) assert.ok(fs.existsSync(path.join(here, SP.SPRITE_URLS[id])), id);
  assert.deepEqual(TP.missingIntel('w7-l4'), []); assert.deepEqual(L.CREATURES.shadowtwin.splitsInto, { type: 'glyphwisp', count: 2 }); assert.equal(L.CREATURES.sandwraith.phase, true);
});
ok('map, ground, waves, health, crystals, towers as the Lab files', () => {
  assert.equal(SP.MAP_URLS['w7-l4'], lv.backdropImage); assert.ok(fs.existsSync(path.join(here, lv.backdropImage)));
  for (const k of ['backdropImage', 'pathUv', 'extraPathsUv', 'riftUv', 'extraRiftsUv', 'campUv', 'wardenUv', 'riverUv', 'noBuildZones', 'noBuildPolys', 'bridgePolys', 'waterPolys']) assert.deepEqual(J(lv[k] ?? []), map[k] ?? [], k);
  const rows = fs.readFileSync(path.join(REPO, 'tools/placement/w7l4/buildGround_w7l4.ts'), 'utf8'); const want = new Function('return {' + rows.slice(rows.indexOf("'w7-l4':")) + '}')()['w7-l4'];
  assert.deepEqual(J(BG.BUILD_GROUND['w7-l4']), J(want));
  const clean = (x: any) => J(x).map((v: any) => ({ hp: v.hp, groups: v.groups }));
  assert.deepEqual(clean(lv.waves), clean(wv.waves)); assert.deepEqual(clean(lv.wavesByDifficulty.easy), clean(wv.wavesEasy)); assert.deepEqual(clean(lv.wavesByDifficulty.normal), clean(wv.wavesNormal)); assert.deepEqual(Object.keys(lv.wavesByDifficulty), ['easy', 'normal']);
  assert.deepEqual(lv.balance, wv.balance); assert.deepEqual(lv.countScale, { expert: 1.1 }); assert.equal(lv.startCrystals, 760); assert.deepEqual(lv.trapPower, { chrono: 0.4 }); assert.deepEqual(lv.lockedSpecs, { arclance: 'a', gammaray: 'a', ion: 'a' }); assert.deepEqual(lv.defenders, [...l1.defenders, 'ion']); assert.equal(lv.minWaves, 7); assert.ok(!lv.separateRoads);
  for (const list of [lv.waves, lv.wavesByDifficulty.normal, lv.wavesByDifficulty.easy]) for (let i = 1; i < 7; i++) assert.notEqual(list[i].groups[0].type, list[i - 1].groups[0].type);
});
function order(wave: any): string[] { const out: string[] = []; for (const g of [...wave.groups].sort((a: any, b: any) => (a.delay || 0) - (b.delay || 0))) if (!out.includes(g.type)) out.push(g.type); return out; }
ok('scout reports: the pictures match the waves on both lists, and what each text says is true', () => {
  const rs = SR.SCOUT_REPORTS['w7-l4']; assert.deepEqual(rs.map((r: any) => r.wave), [2, 3, 4, 5, 6, 7]); const seen = new Set(Object.entries<any>(SR.SCOUT_REPORTS).flatMap(([, a]) => a.map((r: any) => r.id))); assert.equal(seen.size, Object.values<any>(SR.SCOUT_REPORTS).flat().length, 'ids');
  for (const r of rs) {
    for (const list of [lv.waves, lv.wavesByDifficulty.normal, lv.wavesByDifficulty.easy]) assert.deepEqual(order(list[r.wave - 1]), r.named, r.id);
    assert.ok(doc.includes(`> Wave ${r.wave}. ${r.text}`), r.id); assert.ok(doc.includes(r.question), r.question); assert.equal(new Set([r.answer, ...r.others]).size, 3); assert.ok(r.questionEs);
    const s = r.text.split(/[.!?]/).filter((x: string) => x.trim()).length; assert.ok(s >= 3 && s <= 5, r.id + ' ' + s);
  }
  for (const list of [lv.waves, lv.wavesByDifficulty.normal, lv.wavesByDifficulty.easy]) for (const scale of [1, 1.1]) {
    const cnt = (w: number, t: string) => list[w - 1].groups.filter((x: any) => x.type === t).reduce((a: number, x: any) => a + Math.max(1, Math.round(x.count * scale)), 0);
    assert.equal(cnt(1, 'sandwraith'), 1); assert.ok(list[0].groups.at(-1).type === 'sandwraith' && list[0].groups.at(-1).path === 0 && list[1].groups.at(-1).type === 'shadowtwin' && list[1].groups.at(-1).path === 1, 'first ones alone, west then east');
    for (const [w, t] of [[2, 'gildedbeetle'], [3, 'runegolem'], [3, 'shadowtwin'], [5, 'runegolem'], [7, 'runegolem']] as any) assert.equal(cnt(w, t), 1, `one ${t} in wave ${w}`); assert.equal(cnt(2, 'shadowtwin'), 2);
    for (const [w, t] of [[2, 'glyphwisp'], [3, 'sandwraith'], [4, 'shadowtwin'], [4, 'sandwraith'], [4, 'gildedbeetle'], [5, 'crystalspider'], [5, 'shadowtwin'], [6, 'gildedbeetle'], [6, 'glyphwisp'], [7, 'crystalspider'], [7, 'gildedbeetle']] as any) assert.ok(cnt(w, t) <= 2, `one or two ${t} in wave ${w}`);
    for (const [w, t] of [[5, 'sandwraith'], [6, 'shadowtwin'], [6, 'sandwraith'], [7, 'sandwraith'], [7, 'shadowtwin'], [2, 'gundrone'], [6, 'gundrone'], [5, 'jettrooper'], [5, 'tombswarm']] as any) assert.ok(cnt(w, t) >= 2, `more than one ${t} in wave ${w}`);
  }
});
ok('sand in the Lab: arrows alone do nothing to a wraith; with an Ion Beam beside them they hit it', () => {
  const only = (types: string[]) => { const keep = lv.wavesByDifficulty.easy; lv.wavesByDifficulty.easy = [{ hp: 1, groups: [{ type: 'sandwraith', count: 3, gap: 2, path: 0 }] }, ...keep.slice(1)]; const spots = JSON.parse(fs.readFileSync(path.join(REPO, 'tools/power-plan/step9w7l4/smart/A_traced.json'), 'utf8')).filter((t: any) => !['spike', 'shocktrap', 'fog'].includes(t.type));
    const plan = types.map((type, i) => ({ id: 'g' + i, type, position: J(spots[i].position), buyBeforeWave: 1, upgrades: [], targetMode: 'first', order: i }));
    try { return SIM.simulateBattle({ levelId: 'w7-l4', difficulty: 'easy', towerPlan: plan, readingAccuracy: 1, seed: 1, maxWaves: 1, overrideStartCrystals: 9999, overrideBalanceScale: 1 }).combatReport.damageByWeapon; } finally { lv.wavesByDifficulty.easy = keep; } };
  assert.equal(only(['archer', 'archer', 'archer']).archer || 0, 0); const m = only(['ion', 'archer', 'archer', 'ion']); assert.ok(m.ion > 50, js(m)); assert.ok((m.archer || 0) > 0, js(m));
});
ok('older levels, towers, creatures, ground, scout reports and Test Plans unchanged', () => {
  for (const id of LB.LEVEL_ORDER) { const a = { ...L.LEVELS[id] }, b = { ...LB.LEVELS[id] }; if (id === 'w7-l4') continue; assert.equal(js(a), js(b), id); assert.equal(js(SR.SCOUT_REPORTS[id]), js(SB.SCOUT_REPORTS[id]), id); assert.equal(js(BG.BUILD_GROUND[id]), js(BB.BUILD_GROUND[id]), id); assert.equal(js(TP.plansFor(id, 'normal')), js(TB.plansFor(id, 'normal')), id); }
  for (const k in LB.DEFENDERS) assert.equal(js(L.DEFENDERS[k]), js(LB.DEFENDERS[k]), k); for (const k in LB.CREATURES) assert.equal(js(L.CREATURES[k]), js(LB.CREATURES[k]), k);
});
ok('the Lab: smart plans A and C legal and win Normal', () => {
  const run = (plan: any) => SIM.simulateBattle({ levelId: 'w7-l4', difficulty: 'normal', towerPlan: J(plan), readingAccuracy: 0.6, dt: 0.05, seed: 101, readMode: 'speak', playBonusSurge: false, maxWaves: 25, strictBuildOrder: false, validatePlacement: true, useHeroPowers: true, buyDuringWaves: true, spendLeftoverCrystals: true, preservePlanOrder: true, saveHeroPowersForFinal: false });
  for (const k of ['A', 'C', 'E']) { const r = run(JSON.parse(fs.readFileSync(path.join(REPO, `tools/power-plan/step9w7l4/smart/${k}_traced.json`), 'utf8'))); assert.equal(r.win, true, k); assert.equal(r.placementWarnings.length, 0, k); }
});
console.log(`${pass} of ${n} passed`); process.exit(pass === n ? 0 : 1);
