// S-526 to S-528 test (Claude's, not copied into the Studio): Photon Fortress, Rift Champion, the Heart and its call, map, waves, reports.
// Run from a Studio copy root: BASE=<the Studio before S-522> DOC=<docs/W8-L5-ORDERS.md> node_modules/.bin/tsx <this file>
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
import * as path from 'node:path';
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
const here = process.cwd(), BASE = process.env.BASE!, imp = (r: string, f: string) => import(path.join(r, f)) as Promise<any>;
const L = await imp(here, 'src/data/level1.ts'), LB = await imp(BASE, 'src/data/level1.ts'), S = await imp(here, 'src/balance/sim.ts'), SB = await imp(BASE, 'src/balance/sim.ts'), SR = await imp(here, 'src/data/scoutReports.ts'), RB = await imp(BASE, 'src/data/scoutReports.ts');
const I = await imp(here, 'src/data/intel.ts'), E = await imp(here, 'src/data/ellSpanish.ts'), P = await imp(here, 'src/balance/planned/plannedDefs.ts'), PC = await imp(here, 'src/balance/planned/plannedCreatures.ts'), G = await imp(here, 'src/data/loadoutGroups.ts'), TP = await imp(here, 'src/balance/testPlans.ts'), BG = await imp(here, 'src/data/buildGround.ts'), PL = await imp(here, 'src/balance/planned/plannedLevels.ts'), PLB = await imp(BASE, 'src/balance/planned/plannedLevels.ts');
const D = new URL('../../power-plan/step9w8l5/', import.meta.url).pathname, W = JSON.parse(fs.readFileSync(D + 'waves_traced.json', 'utf8')), M = JSON.parse(fs.readFileSync(D + 'map_traced.json', 'utf8')), doc = fs.readFileSync(process.env.DOC!, 'utf8');
let n = 0, pass = 0; function ok(name: string, fn: () => void) { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message.slice(0, 900)); } }
const js = (a: any) => JSON.stringify(a), lv = L.LEVELS['w8-l5'];
ok('the Photon Fortress has the planned numbers, with Final Light 5 wide; no limit; Light group; both specialties open', () => {
  const f = L.DEFENDERS.fortress, p = P.PLANNED_DEFENDERS.fortress; assert.deepEqual([f.cost, f.up, f.behavior, f.damageType], [p.cost, p.up, 'ember', 'true']); assert.deepEqual(f.levels, p.levels); assert.deepEqual(f.spec.a.stats, p.spec.a.stats); assert.deepEqual(f.spec.b.stats, { ...p.spec.b.stats, splash: 5 }); assert.deepEqual([f.spec.a.cost, f.spec.b.cost], [450, 450]);
  assert.equal(S.DEFENDER_FIELD_LIMITS.fortress, undefined); assert.equal(L.ALL_DEFENDER_ORDER.at(-1), 'fortress'); assert.equal(lv.defenders.at(-1), 'fortress'); assert.deepEqual(lv.lockedSpecs, {}); assert.equal(G.LOADOUT_GROUPS.filter((g: any) => g.members.includes('fortress')).length, 1); for (const id of LB.LEVEL_ORDER) assert.ok(!L.LEVELS[id].defenders.includes('fortress'), id);
});
ok('the champion has the planned numbers; the Heart has 6,000 health and nothing can hold it', () => {
  const strip = (o: any) => { const { first, ...x } = o; return x; }; assert.deepEqual(L.CREATURES.riftchampion, strip(PC.PLANNED_CREATURES.riftchampion)); assert.deepEqual(L.CREATURES.heartrift, { ...strip(PC.PLANNED_CREATURES.heartrift), hp: 6000, noHold: true }); assert.deepEqual(L.HEART_RULES, { callAt: [0.66, 0.33], callRoads: [0, 1], callHp: 1 });
});
ok('in the Lab the Heart calls two champions at two thirds and two at one third: one from the west rift and one from the east each time', () => {
  const sim: any = new S.__Sim({ levelId: 'w8-l5', difficulty: 'normal', towerPlan: [], readingAccuracy: 1, dt: 0.05, seed: 5, readMode: 'speak', maxWaves: 1 }); const calls: any[] = []; const o = sim.spawnCreature.bind(sim); sim.spawnCreature = (...a: any[]) => { calls.push(a); return o(...a); };
  sim.creatures = []; o('heartrift', 1, 0.2, 0, false, 2); const h = sim.creatures.at(-1); sim.phase = 'wave';
  for (const f of [0.9, 0.65, 0.6, 0.34, 0.32, 0.1]) { h.hp = h.maxHp * f; sim.stepWaveTick(0.05); } assert.deepEqual(calls.map((c) => [c[0], c[2], c[5]]), [['riftchampion', 0, 0], ['riftchampion', 0, 1], ['riftchampion', 0, 0], ['riftchampion', 0, 1]]);
});
ok('map, waves, health and crystals are the Lab files, word for word', () => {
  for (const k of ['backdropImage', 'pathUv', 'extraPathsUv', 'riftUv', 'extraRiftsUv', 'campUv', 'wardenUv', 'noBuildPolys']) assert.equal(js(lv[k]), js(M[k]), k); assert.equal(js(lv.balance), js(W.balance)); assert.equal(lv.startCrystals, W.start); assert.equal(js(lv.trapPower), js(W.trapPower)); assert.equal(js(lv.countScale), js(W.countScale)); assert.equal(lv.waves.length, 7);
  const norm = (ws: any) => ws.map((w: any) => ({ hp: w.hp, g: w.groups.map((g: any) => [g.type, g.count, g.gap, g.delay || 0, g.path, !!g.finalOnly]) })); assert.deepEqual(norm(lv.waves), norm(W.waves)); assert.deepEqual(norm(lv.wavesByDifficulty.easy), norm(W.wavesEasy)); assert.deepEqual(Object.keys(lv.wavesByDifficulty), ['easy']); assert.ok(fs.existsSync(here + lv.backdropImage)); assert.ok(BG.BUILD_GROUND['w8-l5'].length > 80 && js(BG.BUILD_GROUND['w8-l5']) !== js(BG.BUILD_GROUND['w8-l4']));
});
ok('older levels: battles in the Lab and the planned pool unchanged', () => {
  for (const [id, d] of [['w8-l4', 'normal'], ['w8-l3', 'hard'], ['w7-l5', 'expert'], ['w6-l5', 'normal'], ['w3-l6', 'easy']]) { const run = (Sx: any) => js(Sx.simulateBattle({ levelId: id, difficulty: d, towerPlan: [], readingAccuracy: 0.9, dt: 0.05, seed: 11, readMode: 'speak', playBonusSurge: false, maxWaves: 8 })); assert.equal(run(S), run(SB), id); }
  assert.equal(js(PL.BUILT_AT_PLAN_LOCK), js(PLB.BUILT_AT_PLAN_LOCK)); for (const id of LB.LEVEL_ORDER) { const a = { ...L.LEVELS[id] }, b = { ...LB.LEVELS[id] }; delete a.nextLevelId; delete b.nextLevelId; assert.equal(js(a), js(b), id); }
});
ok('cards: both languages, the doc says the same words, and every creature of the level has a Test Plan line', () => {
  const card = (k: string) => { const c = I.CREATURE_INTEL[k]; assert.ok(c.esDoes && c.esBeats, k); return `${c.does} ${c.beats}`; }; assert.ok(doc.includes(card('heartrift'))); assert.ok(doc.includes(card('riftchampion'))); const f = L.DEFENDERS.fortress, es = E.SPANISH_DEFENDERS.fortress; assert.ok(doc.includes(f.desc) && doc.includes(f.spec.a.desc) && doc.includes(f.spec.b.desc)); assert.ok(es.nameEs && es.descEs && es.spec.a.descEs && es.spec.b.descEs); assert.match(I.CREATURE_INTEL.riftchampion.beats, /^A slow ring/);
  if (TP.creaturesWithoutIntel) assert.deepEqual(TP.creaturesWithoutIntel('w8-l5'), []);
});
ok('scout reports: Waves 2 to 7, Wave 7 with two texts; each names the rift its wave really comes from; the pictures are the creatures of the wave', () => {
  const r = SR.SCOUT_REPORTS['w8-l5']; assert.deepEqual(r.map((x: any) => [x.wave, !!x.final]), [[2, false], [3, false], [4, false], [5, false], [6, false], [7, true], [7, false]]); const old = new Set(Object.values(RB.SCOUT_REPORTS).flat().map((x: any) => x.id));
  for (const x of r) { assert.ok(!old.has(x.id) && doc.includes(x.text), x.id); assert.ok(x.questionEs && x.others.length === 2 && !x.others.includes(x.answer)); const gs = lv.waves[x.wave - 1].groups.filter((g: any) => x.final || !g.finalOnly); assert.deepEqual([...new Set(gs.map((g: any) => g.type))].sort(), [...x.named].sort(), x.id); }
  const road = (w: number) => [...new Set(lv.waves[w - 1].groups.filter((g: any) => !g.finalOnly).map((g: any) => g.path))].sort().join(); assert.deepEqual([1, 2, 3, 4, 5, 6, 7].map(road), ['0', '1', '0', '1', '0', '0,1', '0,1']); for (const w of lv.wavesByDifficulty.easy.map((x: any, i: number) => [i, [...new Set(x.groups.filter((g: any) => !g.finalOnly).map((g: any) => g.path))].sort().join()])) assert.equal(w[1], road(w[0] + 1));
  assert.equal(r[0].answer, 'east'); assert.match(r[1].text, /from the west rift/); assert.match(r[2].text, /at the east rift/); assert.match(r[3].text, /from the west rift/); assert.equal(r[4].answer, 'two'); for (const id of Object.keys(RB.SCOUT_REPORTS)) assert.equal(js(SR.SCOUT_REPORTS[id]), js(RB.SCOUT_REPORTS[id]), id);
});
console.log(`${pass} of ${n} passed`); process.exit(pass === n ? 0 : 1);
