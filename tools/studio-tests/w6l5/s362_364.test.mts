// S-362 to S-364 test (W6-L5 Overlord Spire World batch) (Claude's, not copied into the Studio). Run from the Studio root:
//   node_modules/.bin/tsx <this file>     env REPO = the director's repo (default /home/user/rift-runners)
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
import * as path from 'node:path';
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const here = process.cwd();
const REPO = process.env.REPO || '/home/user/rift-runners';
const L: any = await import(path.join(here, 'src/data/level1.ts'));
const PD: any = await import(path.join(here, 'src/balance/planned/plannedDefs.ts'));
const PC: any = await import(path.join(here, 'src/balance/planned/plannedCreatures.ts'));
const IN: any = await import(path.join(here, 'src/data/intel.ts'));
const ES: any = await import(path.join(here, 'src/data/ellSpanish.ts'));
const BO: any = await import(path.join(here, 'src/data/battleOrders.ts'));
const SR: any = await import(path.join(here, 'src/data/scoutReports.ts'));
const RX: any = await import(path.join(here, 'src/balance/readingExtras.ts'));
const SP: any = await import(path.join(here, 'src/game/sprites.ts'));
const BG: any = await import(path.join(here, 'src/data/buildGround.ts'));
const SIM: any = await import(path.join(here, 'src/balance/sim.ts'));
let n = 0, pass = 0;
function ok(name: string, fn: () => void) { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message); } }
const lv = L.LEVELS['w6-l5'];
const l4 = L.LEVELS['w6-l4'];
const eng = fs.readFileSync(path.join(here, 'src/game/CanvasBattleEngine.ts'), 'utf8');

