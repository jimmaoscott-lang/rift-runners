// S-386 to S-388 test (W7-L2 Rune Hall World batch) (Claude's, not copied into the Studio). Run from the Studio root:
//   BASE=<Studio 0c465c4> node_modules/.bin/tsx <this file>     env REPO = the director's repo (default /home/user/rift-runners)
//   ART=1 after Mr. Scott's three pictures are wired in (checks the file names)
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
const lv = L.LEVELS['w7-l2'], l1 = L.LEVELS['w7-l1'], js = (a: any) => JSON.stringify(a, (_k, v) => (typeof v === 'function' ? String(v) : v)), J = (a: any) => JSON.parse(JSON.stringify(a));
const doc = fs.readFileSync(path.join(REPO, 'docs/W7-L2-ORDERS.md'), 'utf8');
const eng = fs.readFileSync(path.join(here, 'src/game/CanvasBattleEngine.ts'), 'utf8'), hud = fs.readFileSync(path.join(here, 'src/components/BattleHUD.tsx'), 'utf8');
const map = JSON.parse(fs.readFileSync(path.join(REPO, 'tools/power-plan/step9w7l2/map_traced.json'), 'utf8')), wv = JSON.parse(fs.readFileSync(path.join(REPO, 'tools/power-plan/step9w7l2/waves_traced.json'), 'utf8'));
ok('Arc Lance: planned cost, reach and damage, one bolt a second (Breaker 0.9), Arc Spear opens in World 8, card text, target buttons', () => {
  const d = L.DEFENDERS.arclance, p = J(PD.PLANNED_DEFENDERS.arclance);
  p.levels.forEach((x: any) => { x.rate = 1; }); p.spec.a.stats.rate = 1; p.spec.b.stats.rate = 0.9;
  assert.deepEqual(d.levels, p.levels); assert.deepEqual(d.spec.a.stats, p.spec.a.stats); assert.deepEqual(d.spec.b.stats, p.spec.b.stats);
  assert.equal(d.cost, p.cost); assert.deepEqual(d.up, p.up); assert.equal(d.spec.a.cost, 260); assert.equal(d.spec.b.cost, 260); assert.equal(d.behavior, 'rail'); assert.equal(d.damageType, 'electric');
  assert.equal(L.specOpensLabel(lv, 'arclance', 'a'), 'Opens in World 8'); assert.equal(L.specOpensLabel(lv, 'arclance', 'b'), null);
  for (const t of [d.desc, d.spec.a.desc, d.spec.b.desc]) assert.ok(doc.includes('> ' + t), t);
  assert.ok(js(ES).includes('Lanza Eléctrica')); assert.equal(L.ALL_DEFENDER_ORDER.at(-1), 'arclance'); assert.ok(hud.includes("'orbital', 'arclance'].includes(snap.selectedDef.type)"));
});
ok('Rune Golem and Glyph Wisp: planned numbers, the rune shell in place of the plain shield, plain on Easy, cards, pictures', () => {
  const g = J(L.CREATURES.runegolem), pg = J(PC.PLANNED_CREATURES.runegolem); delete pg.first; delete pg.shielded; delete pg.shieldRegrows; assert.deepEqual(g, { ...pg, runeShield: true });
  const w = J(L.CREATURES.glyphwisp), pw = J(PC.PLANNED_CREATURES.glyphwisp); delete pw.first; assert.deepEqual(w, { ...pw, camoEasyVisible: true });
  assert.deepEqual(J(L.RUNE_RULES), { passShare: 0.33, downSeconds: 4 }); assert.equal(Object.values<any>(L.CREATURES).filter((c) => c.runeShield).length, 1);
  for (const id of ['runegolem', 'glyphwisp']) { const k = IN.getCreatureIntel(id); assert.ok(k.esDoes && k.esBeats); assert.ok(doc.includes(`> ${k.does} ${k.beats}`), id); }
  for (const [id, pic] of [['arclance', 'sprite_arc_lance_'], ['runegolem', 'sprite_rune_golem_'], ['glyphwisp', 'sprite_glyph_wisp_']]) { assert.ok(fs.existsSync(path.join(here, SP.SPRITE_URLS[id])), id); if (process.env.ART) assert.ok(SP.SPRITE_URLS[id].includes(pic), SP.SPRITE_URLS[id]); }
  assert.deepEqual(TP.missingIntel('w7-l2'), []); assert.ok(eng.includes('RUNE_RULES.passShare') && eng.includes('RUNE_RULES.downSeconds'));
});
ok('map, ground, waves, health, crystals, towers as the Lab files', () => {
  assert.equal(SP.MAP_URLS['w7-l2'], lv.backdropImage); assert.ok(fs.existsSync(path.join(here, lv.backdropImage)));
  for (const k of ['backdropImage', 'pathUv', 'extraPathsUv', 'riftUv', 'extraRiftsUv', 'campUv', 'wardenUv', 'riverUv', 'noBuildZones', 'noBuildPolys', 'bridgePolys', 'waterPolys']) assert.deepEqual(J(lv[k]), map[k], k);
  const rows = fs.readFileSync(path.join(REPO, 'tools/placement/w7l2/buildGround_w7l2.ts'), 'utf8'); const want = new Function('return {' + rows.slice(rows.indexOf("'w7-l2':")) + '}')()['w7-l2'];
  assert.deepEqual(J(BG.BUILD_GROUND['w7-l2']), J(want));
  const clean = (x: any) => J(x).map((v: any) => ({ hp: v.hp, groups: v.groups }));
  assert.deepEqual(clean(lv.waves), clean(wv.waves)); assert.deepEqual(clean(lv.wavesByDifficulty.easy), clean(wv.wavesEasy)); assert.deepEqual(Object.keys(lv.wavesByDifficulty), ['easy']);
  assert.deepEqual(lv.balance, wv.balance); assert.deepEqual(lv.countScale, { expert: 1.1 }); assert.equal(lv.startCrystals, 760); assert.equal(lv.trapPower, undefined); assert.deepEqual(lv.lockedSpecs, { arclance: 'a' }); assert.deepEqual(lv.defenders, [...l1.defenders, 'arclance']); assert.equal(lv.minWaves, 7); assert.ok(!lv.separateRoads);
  for (const list of [lv.waves, lv.wavesByDifficulty.easy]) for (let i = 1; i < 7; i++) assert.notEqual(list[i].groups[0].type, list[i - 1].groups[0].type);
});
function order(wave: any): string[] { const out: string[] = []; for (const g of [...wave.groups].sort((a: any, b: any) => (a.delay || 0) - (b.delay || 0))) if (!out.includes(g.type)) out.push(g.type); return out; }
ok('scout reports: the pictures match the waves on both lists, and what each text says is true', () => {
  const rs = SR.SCOUT_REPORTS['w7-l2']; assert.deepEqual(rs.map((r: any) => r.wave), [2, 3, 4, 5, 6, 7]);
  for (const r of rs) {
    for (const list of [lv.waves, lv.wavesByDifficulty.easy]) assert.deepEqual(order(list[r.wave - 1]), r.named, r.id);
    assert.ok(doc.includes(`> Wave ${r.wave}. ${r.text}`), r.id); assert.equal(new Set([r.answer, ...r.others]).size, 3); assert.ok(r.questionEs);
    const s = r.text.split(/[.!?]/).filter((x: string) => x.trim()).length; assert.ok(s >= 3 && s <= 5, r.id + ' ' + s); assert.ok(/\b(so|because|until|can)\b/.test(r.text), r.id);
  }
  const r2 = rs[0], C = L.CREATURES, sp = (t: string) => C[t].speed;
  const here2 = new Set([...lv.waves, ...lv.wavesByDifficulty.easy].flatMap((w: any) => w.groups.map((g: any) => g.type)));
  for (const t of here2 as Set<string>) if (t !== 'glyphwisp') assert.ok(sp('glyphwisp') > sp(t), 'fastest: ' + t);
  assert.ok(sp('runegolem') < sp('vaultguardian')); assert.equal(C.stormmech.electricResist, 1); assert.ok(C.glyphwisp.camo);
  for (const list of [lv.waves, lv.wavesByDifficulty.easy]) {
    const g = (w: number, t: string) => list[w - 1].groups.filter((x: any) => x.type === t), cnt = (w: number, t: string) => g(w, t).reduce((a: number, x: any) => a + x.count, 0);
    assert.equal(g(2, 'glyphwisp')[0].path, 1); assert.equal(cnt(1, 'runegolem'), 1); assert.equal(g(1, 'runegolem')[0].path, 0);
    assert.ok(cnt(2, 'vaultguardian') <= 2 && cnt(3, 'runegolem') <= 2 && cnt(4, 'vaultguardian') <= 2, 'one or two');
    for (const x of list[6].groups) if (x.type !== 'runegolem') assert.ok(C[x.type].hp < C.runegolem.hp, 'strongest');
    // Wave 6: the swarm (2.2 s behind) catches the golems long before the end of either road (1,763 px; speed 1 is about 50 px a second).
    const lag = g(6, 'tombswarm')[0].delay || 0, meet = (lag * 50 * sp('runegolem') * sp('tombswarm')) / (sp('tombswarm') - sp('runegolem')); assert.ok(meet < 600, 'pass ' + meet);
  }
  // Easy: the wisp is plainly visible, so no report may say it is hidden, only what happens if one hides.
  if (C.glyphwisp.camoEasyVisible) for (const r of rs) assert.ok(!/hidden/.test(r.text + r.question + r.answer), r.id + ' says hidden');
  assert.ok(sp('glyphwisp') > 2 && r2.answer === 'fast');
  const rule = RX.getReadingExtrasRule(lv), got: any = {}; for (let w = 1; w <= 8; w++) { const x = RX.getGapExtra(rule, w, 7); if (x) got[w] = x; }
  assert.deepEqual(got, { 2: 'scout', 3: 'order', 4: 'scout', 5: 'order', 6: 'scout', 7: 'order' });
});
ok('older levels, towers, creatures, ground, scout reports and Test Plans unchanged', () => {
  for (const id of LB.LEVEL_ORDER) { const a = { ...L.LEVELS[id] }, b = { ...LB.LEVELS[id] }; if (id === 'w7-l1') { delete a.nextLevelId; delete b.nextLevelId; } assert.equal(js(a), js(b), id); assert.equal(js(SR.SCOUT_REPORTS[id]), js(SB.SCOUT_REPORTS[id]), id); assert.equal(js(BG.BUILD_GROUND[id]), js(BB.BUILD_GROUND[id]), id); assert.equal(js(TP.plansFor(id, 'normal')), js(TB.plansFor(id, 'normal')), id); }
  for (const k in LB.DEFENDERS) assert.equal(js(L.DEFENDERS[k]), js(LB.DEFENDERS[k]), k); for (const k in LB.CREATURES) assert.equal(js(L.CREATURES[k]), js(LB.CREATURES[k]), k);
});
ok('the Lab: both smart plans legal and win Normal', () => {
  const run = (plan: any) => SIM.simulateBattle({ levelId: 'w7-l2', difficulty: 'normal', towerPlan: J(plan), readingAccuracy: 0.6, dt: 0.05, seed: 101, readMode: 'speak', playBonusSurge: false, maxWaves: 25, strictBuildOrder: false, validatePlacement: true, useHeroPowers: true, buyDuringWaves: true, spendLeftoverCrystals: true, preservePlanOrder: true, saveHeroPowersForFinal: false });
  for (const k of ['A', 'C']) { const r = run(JSON.parse(fs.readFileSync(path.join(REPO, `tools/power-plan/step9w7l2/smart/${k}_traced.json`), 'utf8'))); assert.equal(r.win, true, k); assert.equal(r.placementWarnings.length, 0, k); }
});
console.log(`${pass} of ${n} passed`); process.exit(pass === n ? 0 : 1);
