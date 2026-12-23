// S-400 to S-402 test (W7-L3 Gilded Crypt World batch) (Claude's, not copied into the Studio). Run from the Studio root:
//   BASE=<Studio ea4c66b, with S-395 and S-396 on> node_modules/.bin/tsx <this file>     env REPO = the director's repo (default /home/user/rift-runners)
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
const lv = L.LEVELS['w7-l3'], l1 = L.LEVELS['w7-l2'], js = (a: any) => JSON.stringify(a, (_k, v) => (typeof v === 'function' ? String(v) : v)), J = (a: any) => JSON.parse(JSON.stringify(a));
const doc = fs.readFileSync(path.join(REPO, 'docs/W7-L3-ORDERS.md'), 'utf8');
const eng = fs.readFileSync(path.join(here, 'src/game/CanvasBattleEngine.ts'), 'utf8'), hud = fs.readFileSync(path.join(here, 'src/components/BattleHUD.tsx'), 'utf8');
const map = JSON.parse(fs.readFileSync(path.join(REPO, 'tools/power-plan/step9w7l3/map_traced.json'), 'utf8')), wv = JSON.parse(fs.readFileSync(path.join(REPO, 'tools/power-plan/step9w7l3/waves_traced.json'), 'utf8'));
ok('Gamma Ray: planned cost, reach, damage and glow, Gamma Burst opens in World 8, card text, target buttons', () => {
  const d = L.DEFENDERS.gammaray, s = d.levels.map((x: any) => [x.dmg, x.glowDps, x.range, x.rate]);
  assert.equal(d.cost, 180); assert.deepEqual(d.up, [120, 180]); assert.deepEqual(s, [[16, 14, 8, 1], [23, 20, 8, 1], [32, 28, 8, 1]].map((r) => r)); assert.equal(d.behavior, 'acid'); assert.equal(d.damageType, 'acid');
  assert.ok(d.levels.every((x: any) => x.hitsAir !== false)); assert.equal(d.spec.a.cost, 250); assert.equal(d.spec.b.cost, 250); assert.equal(d.spec.a.stats.splash, 2.5); assert.equal(d.spec.b.stats.dmg, 52);
  assert.equal(L.specOpensLabel(lv, 'gammaray', 'a'), 'Opens in World 8'); assert.equal(L.specOpensLabel(lv, 'gammaray', 'b'), null); assert.equal(L.specOpensLabel(lv, 'arclance', 'a'), 'Opens in World 8');
  for (const t of [d.desc, d.spec.a.desc, d.spec.b.desc]) assert.ok(doc.includes('> ' + t), t);
  assert.equal(L.ALL_DEFENDER_ORDER.at(-1), 'gammaray'); assert.ok(/'arclance', 'gammaray'\]\.includes\(snap\.selectedDef\.type\)/.test(hud)); assert.equal(L.GLOW_RULES.aimAgainSeconds, 0.5);
});
ok('Gilded Beetle and Crystal Spider: planned numbers, cards, pictures', () => {
  for (const id of ['gildedbeetle', 'crystalspider']) {
    const g = J(L.CREATURES[id]), p = J(PC.PLANNED_CREATURES[id]); delete p.first; assert.deepEqual(g, p, id);
    const k = IN.getCreatureIntel(id); assert.ok(k.esDoes && k.esBeats); assert.ok(doc.includes(`> ${k.does} ${k.beats}`), id);
  }
  for (const id of ['gammaray', 'gildedbeetle', 'crystalspider']) assert.ok(fs.existsSync(path.join(here, SP.SPRITE_URLS[id])), id);
  assert.deepEqual(TP.missingIntel('w7-l3'), []); assert.deepEqual(L.CREATURES.crystalspider.splitsInto, { type: 'tombswarm', count: 3 }); assert.equal(L.CREATURES.crystalspider.laserResist, 1);
});
ok('map, ground, waves, health, crystals, towers as the Lab files', () => {
  assert.equal(SP.MAP_URLS['w7-l3'], lv.backdropImage); assert.ok(fs.existsSync(path.join(here, lv.backdropImage)));
  for (const k of ['backdropImage', 'pathUv', 'extraPathsUv', 'riftUv', 'extraRiftsUv', 'campUv', 'wardenUv', 'riverUv', 'noBuildZones', 'noBuildPolys', 'bridgePolys', 'waterPolys']) assert.deepEqual(J(lv[k] ?? []), map[k] ?? [], k);
  const rows = fs.readFileSync(path.join(REPO, 'tools/placement/w7l3/buildGround_w7l3.ts'), 'utf8'); const want = new Function('return {' + rows.slice(rows.indexOf("'w7-l3':")) + '}')()['w7-l3'];
  assert.deepEqual(J(BG.BUILD_GROUND['w7-l3']), J(want));
  const clean = (x: any) => J(x).map((v: any) => ({ hp: v.hp, groups: v.groups }));
  assert.deepEqual(clean(lv.waves), clean(wv.waves)); assert.deepEqual(clean(lv.wavesByDifficulty.easy), clean(wv.wavesEasy)); assert.deepEqual(Object.keys(lv.wavesByDifficulty), ['easy']);
  assert.deepEqual(lv.balance, wv.balance); assert.deepEqual(lv.countScale, { expert: 1.1 }); assert.equal(lv.startCrystals, 760); assert.deepEqual(lv.trapPower, { chrono: 0.4 }); assert.equal(l1.trapPower, undefined); assert.deepEqual(lv.lockedSpecs, { arclance: 'a', gammaray: 'a' }); assert.deepEqual(lv.defenders, [...l1.defenders, 'gammaray']); assert.equal(lv.minWaves, 7); assert.ok(!lv.separateRoads);
  for (const list of [lv.waves, lv.wavesByDifficulty.easy]) for (let i = 1; i < 7; i++) assert.notEqual(list[i].groups[0].type, list[i - 1].groups[0].type);
});
function order(wave: any): string[] { const out: string[] = []; for (const g of [...wave.groups].sort((a: any, b: any) => (a.delay || 0) - (b.delay || 0))) if (!out.includes(g.type)) out.push(g.type); return out; }
ok('scout reports: the pictures match the waves on both lists, and what each text says is true', () => {
  const rs = SR.SCOUT_REPORTS['w7-l3']; assert.deepEqual(rs.map((r: any) => r.wave), [2, 3, 4, 5, 6, 7]); const seen = new Set(Object.entries<any>(SR.SCOUT_REPORTS).flatMap(([, a]) => a.map((r: any) => r.id))); assert.equal(seen.size, Object.values<any>(SR.SCOUT_REPORTS).flat().length, 'ids');
  for (const r of rs) {
    for (const list of [lv.waves, lv.wavesByDifficulty.easy]) assert.deepEqual(order(list[r.wave - 1]), r.named, r.id);
    assert.ok(doc.includes(`> Wave ${r.wave}. ${r.text}`), r.id); assert.ok(doc.includes(r.question), r.question); assert.equal(new Set([r.answer, ...r.others]).size, 3); assert.ok(r.questionEs);
    const s = r.text.split(/[.!?]/).filter((x: string) => x.trim()).length; assert.ok(s >= 3 && s <= 5, r.id + ' ' + s);
  }
  for (const list of [lv.waves, lv.wavesByDifficulty.easy]) for (const scale of [1, 1.1]) {
    const cnt = (w: number, t: string) => list[w - 1].groups.filter((x: any) => x.type === t).reduce((a: number, x: any) => a + Math.max(1, Math.round(x.count * scale)), 0);
    assert.equal(cnt(1, 'gildedbeetle'), 1); assert.ok(list[0].groups.every((g: any) => g.path !== 2), 'no east in wave 1'); assert.ok(list[1].groups.every((g: any) => (g.path === 2) === (g.type === 'crystalspider')), 'east in wave 2');
    for (const [w, t] of [[2, 'vaultguardian'], [3, 'runegolem'], [4, 'vaultguardian'], [5, 'runegolem'], [6, 'vaultguardian']] as any) assert.equal(cnt(w, t), 1, `one ${t} in wave ${w}`);
    for (const [w, t] of [[3, 'gildedbeetle'], [7, 'runegolem'], [7, 'vaultguardian']] as any) assert.ok(cnt(w, t) <= 2, `one or two ${t} in wave ${w}`);
    for (const [w, t] of [[5, 'gildedbeetle'], [6, 'gildedbeetle'], [7, 'gildedbeetle'], [6, 'gundrone']] as any) assert.ok(cnt(w, t) >= 2, `more than one ${t} in wave ${w}`);
  }
});
ok('the glow in the Lab: 70 a glow, two rays on one creature do not add glow', () => {
  const run = (n: number) => { const plan = Array.from({ length: n }, (_, i) => ({ id: 'g' + i, type: 'gammaray', position: J(JSON.parse(fs.readFileSync(path.join(REPO, 'tools/power-plan/step9w7l3/smart/A_traced.json'), 'utf8')).filter((t: any) => t.type !== 'spike' && t.type !== 'shocktrap' && t.type !== 'fog')[i].position), buyBeforeWave: 1, upgrades: [], targetMode: 'first', order: i }));
    return SIM.simulateBattle({ levelId: 'w7-l3', difficulty: 'easy', towerPlan: plan, readingAccuracy: 1, seed: 1, maxWaves: 1, overrideStartCrystals: 9999, overrideBalanceScale: 0.4 }).combatReport.damageByWeapon.gammaray || 0; };
  const a = run(1), b = run(2); assert.ok(a > 100, String(a)); assert.ok(b >= a * 0.8 && b < a * 2.6, `${a} ${b}`);
});
ok('older levels, towers, creatures, ground, scout reports and Test Plans unchanged', () => {
  for (const id of LB.LEVEL_ORDER) { const a = { ...L.LEVELS[id] }, b = { ...LB.LEVELS[id] }; if (id === 'w7-l3') continue; assert.equal(js(a), js(b), id); assert.equal(js(SR.SCOUT_REPORTS[id]), js(SB.SCOUT_REPORTS[id]), id); assert.equal(js(BG.BUILD_GROUND[id]), js(BB.BUILD_GROUND[id]), id); assert.equal(js(TP.plansFor(id, 'normal')), js(TB.plansFor(id, 'normal')), id); }
  for (const k in LB.DEFENDERS) assert.equal(js(L.DEFENDERS[k]), js(LB.DEFENDERS[k]), k); for (const k in LB.CREATURES) assert.equal(js(L.CREATURES[k]), js(LB.CREATURES[k]), k);
});
ok('the Lab: smart plans A and C legal and win Normal', () => {
  const run = (plan: any) => SIM.simulateBattle({ levelId: 'w7-l3', difficulty: 'normal', towerPlan: J(plan), readingAccuracy: 0.6, dt: 0.05, seed: 101, readMode: 'speak', playBonusSurge: false, maxWaves: 25, strictBuildOrder: false, validatePlacement: true, useHeroPowers: true, buyDuringWaves: true, spendLeftoverCrystals: true, preservePlanOrder: true, saveHeroPowersForFinal: false });
  for (const k of ['A', 'C']) { const r = run(JSON.parse(fs.readFileSync(path.join(REPO, `tools/power-plan/step9w7l3/smart/${k}_traced.json`), 'utf8'))); assert.equal(r.win, true, k); assert.equal(r.placementWarnings.length, 0, k); }
});
console.log(`${pass} of ${n} passed`); process.exit(pass === n ? 0 : 1);