const sim = fs.readFileSync(path.join(here, 'src/balance/sim.ts'), 'utf8');
ok('S-362 Orbital Laser: planned numbers, laser damage, whole-map reach, both specialties open, starts on strong', () => {
  const d = L.DEFENDERS.orbital, p = PD.PLANNED_DEFENDERS.orbital;
  assert.equal(d.behavior, 'tesla'); assert.equal(d.damageType, 'laser'); assert.equal(d.kind, 'tower');
  assert.equal(d.cost, p.cost); assert.deepEqual(d.up, p.up); assert.deepEqual(d.levels, p.levels);
  assert.deepEqual(d.spec.a.stats, p.spec.a.stats); assert.deepEqual(d.spec.b.stats, p.spec.b.stats);
  assert.equal(d.spec.a.cost, 300); assert.equal(d.spec.b.cost, 300);
  assert.ok(L.ALL_DEFENDER_ORDER.includes('orbital'));
  assert.equal(L.specOpensLabel(lv, 'orbital', 'a'), null); assert.equal(L.specOpensLabel(lv, 'orbital', 'b'), null);
  assert.equal(L.startTargetMode('orbital'), 'strong'); assert.equal(L.startTargetMode('rail'), 'strong');
  for (const t of L.ALL_DEFENDER_ORDER) if (t !== 'orbital' && t !== 'rail') assert.equal(L.startTargetMode(t), 'first', t);
  assert.ok(eng.includes('targetMode: startTargetMode(type)') && sim.includes('targetMode ?? startTargetMode(type)'));
  const doc = fs.readFileSync(path.join(REPO, 'docs/W6-L5-ORDERS-AND-SEAL.md'), 'utf8');
  for (const t of [d.desc, d.spec.a.desc, d.spec.b.desc]) assert.ok(doc.includes('> ' + t), t);
  assert.ok(JSON.stringify(ES).includes('Láser Orbital')); assert.ok(SP.SPRITE_URLS.orbital.includes('orbital_laser'));
});
ok('S-362 Escort Gunship and Skyport Overlord: planned numbers (Overlord health 3,600, no hold), cards, pictures', () => {
  for (const [id, pic] of [['gunship', 'escort_gunship'], ['overlord', 'skyport_overlord']]) {
    const c = { ...L.CREATURES[id] }, p = { ...PC.PLANNED_CREATURES[id] }; delete p.first;
    if (id === 'overlord') { assert.equal(c.hp, 3600); assert.equal(c.noHold, true); delete c.noHold; p.hp = 3600; }
    assert.deepEqual(JSON.parse(JSON.stringify(c)), p, id); assert.ok(SP.SPRITE_URLS[id].includes(pic), id); assert.ok(fs.existsSync(path.join(here, SP.SPRITE_URLS[id])), id);
    const card = IN.getCreatureIntel(id); assert.ok(card && card.does && card.beats && card.esDoes && card.esBeats, id);
  }
  assert.deepEqual(L.OVERLORD_RULES, { callAt: [0.66, 0.33], callCount: 2, callHp: 1 });
  assert.ok(eng.includes("} else if (cr.type === 'overlord') {") && sim.includes("} else if (cr.type === 'overlord') {"));
  assert.ok(eng.includes("'THE OVERLORD FALLS!'"));
});
ok('S-363 map, ground, waves, health, crystals, towers and locked specialties', () => {
  const m = JSON.parse(fs.readFileSync(path.join(REPO, 'tools/power-plan/step9w6l5/map_traced.json'), 'utf8'));
  assert.ok(lv.backdropImage.includes('overlord_spire')); assert.equal(SP.MAP_URLS['w6-l5'], lv.backdropImage); assert.ok(fs.existsSync(path.join(here, lv.backdropImage)));
  for (const k of ['pathUv', 'extraPathsUv', 'riftUv', 'extraRiftsUv', 'campUv', 'wardenUv', 'noBuildPolys']) assert.deepEqual(JSON.parse(JSON.stringify(lv[k])), m[k], k);
  assert.equal(lv.separateRoads, false); assert.deepEqual(lv.bridgePolys, []);
  assert.notEqual(BG.BUILD_GROUND['w6-l5'], BG.BUILD_GROUND['w6-l4']); assert.equal(BG.BUILD_GROUND['w6-l5'].length, 90);
  assert.deepEqual(lv.balance, { easy: 0.2, normal: 0.42, hard: 0.38, expert: 0.38 });
  assert.equal(lv.startCrystals, 820); assert.equal(lv.minWaves, 7); assert.equal(lv.waves.length, 7); assert.equal(lv.trapPower, undefined);
  assert.deepEqual(lv.defenders, [...l4.defenders, 'orbital']); assert.deepEqual(lv.lockedSpecs, { drone: 'a' });
  const w = JSON.parse(fs.readFileSync(path.join(REPO, 'tools/power-plan/step9w6l5/waves_traced.json'), 'utf8'));
  const clean = (x: any) => JSON.parse(JSON.stringify(x)).map((v: any) => ({ hp: v.hp, groups: v.groups.map((g: any) => ({ ...g, delay: Math.round((g.delay || 0) * 1000) / 1000 })) }));
  assert.deepEqual(clean(lv.waves), clean(w.waves)); assert.deepEqual(clean(lv.wavesByDifficulty.easy), clean(w.wavesEasy));
  assert.ok(l4.backdropImage.includes('storm_gantry')); assert.deepEqual(l4.balance, { easy: 0.22, normal: 0.36, hard: 0.34, expert: 0.29 });
  assert.ok(!l4.defenders.includes('orbital')); assert.equal(l4.startCrystals, 700); assert.equal(l4.wavesByDifficulty.easy, L.W6_L4_WAVES_EASY);
  for (const list of [lv.waves, lv.wavesByDifficulty.easy]) {
    const g1 = list[0].groups; assert.equal(g1[g1.length - 1].type, 'gunship'); assert.equal(g1[g1.length - 1].count, 1);
    assert.ok(!g1.slice(0, -1).some((g: any) => g.type === 'gunship'));
    const g7 = list[6].groups; assert.equal(g7[4].type, 'overlord'); assert.equal(g7[4].finalOnly, true); assert.equal(g7[5].type, 'jettrooper');
    assert.equal(list.flatMap((x: any) => x.groups).filter((g: any) => g.type === 'overlord').length, 1);
    for (let i = 1; i < 7; i++) assert.notEqual(list[i].groups[0].type, list[i - 1].groups[0].type, 'wave ' + (i + 1));
  }
});
// Kinds in the order their groups start (the same rule the scout pictures use).
function order(wave: any): string[] {
  const out: string[] = [];
  let cursor = 0;
  const t = wave.groups.map((g: any) => { const s = g.delay !== undefined ? g.delay : cursor; cursor = s + g.count * g.gap; return [s, g.type]; });
  t.sort((a: any, b: any) => a[0] - b[0]);
  for (const [, ty] of t) if (!out.includes(ty)) out.push(ty);
  return out;
}
ok('S-364 scout reports: each answer is right for its own question on Easy and on the main waves; no type twice in a row', () => {
  const rs = SR.SCOUT_REPORTS['w6-l5']; assert.equal(rs.length, 7);
  // "brute" is the Storm Mech; the shared list still names the World 4 Barnacle Brute (nothing reads it).
  const C = { ...SR.SCOUT_CREATURE, brute: 'stormmech' }; let lastType = '';
  assert.equal(SR.SCOUT_CREATURE.escort, 'gunship'); assert.equal(SR.SCOUT_CREATURE.overlord, 'overlord');
  for (const r of rs) {
    for (const list of [lv.waves, lv.wavesByDifficulty.easy]) assert.deepEqual(order(r.final ? list[r.wave - 1] : { groups: list[r.wave - 1].groups.filter((g: any) => !g.finalOnly) }), r.named, r.id);
    for (const word of [r.answer, ...r.others]) assert.ok(C[word], word);
    const idx = (word: string) => r.named.indexOf(C[word]);
    let m, type;
    if (r.question === 'What will come last?') { type = 'last'; assert.equal(idx(r.answer), r.named.length - 1, r.id); }
    else if (r.question === 'What will not come in this wave?') { type = 'not'; assert.equal(idx(r.answer), -1, r.id); }
    else if ((m = /^What will follow the (?:storm )?(\w+)\?$/.exec(r.question))) { type = 'after'; assert.equal(idx(r.answer), r.named.indexOf(C[m[1]]) + 1, r.id); }
    else if ((m = /^What will the (?:storm )?(\w+) follow\?$/.exec(r.question))) { type = 'before'; assert.equal(idx(r.answer), r.named.indexOf(C[m[1]]) - 1, r.id); }
    else assert.fail('unknown question ' + r.question);
    for (const o of r.others) { assert.ok(idx(o) >= 0, r.id + ' ' + o); assert.notEqual(o, r.answer); }
    if (!r.final) assert.notEqual(type, lastType, r.id + ' same question type twice in a row'); lastType = type;
    assert.ok(!/\b(first|last)\b/i.test(r.text), r.id + ' cue word'); assert.ok(r.questionEs, r.id);
    const words = r.text.toLowerCase().match(/[a-z]+/g); assert.notEqual(words[1], r.answer, r.id + ' opens with the answer');
    const sentences = r.text.split(/[.!?]/).filter((x: string) => x.trim()).length; assert.ok(sentences >= 2 && sentences <= 4, r.id);
    assert.ok(r.named.length >= 4 && r.named.length <= 6, r.id);
  }
});
ok('S-364 cards: scout reports before 2, 4 and 6 with the bonus on; three kinds on the cards a student sees', () => {
  const rule = RX.getReadingExtrasRule(lv); const got: Record<number, string> = {};
  for (let w = 1; w <= 8; w++) { const x = RX.getGapExtra(rule, w, 7); if (x) got[w] = x; }
  assert.deepEqual(got, { 2: 'scout', 3: 'order', 4: 'scout', 5: 'order', 6: 'scout', 7: 'order' });
  assert.equal(rule.scoutBonus, true);
  assert.ok(RX.SEAL_LEVEL_IDS.includes('w6-l5'), 'the Seal');
  const [a7, b7] = SR.SCOUT_REPORTS['w6-l5'].filter((r: any) => r.wave === 7); assert.equal(a7.question, b7.question); assert.equal(a7.answer, b7.answer); assert.notEqual(Boolean(a7.final), Boolean(b7.final));
  const seen = [2, 4, 6].map((w) => SR.SCOUT_REPORTS['w6-l5'].find((r: any) => r.wave === w).question.replace(/the (storm )?\w+/, 'X'));
  assert.equal(new Set(seen).size, 3, 'three different question kinds on the cards a student sees');
  assert.equal(SR.SCOUT_REPORTS['w6-l4'].length, 6);
});
// The tower and the boss at work in the Lab: small direct battles.
ok('S-362 the Lab: Escort Call sends 2 Gunships at two thirds and 2 more at one third; Sweeping Orbit hits more than one', () => {
  const plan = JSON.parse(fs.readFileSync(path.join(REPO, 'tools/power-plan/step9w6l5/smart/A_traced.json'), 'utf8'));
  const run = (pl: any) => SIM.simulateBattle({ levelId: 'w6-l5', difficulty: 'normal', towerPlan: JSON.parse(JSON.stringify(pl)), readingAccuracy: 0.9, dt: 0.05, seed: 101, readMode: 'speak', playBonusSurge: false, maxWaves: 25, strictBuildOrder: false, validatePlacement: true, useHeroPowers: true, buyDuringWaves: true, spendLeftoverCrystals: true, preservePlanOrder: true, saveHeroPowersForFinal: false });
  const on = run(plan); assert.equal(on.outcome ?? on.result, 'win');
  const keep = L.OVERLORD_RULES.callAt; (L.OVERLORD_RULES as any).callAt = [];
  const off = run(plan); (L.OVERLORD_RULES as any).callAt = keep;
  assert.notEqual(JSON.stringify(on.combatReport), JSON.stringify(off.combatReport), 'Escort Call changed nothing');
  const st = L.DEFENDERS.orbital.spec.a.stats;
  const four = JSON.parse(fs.readFileSync(path.join(REPO, 'tools/power-plan/step9w6l5/smart/A4orbital_traced.json'), 'utf8'));
  const orb = four.map((t: any) => t.type === 'orbital' ? { ...t, upgrades: (t.upgrades || []).map((u: any) => u.spec ? { ...u, spec: 'a', buyBeforeWave: 2 } : u) } : t);
  const three = run(orb).combatReport.damageByWeapon; const c = st.chain; st.chain = 1; const one = run(orb).combatReport.damageByWeapon; st.chain = c;
  console.log('     orbital damage: sweep 3 = ' + JSON.stringify(three.orbital) + ', sweep 1 = ' + JSON.stringify(one.orbital));
  assert.notDeepEqual(three, one);
});
console.log(`${pass} of ${n} passed`);
if (pass !== n) process.exit(1);
