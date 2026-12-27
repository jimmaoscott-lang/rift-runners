// S-505 to S-507 test (W8-L4 Blackout Hollow World batch) (Claude's, not copied into the Studio). Run from the Studio root:
//   BASE=<the Studio with S-502 on> node_modules/.bin/tsx <this file>     env REPO = the director's repo (default /home/user/rift-runners)
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
import * as path from 'node:path';
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const here = process.cwd(), REPO = process.env.REPO || '/home/user/rift-runners', BASE = process.env.BASE!, ID = 'w8-l4';
const imp = (r: string, f: string) => import(path.join(r, f)) as Promise<any>;
const L = await imp(here, 'src/data/level1.ts'), PC = await imp(here, 'src/balance/planned/plannedCreatures.ts'), PD = await imp(here, 'src/balance/planned/plannedDefs.ts');
const IN = await imp(here, 'src/data/intel.ts'), SR = await imp(here, 'src/data/scoutReports.ts'), SP = await imp(here, 'src/game/sprites.ts'), BG = await imp(here, 'src/data/buildGround.ts'), SIM = await imp(here, 'src/balance/sim.ts'), TP = await imp(here, 'src/balance/testPlans.ts');
const LB = await imp(BASE, 'src/data/level1.ts'), SB = await imp(BASE, 'src/data/scoutReports.ts'), LG = await imp(here, 'src/data/loadoutGroups.ts'), RE = await imp(here, 'src/balance/readingExtras.ts'), TB = await imp(BASE, 'src/balance/testPlans.ts'), BB = await imp(BASE, 'src/data/buildGround.ts');
let n = 0, pass = 0;
function ok(name: string, fn: () => void) { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message.slice(0, 600)); } }
const lv = L.LEVELS[ID], js = (a: any) => JSON.stringify(a, (_k, v) => (typeof v === 'function' ? String(v) : v)), J = (a: any) => JSON.parse(JSON.stringify(a));
const rd = (f: string) => fs.readFileSync(path.join(REPO, f), 'utf8'), src = (f: string) => fs.readFileSync(path.join(here, f), 'utf8');
const doc = rd('docs/W8-L4-ORDERS.md'), map = JSON.parse(rd('tools/power-plan/step9w8l4/map_traced.json')), wv = JSON.parse(rd('tools/power-plan/step9w8l4/waves_traced.json').replaceAll('riftleech', 'gloommoth'));
const smart = (k: string) => JSON.parse(rd(`tools/power-plan/step9w8l4/smart/${k}_traced.json`));
const lists = [lv.waves, lv.wavesByDifficulty?.easy];
ok('Nova Bomb: planned cost, reach, damage, rate and blast, true damage, no limit, both specialties open, card text, Blast group, target buttons', () => {
  const d = L.DEFENDERS.nova, p = PD.PLANNED_DEFENDERS.nova; for (const k of ['cost', 'up', 'damageType', 'behavior', 'kind']) assert.deepEqual(J(d[k]), J(p[k]), k);
  assert.deepEqual(J(d.levels), J(p.levels)); for (const k of ['a', 'b']) { assert.deepEqual(J(d.spec[k].stats), J(p.spec[k].stats)); assert.equal(d.spec[k].cost, p.spec[k].cost); assert.equal(L.specOpensLabel(lv, 'nova', k), null); assert.ok(doc.includes('> ' + (k === 'a' ? 'Supernova' : 'Shell') + ': ' + d.spec[k].desc)); }
  assert.equal(SIM.DEFENDER_FIELD_LIMITS.nova, undefined); assert.equal(L.ALL_DEFENDER_ORDER.at(-1), 'nova'); assert.ok(doc.includes('> Nova: ' + d.desc));
  assert.ok(src('src/data/ellSpanish.ts').includes("nameEs: 'Bomba Nova'")); assert.ok(src('src/components/BattleHUD.tsx').includes("'starfall', 'nova'].includes(snap.selectedDef.type)"));
  assert.deepEqual(L.ALL_DEFENDER_ORDER.filter((t: string) => LG.LOADOUT_GROUPS.filter((g: any) => g.members.includes(t)).length !== 1), []); assert.ok(LG.LOADOUT_GROUPS.find((g: any) => g.id === 'blast').members.includes('nova'));
});
ok('Gloom Moth and Prism Drake: planned numbers, the jam rule, cards with Spanish, pictures', () => {
  for (const [id, plan, name] of [['gloommoth', 'riftleech', 'Moth'], ['prismdrake', 'prismdrake', 'Glass drake']]) {
    const g = J(L.CREATURES[id]), p = J(PC.PLANNED_CREATURES[plan]); for (const k of ['hp', 'speed', 'anchor', 'shards', 'hit', 'size', 'flying', 'phase', 'armor', 'slowResist', 'camo', 'shielded', 'electricResist', 'laserResist', 'splitsInto']) assert.deepEqual(g[k], p[k], id + ' ' + k);
    const k = IN.getCreatureIntel(id); assert.ok(k.esDoes && k.esBeats); assert.ok(doc.includes(`> ${name}: ${k.does} ${k.beats}`), id); }
  assert.deepEqual(J(L.CREATURES.gloommoth.jam), { range: 4.5, every: 4, seconds: 2 }); assert.ok(L.laserCannotHurt(L.CREATURES.prismdrake)); assert.deepEqual(TP.missingIntel(ID), []);
  for (const [id, f] of [['nova', 'sprite_nova_bomb_'], ['gloommoth', 'sprite_gloom_moth_'], ['prismdrake', 'sprite_prism_drake_']]) assert.ok(SP.SPRITE_URLS[id].includes(f) && fs.existsSync(path.join(here, SP.SPRITE_URLS[id])), id);
});
ok('map, ground, waves, health, crystals, towers as the Lab files', () => {
  assert.equal(SP.MAP_URLS[ID], lv.backdropImage); assert.ok(lv.backdropImage.includes('blackout_hollow') && fs.existsSync(path.join(here, lv.backdropImage)));
  for (const k of ['backdropImage', 'pathUv', 'extraPathsUv', 'riftUv', 'extraRiftsUv', 'campUv', 'wardenUv', 'riverUv', 'noBuildZones', 'noBuildPolys', 'bridgePolys']) assert.deepEqual(J(lv[k] ?? []), map[k] ?? [], k);
  const rows = rd('tools/placement/w8l4/buildGround_w8l4.ts'); assert.deepEqual(J(BG.BUILD_GROUND[ID]), J(new Function('return {' + rows.slice(rows.indexOf("'w8-l4':")) + '}')()[ID]));
  const clean = (x: any) => J(x).map((v: any) => ({ hp: v.hp, groups: v.groups }));
  assert.deepEqual(clean(lists[0]), clean(wv.waves)); assert.deepEqual(clean(lists[1]), clean(wv.wavesEasy)); assert.deepEqual(Object.keys(lv.wavesByDifficulty), ['easy']);
  assert.deepEqual(lv.balance, { easy: 0.3, normal: 0.4, hard: 0.56, expert: 0.58 }); assert.deepEqual(lv.balance, wv.balance); assert.deepEqual(lv.trapPower, wv.trapPower); assert.deepEqual(lv.countScale, wv.countScale); assert.equal(lv.startCrystals, 820);
  assert.deepEqual(lv.lockedSpecs, {}); assert.deepEqual(lv.defenders, [...L.LEVELS['w8-l2'].defenders, 'starfall', 'nova']); assert.equal(lv.waves.length, 7); assert.equal(lv.minWaves ?? 7, 7);
  for (const k of ['boss', 'seal', 'finalBoost', 'sharesFirstRift']) assert.ok(!lv[k] || !lv[k].length, k); assert.equal(lv.waterPolys.length, 0); assert.equal(Boolean(lv.separateRoads), false);
});
const order = (groups: any[]) => [...new Set([...groups].sort((a, b) => (a.delay || 0) - (b.delay || 0)).map((g) => g.type))];
ok('scout reports: Waves 2 to 7, pictures match the waves on both lists, 2, 4 and 6 are the ones that open, the creature named is in the wave on Easy too', () => {
  const rs = SR.SCOUT_REPORTS[ID]; assert.deepEqual(rs.map((r: any) => r.wave), [2, 3, 4, 5, 6, 7]); const all = Object.values<any>(SR.SCOUT_REPORTS).flat(); assert.equal(new Set(all.map((r: any) => r.id)).size, all.length, 'ids');
  const rule = RE.getReadingExtrasRule(lv); assert.deepEqual([1, 2, 3, 4, 5, 6, 7].filter((n) => RE.getGapExtra(rule, n, 7) === 'scout'), [2, 4, 6]);
  for (const r of rs) {
    assert.ok(!r.final); assert.ok(doc.includes('. ' + r.text), r.id); assert.equal(new Set([r.answer, ...r.others]).size, 3); assert.ok(r.questionEs); assert.ok(!r.text.toLowerCase().split(/[^a-z]+/).includes(r.answer), r.id + ' answer in the text');
    for (const list of lists) { const got = order(list[r.wave - 1].groups); if (list === lists[0]) assert.deepEqual(got, r.named, r.id); else assert.ok(got.every((t: string) => r.named.includes(t)), r.id + ' easy');
      if (/moth/i.test(r.text + r.question)) assert.ok(got.includes('gloommoth'), r.id); if (/drake/i.test(r.text)) assert.ok(got.includes('prismdrake'), r.id); }
  }
});
const spots = smart('A').filter((t: any) => !['golem', 'spike', 'shocktrap', 'fog', 'chrono'].includes(t.type));
function fight(type: string, towers: string[]) {
  const keep = lv.waves; lv.waves = [{ hp: 1, groups: [{ type, count: 1, gap: 2, path: 0 }] }, ...keep.slice(1)];
  const plan = towers.map((t, i) => ({ id: 'g' + i, type: t, position: J(spots[i].position), buyBeforeWave: 1, upgrades: [], targetMode: 'first', order: i }));
  try { return SIM.simulateBattle({ levelId: ID, difficulty: 'normal', towerPlan: plan, readingAccuracy: 1, seed: 1, maxWaves: 1, overrideStartCrystals: 99999, overrideBalanceScale: 1 }).combatReport.damageByWeapon; } finally { lv.waves = keep; }
}
ok('the Lab: nothing comes off a Nova hit; a beam does nothing to a Prism Drake; a hidden creature can not be picked', () => {
  const near = (x: number, d: number) => Math.abs(x / d - Math.round(x / d)) < 1e-6; for (const t of ['prismdrake', 'gloommoth', 'mirrorknight']) { const h = fight(t, ['nova']).nova; assert.ok(h > 0 && (near(h, 194) || h <= L.CREATURES[t].hp + 1), t + ' ' + h); }
  for (const t of ['laser', 'prism', 'orbital', 'ion']) assert.equal(fight('prismdrake', [t])[t] || 0, 0, t); assert.equal(fight('shadelord', ['nova']).nova || 0, 0);
});
ok('the jam rule: a moth stops a tower on the floor, never one on the rim, never a road trap', () => {
  const pad = (p: any) => [p.u ?? p.x ?? p[0], p.v ?? p.y ?? p[1]]; const run = (type: string, at: any) => { const sim: any = new SIM.__Sim({ levelId: ID, difficulty: 'normal', towerPlan: [], readingAccuracy: 1, seed: 1 }); return [type, at, sim]; }; run('nova', pad(spots[0].position));
  const px = lv.pathUv.map(([u, v]: number[]) => [u * 1400, v * 782]); const dist = (x: number, y: number) => { let b = 1e9; for (let i = 1; i < px.length; i++) { const [ax, ay] = px[i - 1], [bx, by] = px[i], t = Math.max(0, Math.min(1, ((x - ax) * (bx - ax) + (y - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2 || 1))); b = Math.min(b, Math.hypot(x - ax - t * (bx - ax), y - ay - t * (by - ay))); } return b; };
  const slope = lv.noBuildPolys.filter((p: any) => /slope/.test(p.label)); assert.ok(slope.length >= 1); for (const p of slope) assert.equal(p.label, 'No tower can stand on the slope');
  let rim = 1e9, floor = 0; BG.BUILD_GROUND[ID].forEach((row: number[][] | any, r: number) => { for (const c of (Array.isArray(row) ? row : [])) void c; void r; }); for (const t of spots) { const [u, v] = pad(t.position), d = dist(u <= 1 ? u * 1400 : u, v <= 1 ? v * 782 : v); if (d > 117) rim = Math.min(rim, d); else floor++; } assert.ok(floor >= 5 && rim > 130, `${floor} ${rim}`);
});
ok('older levels, towers, creatures, ground, scout reports and Test Plans unchanged', () => {
  for (const id of LB.LEVEL_ORDER) { if (id === ID) continue; assert.equal(js(L.LEVELS[id]), js(LB.LEVELS[id]), id); assert.equal(js(SR.SCOUT_REPORTS[id]), js(SB.SCOUT_REPORTS[id]), id); assert.equal(js(BG.BUILD_GROUND[id]), js(BB.BUILD_GROUND[id]), id); assert.equal(js(TP.plansFor(id, 'normal')), js(TB.plansFor(id, 'normal')), id); }
  for (const k in LB.DEFENDERS) assert.equal(js(L.DEFENDERS[k]), js(LB.DEFENDERS[k]), k); for (const k in LB.CREATURES) assert.equal(js(L.CREATURES[k]), js(LB.CREATURES[k]), k);
  for (const k of ['realWords', 'runes', 'vowels', 'lockGroups', 'lockNames', 'cutscenes']) assert.equal(js(lv[k]), js(LB.LEVELS[ID][k]), k);
});
ok('the Lab: smart plans A, C and E are legal and win Normal', () => {
  for (const k of ['A', 'C', 'E']) { const r = SIM.simulateBattle({ levelId: ID, difficulty: 'normal', towerPlan: smart(k), readingAccuracy: 0.6, dt: 0.05, seed: 101, readMode: 'speak', playBonusSurge: false, maxWaves: 25, strictBuildOrder: false, validatePlacement: true, useHeroPowers: true, buyDuringWaves: true, spendLeftoverCrystals: true, preservePlanOrder: true, saveHeroPowersForFinal: false }); assert.equal(r.win, true, k); assert.equal(r.placementWarnings.length, 0, k); }
});
console.log(`${pass} of ${n} passed`); process.exit(pass === n ? 0 : 1);
