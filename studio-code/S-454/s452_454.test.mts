// S-452 to S-454 test (W8-L1 Rift Edge World batch) (Claude's, not copied into the Studio). Run from the Studio root:
//   BASE=<the Studio with S-449 on> node_modules/.bin/tsx <this file>     env REPO = the director's repo (default /home/user/rift-runners)
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
import * as path from 'node:path';
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const here = process.cwd(), REPO = process.env.REPO || '/home/user/rift-runners', BASE = process.env.BASE!, ID = 'w8-l1';
const imp = (r: string, f: string) => import(path.join(r, f)) as Promise<any>;
const L = await imp(here, 'src/data/level1.ts'), PC = await imp(here, 'src/balance/planned/plannedCreatures.ts'), PD = await imp(here, 'src/balance/planned/plannedDefs.ts');
const IN = await imp(here, 'src/data/intel.ts'), SR = await imp(here, 'src/data/scoutReports.ts'), SP = await imp(here, 'src/game/sprites.ts'), BG = await imp(here, 'src/data/buildGround.ts'), SIM = await imp(here, 'src/balance/sim.ts'), TP = await imp(here, 'src/balance/testPlans.ts');
const LB = await imp(BASE, 'src/data/level1.ts'), SB = await imp(BASE, 'src/data/scoutReports.ts'), TB = await imp(BASE, 'src/balance/testPlans.ts'), BB = await imp(BASE, 'src/data/buildGround.ts');
let n = 0, pass = 0;
function ok(name: string, fn: () => void) { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message.slice(0, 600)); } }
const lv = L.LEVELS[ID], js = (a: any) => JSON.stringify(a, (_k, v) => (typeof v === 'function' ? String(v) : v)), J = (a: any) => JSON.parse(JSON.stringify(a));
const rd = (f: string) => fs.readFileSync(path.join(REPO, f), 'utf8'), src = (f: string) => fs.readFileSync(path.join(here, f), 'utf8');
const doc = rd('docs/W8-L1-ORDERS.md'), map = JSON.parse(rd('tools/power-plan/step9w8l1/map_traced.json')), wv = JSON.parse(rd('tools/power-plan/step9w8l1/waves_traced.json'));
const smart = (k: string) => JSON.parse(rd(`tools/power-plan/step9w8l1/smart/${k}_traced.json`));
const lists = [lv.waves, lv.wavesByDifficulty?.easy];
ok('Photon Cannon: planned cost, reach, damage, rate and blast, true damage, no limit, both specialties open, card text, target buttons', () => {
  const d = L.DEFENDERS.photon, p = PD.PLANNED_DEFENDERS.photon;
  for (const k of ['cost', 'up', 'damageType', 'behavior', 'kind']) assert.deepEqual(J(d[k]), J(p[k]), k);
  d.levels.forEach((x: any, i: number) => { for (const k of ['dmg', 'range', 'rate', 'splash']) assert.equal(x[k], p.levels[i][k], k + i); });
  for (const k of ['a', 'b']) { for (const f of ['dmg', 'range', 'rate', 'splash']) assert.equal(d.spec[k].stats[f], p.spec[k].stats[f], k + f); assert.equal(d.spec[k].cost, p.spec[k].cost); assert.equal(L.specOpensLabel(lv, 'photon', k), null); }
  assert.equal(SIM.DEFENDER_FIELD_LIMITS.photon, undefined); assert.equal(L.ALL_DEFENDER_ORDER.at(-1), 'photon');
  for (const t of [d.desc, d.spec.a.desc, d.spec.b.desc]) assert.ok(doc.includes(t), t);
  assert.ok(src('src/data/ellSpanish.ts').includes("nameEs: 'Cañón de Fotones'")); assert.ok(src('src/components/BattleHUD.tsx').includes("'phasesniper', 'photon'].includes(snap.selectedDef.type)"));
});
ok('Rift Wraith and Void Hulk: planned numbers, cards with Spanish, pictures', () => {
  for (const id of ['riftwraith', 'voidhulk']) {
    const g = J(L.CREATURES[id]), p = J(PC.PLANNED_CREATURES[id]); for (const k of ['hp', 'speed', 'anchor', 'shards', 'hit', 'size', 'flying', 'phase', 'armor', 'slowResist', 'camo', 'shielded']) assert.deepEqual(g[k], p[k], id + ' ' + k);
    const k = IN.getCreatureIntel(id); assert.ok(k.esDoes && k.esBeats); assert.ok(doc.includes(k.does) && doc.includes(k.beats), id);
  }
  for (const id of ['photon', 'riftwraith', 'voidhulk']) assert.ok(fs.existsSync(path.join(here, SP.SPRITE_URLS[id])), id); assert.deepEqual(TP.missingIntel(ID), []);
});
ok('map, ground, waves, health, crystals, towers as the Lab files', () => {
  assert.equal(SP.MAP_URLS[ID], lv.backdropImage); assert.ok(lv.backdropImage.includes('rift_edge') && fs.existsSync(path.join(here, lv.backdropImage)));
  for (const k of ['backdropImage', 'pathUv', 'extraPathsUv', 'riftUv', 'extraRiftsUv', 'campUv', 'wardenUv', 'riverUv', 'noBuildZones', 'noBuildPolys', 'bridgePolys', 'waterPolys']) assert.deepEqual(J(lv[k] ?? []), map[k] ?? [], k);
  const rows = rd('tools/placement/w8l1/buildGround_w8l1.ts'); assert.deepEqual(J(BG.BUILD_GROUND[ID]), J(new Function('return {' + rows.slice(rows.indexOf("'w8-l1':")) + '}')()[ID]));
  const clean = (x: any) => J(x).map((v: any) => ({ hp: v.hp, groups: v.groups }));
  assert.deepEqual(clean(lists[0]), clean(wv.waves)); assert.deepEqual(clean(lists[1]), clean(wv.wavesEasy)); assert.deepEqual(Object.keys(lv.wavesByDifficulty), ['easy']);
  assert.deepEqual(lv.balance, { easy: 0.12, normal: 0.3, hard: 0.36, expert: 0.38 }); assert.deepEqual(lv.balance, wv.balance); assert.deepEqual(lv.trapPower, wv.trapPower); assert.deepEqual(lv.countScale, wv.countScale); assert.equal(lv.startCrystals, 820);
  assert.deepEqual(lv.lockedSpecs, {}); assert.deepEqual(lv.defenders, [...L.LEVELS['w7-l5'].defenders, 'photon']); assert.equal(lv.waves.length, 7); assert.equal(lv.minWaves ?? 7, 7);
  for (const k of ['boss', 'seal', 'finalBoost', 'waterPolys', 'sharesFirstRift']) assert.ok(!lv[k] || !lv[k].length, k); assert.equal(Boolean(lv.separateRoads), false);
});
const order = (groups: any[]) => [...new Set([...groups].sort((a, b) => (a.delay || 0) - (b.delay || 0)).map((g) => g.type))];
ok('scout reports: pictures match the waves on both lists, one and two are true at every count, no Final Wave report', () => {
  const rs = SR.SCOUT_REPORTS[ID]; assert.deepEqual(rs.map((r: any) => r.wave), [2, 3, 4, 5, 6, 7]); const all = Object.values<any>(SR.SCOUT_REPORTS).flat(); assert.equal(new Set(all.map((r: any) => r.id)).size, all.length, 'ids');
  const NAMES: any = { riftwraith: ['rift wraith', 'rift wraiths'], voidhulk: ['hulk', 'hulks'], sandwraith: ['sand wraith', 'sand wraiths'], shadowtwin: ['shadow twin', 'shadow twins'], vaultdrake: ['vault drake', 'vault drakes'], gildedbeetle: ['gold beetle', 'gold beetles'], runegolem: ['rune golem', 'rune golems'], crystalspider: ['glass spider', 'glass spiders'], vaultguardian: ['stone giant', 'stone giants'], gundrone: ['hornet', 'hornets'], jettrooper: ['jet', 'jets'] };
  for (const r of rs) {
    assert.ok(!r.final); assert.ok(doc.includes(`> Wave ${r.wave}. ${r.text}`), r.id); assert.equal(new Set([r.answer, ...r.others]).size, 3); assert.ok(r.questionEs && r.question.includes('...'));
    for (const list of lists) for (const scale of [1, lv.countScale?.expert || 1]) {
      const gs = list[r.wave - 1].groups; assert.deepEqual(order(gs), r.named, r.id);
      for (const [t, [one, many]] of Object.entries<any>(NAMES)) { const c = gs.filter((g: any) => g.type === t).reduce((a: number, g: any) => a + Math.max(1, Math.round(g.count * scale)), 0); if (!c) continue; const low = r.text.toLowerCase();
        if (low.includes(`${one} or two`)) assert.ok(c <= 2, `${r.id} ${t} ${c}`); else if (new RegExp(`\\b${many}\\b`).test(low)) assert.ok(c >= 2, `${r.id} ${t} ${c}`); else if (new RegExp(`\\b(a|one|the first) ${one}\\b`).test(low)) assert.equal(c, 1, `${r.id} ${t} ${c}`); else console.log('     read by eye:', r.id, t, c); }
    }
  }
});
const spots = smart('A').filter((t: any) => !['spike', 'shocktrap', 'fog', 'chrono'].includes(t.type));
function fight(type: string, towers: string[]) {
  const keep = lv.waves; lv.waves = [{ hp: 1, groups: [{ type, count: 1, gap: 2, path: 0 }] }, ...keep.slice(1)];
  const plan = towers.map((t, i) => ({ id: 'g' + i, type: t, position: J(spots[i].position), buyBeforeWave: 1, upgrades: [], targetMode: 'first', order: i }));
  try { return SIM.simulateBattle({ levelId: ID, difficulty: 'normal', towerPlan: plan, readingAccuracy: 1, seed: 1, maxWaves: 1, overrideStartCrystals: 99999, overrideBalanceScale: 1 }).combatReport.damageByWeapon; } finally { lv.waves = keep; }
}
ok('the Lab: arrows do nothing to a Rift Wraith, the Photon Cannon hurts it, and a coat takes nothing off a Photon hit', () => {
  assert.equal(fight('riftwraith', ['archer', 'archer', 'archer']).archer || 0, 0); assert.ok(fight('riftwraith', ['photon', 'photon', 'photon']).photon > 0);
  const h = fight('voidhulk', ['photon']).photon; assert.ok(h > 0 && Math.abs(h / 47 - Math.round(h / 47)) < 1e-6, String(h));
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
