// S-373 to S-375 test (W7-L1 Vault Gate World batch) (Claude's, not copied into the Studio). Run from the Studio root:
//   BASE=<Studio 8f84675> node_modules/.bin/tsx <this file>     env REPO = the director's repo (default /home/user/rift-runners)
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
const LB = await imp(BASE, 'src/data/level1.ts'), SB = await imp(BASE, 'src/data/scoutReports.ts'), TB = await imp(BASE, 'src/balance/testPlans.ts');
let n = 0, pass = 0;
function ok(name: string, fn: () => void) { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message.slice(0, 600)); } }
const lv = L.LEVELS['w7-l1'], l5 = L.LEVELS['w6-l5'], js = (a: any) => JSON.stringify(a, (_k, v) => (typeof v === 'function' ? String(v) : v)), J = (a: any) => JSON.parse(JSON.stringify(a));
const doc = fs.readFileSync(path.join(REPO, 'docs/W7-L1-ORDERS.md'), 'utf8');
const eng = fs.readFileSync(path.join(here, 'src/game/CanvasBattleEngine.ts'), 'utf8');
ok('Chrono Tower: planned cost, reach and damage, slow 50 / 55 / 45, at most 2, both specialties open, card text', () => {
  const d = L.DEFENDERS.chrono, p = J(PD.PLANNED_DEFENDERS.chrono);
  p.levels.forEach((x: any) => { x.slow = 0.5; }); p.spec.a.stats.slow = 0.55; p.spec.b.stats.slow = 0.45;
  assert.deepEqual(d.levels, p.levels); assert.deepEqual(d.spec.a.stats, p.spec.a.stats); assert.deepEqual(d.spec.b.stats, p.spec.b.stats);
  assert.equal(d.cost, 150); assert.deepEqual(d.up, [100, 150]); assert.equal(d.spec.a.cost, 215); assert.equal(d.spec.b.cost, 215);
  assert.equal(d.behavior, 'frost'); assert.equal(d.damageType, 'physical'); assert.equal(SIM.DEFENDER_FIELD_LIMITS.chrono, 2);
  for (const s of ['a', 'b']) assert.equal(L.specOpensLabel(lv, 'chrono', s), null); assert.equal(L.specOpensLabel(lv, 'drone', 'a'), null); assert.equal(L.specOpensLabel(l5, 'drone', 'a'), 'Opens in World 7');
  for (const t of [d.desc, d.spec.a.desc, d.spec.b.desc]) assert.ok(doc.includes('> ' + t), t);
  assert.ok(js(ES).includes('Torre del Tiempo')); assert.ok(L.ALL_DEFENDER_ORDER.includes('chrono'));
});
ok('Vault Guardian and Tomb Swarm: planned numbers, the stone rule, cards, pictures', () => {
  for (const [id, pic] of [['vaultguardian', 'vault_guardian'], ['tombswarm', 'tomb_swarm']]) {
    const c = J(L.CREATURES[id]), p = J(PC.PLANNED_CREATURES[id]); delete p.first; if (id === 'vaultguardian') { assert.equal(c.railProof, true); delete c.railProof; }
    assert.deepEqual(c, p, id); assert.ok(SP.SPRITE_URLS[id].includes(pic)); assert.ok(fs.existsSync(path.join(here, SP.SPRITE_URLS[id])));
    const k = IN.getCreatureIntel(id); assert.ok(k.esDoes && k.esBeats); assert.ok(doc.includes(`> ${k.does} ${k.beats}`), id);
  }
  assert.ok(fs.existsSync(path.join(here, SP.SPRITE_URLS.chrono)));
  assert.equal(Object.values<any>(L.CREATURES).filter((c) => c.railProof).length, 1); assert.equal(Object.values<any>(L.CREATURES).filter((c) => c.physResist).length, 1);
  assert.ok(L.railCannotHurt(L.CREATURES.vaultguardian) && L.arrowCannotHurt(L.CREATURES.vaultguardian)); assert.ok(eng.includes('railCannotHurt(cfg)'));
  assert.deepEqual(TP.missingIntel('w7-l1'), []);
});
ok('map, ground, waves, health, crystals, towers as the Lab files', () => {
  const m = JSON.parse(fs.readFileSync(path.join(REPO, 'tools/power-plan/step9w7l1/map_traced.json'), 'utf8')), w = JSON.parse(fs.readFileSync(path.join(REPO, 'tools/power-plan/step9w7l1/waves_traced.json'), 'utf8'));
  assert.equal(SP.MAP_URLS['w7-l1'], lv.backdropImage); assert.ok(lv.backdropImage.includes('vault_gate') && fs.existsSync(path.join(here, lv.backdropImage)));
  for (const k of ['pathUv', 'extraPathsUv', 'riftUv', 'extraRiftsUv', 'campUv', 'wardenUv', 'noBuildPolys', 'bridgePolys', 'waterPolys']) assert.deepEqual(J(lv[k]), m[k], k);
  const rows = fs.readFileSync(path.join(REPO, 'tools/placement/w7l1/buildGround_w7l1.ts'), 'utf8'); const want = new Function('return {' + rows.slice(rows.indexOf("'w7-l1':")) + '}')()['w7-l1'];
  assert.deepEqual(J(BG.BUILD_GROUND['w7-l1']), J(want));
  const clean = (x: any) => J(x).map((v: any) => ({ hp: v.hp, groups: v.groups }));
  assert.deepEqual(clean(lv.waves), clean(w.waves)); assert.deepEqual(clean(lv.wavesByDifficulty.easy), clean(w.wavesEasy)); assert.deepEqual(Object.keys(lv.wavesByDifficulty), ['easy']);
  assert.deepEqual(lv.balance, w.balance); assert.deepEqual(lv.countScale, { expert: 1.1 }); /* S-380 */ assert.equal(lv.startCrystals, 760); assert.equal(lv.trapPower, undefined); assert.deepEqual(lv.lockedSpecs, {}); assert.deepEqual(lv.defenders, [...l5.defenders, 'chrono']);
  for (const list of [lv.waves, lv.wavesByDifficulty.easy]) for (let i = 1; i < 7; i++) assert.notEqual(list[i].groups[0].type, list[i - 1].groups[0].type);
});
function order(wave: any): string[] { const out: string[] = []; for (const g of [...wave.groups].sort((a: any, b: any) => (a.delay || 0) - (b.delay || 0))) if (!out.includes(g.type)) out.push(g.type); return out; }
ok('scout reports: the pictures match the waves on both lists, the reason in each text is true, answer first word is not a giveaway', () => {
  const rs = SR.SCOUT_REPORTS['w7-l1']; assert.deepEqual(rs.map((r: any) => r.wave), [2, 3, 4, 5, 6, 7]);
  for (const r of rs) {
    for (const list of [lv.waves, lv.wavesByDifficulty.easy]) assert.deepEqual(order(list[r.wave - 1]), r.named, r.id);
    assert.ok(doc.includes(`> Wave ${r.wave}. ${r.text}`), r.id); assert.equal(new Set([r.answer, ...r.others]).size, 3); assert.ok(r.questionEs);
    const s = r.text.split(/[.!?]/).filter((x: string) => x.trim()).length; assert.ok(s >= 3 && s <= 5, r.id + ' ' + s); assert.ok(/\b(so|because|until|can)\b/.test(r.text), r.id);
  }
  const C = L.CREATURES, sp = (t: string) => C[t].speed;
  assert.ok(sp('tombswarm') > sp('vaultguardian'));
  for (const list of [lv.waves, lv.wavesByDifficulty.easy]) {
    // Wave 7: the first jet reaches the camp before the first giant (a road of about 2,280 px; speed 1 is about 50 px a second).
    const t = (k: string) => { const g = list[6].groups.find((x: any) => x.type === k); return (g.delay || 0) + 2280 / (50 * sp(k)); };
    assert.ok(t('jettrooper') < t('vaultguardian'), 'wave 7 jets'); assert.ok(sp('jettrooper') > 2 * sp('vaultguardian'));
    assert.equal(list[2].groups.find((g: any) => g.type === 'tombswarm').path, 'both'); assert.equal(list[1].groups.find((g: any) => g.type === 'tombswarm').path, 1);
  }
  assert.ok(C.gundrone.jam && C.cloudray.camo);
  const rule = RX.getReadingExtrasRule(lv), got: any = {}; for (let w = 1; w <= 8; w++) { const x = RX.getGapExtra(rule, w, 7); if (x) got[w] = x; }
  assert.deepEqual(got, { 2: 'scout', 3: 'order', 4: 'scout', 5: 'order', 6: 'scout', 7: 'order' }); assert.equal(rule.scoutBonus, true);
});
ok('Test Plans: a Chrono and a Lens in the plans here; every older level lists the same towers as before', () => {
  const kb = TP.plansFor('w7-l1', 'normal').find((p: any) => p.num === 1).wants; assert.deepEqual(kb.slice(0, 4).map((x: any) => x.type).sort(), ['chrono', 'golem', 'lens', 'tesla']); assert.equal(kb.length, 14);
  for (const id of LB.LEVEL_ORDER) assert.equal(js(TP.plansFor(id, 'normal')), js(TB.plansFor(id, 'normal')), id);
});
ok('older levels, towers, creatures and scout reports unchanged', () => {
  for (const id of LB.LEVEL_ORDER) { const a = { ...L.LEVELS[id] }, b = { ...LB.LEVELS[id] }; if (id === 'w6-l5') { delete a.nextLevelId; delete b.nextLevelId; } assert.equal(js(a), js(b), id); assert.equal(js(SR.SCOUT_REPORTS[id]), js(SB.SCOUT_REPORTS[id]), id); }
  for (const k in LB.DEFENDERS) assert.equal(js(L.DEFENDERS[k]), js(LB.DEFENDERS[k]), k); for (const k in LB.CREATURES) assert.equal(js(L.CREATURES[k]), js(LB.CREATURES[k]), k);
  // No older level has a second road that starts at its first rift, so the one-rift rule touches Vault Gate only.
  for (const id of L.LEVEL_ORDER) { const v = L.LEVELS[id]; (v.extraPathsUv || []).forEach((uv: any, k: number) => { const r = v.extraRiftsUv?.[k] || uv[0]; const d = Math.hypot((r[0] - v.riftUv[0]) * 1600, (r[1] - v.riftUv[1]) * 900); assert.equal(d < 40, id === 'w7-l1', id + ' ' + d); }); }
});
ok('the Lab: a Rail Turret alone never hurts the Guardian; the smart plan wins Normal', () => {
  const run = (plan: any, extra: any = {}) => SIM.simulateBattle({ levelId: 'w7-l1', difficulty: 'normal', towerPlan: J(plan), readingAccuracy: 0.6, dt: 0.05, seed: 101, readMode: 'speak', playBonusSurge: false, maxWaves: 25, strictBuildOrder: false, validatePlacement: true, useHeroPowers: true, buyDuringWaves: true, spendLeftoverCrystals: true, preservePlanOrder: true, saveHeroPowersForFinal: false, ...extra });
  const A = JSON.parse(fs.readFileSync(path.join(REPO, 'tools/power-plan/step9w7l1/smart/A_traced.json'), 'utf8')); const r = run(A); assert.equal(r.win, true); assert.equal(r.placementWarnings.length, 0);
  const keep = lv.waves; lv.waves = [{ hp: 1, groups: [{ type: 'vaultguardian', count: 2, gap: 1.8, path: 'both' }] }];
  const rail = [{ ...A[0], type: 'rail', buyBeforeWave: 1, upgrades: [] }];
  const d = run(rail, { maxWaves: 1, useHeroPowers: false }).combatReport.damageByWeapon.rail || 0; lv.waves = keep; assert.equal(d, 0);
});
console.log(`${pass} of ${n} passed`); process.exit(pass === n ? 0 : 1);
