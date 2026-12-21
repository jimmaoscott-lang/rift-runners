// S-330 to S-332 test (W6-L4 Storm Gantry World batch) (Claude's, not copied into the Studio). Run from the Studio root:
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
const lv = L.LEVELS['w6-l4'];
const l3 = L.LEVELS['w6-l3'];
const eng = fs.readFileSync(path.join(here, 'src/game/CanvasBattleEngine.ts'), 'utf8');

ok('S-330 Missile Silo: planned numbers, a blast with whole-map reach, plain damage, both specialties open', () => {
  const d = L.DEFENDERS.missile, p = PD.PLANNED_DEFENDERS.missile;
  assert.equal(d.behavior, 'ember'); assert.equal(d.damageType, 'physical'); assert.equal(d.kind, 'tower');
  assert.equal(d.cost, p.cost); assert.deepEqual(d.up, p.up); assert.deepEqual(d.levels, p.levels);
  assert.deepEqual(d.spec.a.stats, p.spec.a.stats); assert.deepEqual(d.spec.b.stats, p.spec.b.stats);
  assert.ok(L.ALL_DEFENDER_ORDER.includes('missile'));
  assert.equal(L.specOpensLabel(lv, 'missile', 'a'), null); assert.equal(L.specOpensLabel(lv, 'missile', 'b'), null);
  assert.equal(L.specOpensLabel(lv, 'drone', 'a'), 'Opens in World 7');
  assert.equal(d.name, 'Missile Silo');
  assert.equal(d.desc, 'Set it far from the road. It can hit a target at the far end of the map. It is slow, but the blast is big.');
  assert.equal(d.spec.a.name, 'Cluster Missiles'); assert.equal(d.spec.a.desc, 'A wide blast. It can hit a whole pack.');
  assert.equal(d.spec.b.name, 'Bunker Missiles'); assert.equal(d.spec.b.desc, 'A huge blast for a giant target.');
  assert.ok(JSON.stringify(ES).includes('Silo de Misiles')); assert.ok(SP.SPRITE_URLS.missile.includes('missile_silo'));
  assert.ok(eng.includes("def.type === 'rocket' || def.type === 'missile'"), 'the Silo fires the rocket code');
  assert.ok(eng.includes("source: p.sourceDef?.type === 'missile' ? 'missile' : 'rocket'"), 'Silo kills booked to the Silo');
});
ok('S-330 Airship and Hornet Drone: planned numbers, names, Intel text, pictures; the ship drops 3 jets', () => {
  for (const [id, pic] of [['airship', 'airship'], ['gundrone', 'gun_drone']]) {
    const c = { ...L.CREATURES[id] }, p = { ...PC.PLANNED_CREATURES[id] }; delete p.first; delete p.disables; delete p.name; delete c.name; delete c.jam;
    assert.deepEqual(JSON.parse(JSON.stringify(c)), p, id); assert.ok(SP.SPRITE_URLS[id].includes(pic), id);
    const card = IN.getCreatureIntel(id); assert.ok(card && card.does && card.beats && card.esDoes && card.esBeats, id);
  }
  assert.equal(L.CREATURES.airship.name, 'Airship'); assert.equal(L.CREATURES.gundrone.name, 'Hornet Drone');
  assert.deepEqual(L.CREATURES.airship.splitsInto, { type: 'jettrooper', count: 3 });
  assert.deepEqual(L.CREATURES.gundrone.jam, { range: 3.5, every: 6, seconds: 2 });
  const a = IN.getCreatureIntel('airship'), g = IN.getCreatureIntel('gundrone');
  assert.equal(a.does + ' ' + a.beats, 'A giant ship that can fly. It is slow and has a metal coat. Shoot it down, and each jet in it will drop to the road. Hit it far from the base.');
  assert.equal(g.does + ' ' + g.beats, 'A little robot that can fly fast. It will sting a cannon near the road and jam it for a moment. It can not jam a trap on the road.');
});
ok('S-330 the jam: same rule in the game and the Lab; towers only; a dimmed tower with the word Jam', () => {
  const sim = fs.readFileSync(path.join(here, 'src/balance/sim.ts'), 'utf8');
  assert.ok(sim.includes("} else if (cr.cfg.jam) {") && sim.includes("this.getDefenderDef(d.type)?.kind !== 'tower'") && sim.includes('best.frozenUntil = this.simClock + jam.seconds;'));
  assert.ok(eng.includes("} else if (crCfg.jam) {") && eng.includes("DEFENDERS[d.type]?.kind !== 'tower' || (d.jamTimer || 0) > 0") && eng.includes('best.jamTimer = jam.seconds;'));
  assert.ok(eng.includes("if ((def.jamTimer || 0) > 0) {") && /ctx\.fillText\('Jam', x, y - \d+\);/.test(eng) && /bold 13px Lexend[^\n]*\n[^\n]*\n[^\n]*\n\s*ctx\.fillText\('Jam'/.test(eng)); // S-334 restyled the badge (still the word Jam in Lexend)
  for (const t of ['spike', 'golem', 'gravity', 'fog', 'shocktrap', 'sonic']) assert.notEqual(L.DEFENDERS[t].kind, 'tower', t + ' is a road defender');
  // The jam changes a battle: plan A on Hard, seed 101, with and without the jam.
  const plan = JSON.parse(fs.readFileSync(path.join(REPO, 'tools/power-plan/step9w6l4/smart/A_traced.json'), 'utf8'));
  const run = () => SIM.simulateBattle({ levelId: 'w6-l4', difficulty: 'hard', towerPlan: JSON.parse(JSON.stringify(plan)), readingAccuracy: 0.8, dt: 0.05, seed: 101, readMode: 'speak', playBonusSurge: false, maxWaves: 25, strictBuildOrder: false, validatePlacement: true, useHeroPowers: true, buyDuringWaves: true, spendLeftoverCrystals: true, preservePlanOrder: true, saveHeroPowersForFinal: false });
  const on = JSON.stringify(run().combatReport.damageByWeapon);
  const keep = L.CREATURES.gundrone.jam; delete L.CREATURES.gundrone.jam;
  const off = JSON.stringify(run().combatReport.damageByWeapon); L.CREATURES.gundrone.jam = keep;
  assert.notEqual(on, off, 'the jam changed nothing');
});
ok('S-331 map, ground, waves, health, crystals, towers and locked specialties', () => {
  const m = JSON.parse(fs.readFileSync(path.join(REPO, 'tools/power-plan/step9w6l4/map_traced.json'), 'utf8'));
  assert.ok(lv.backdropImage.includes('storm_gantry')); assert.equal(SP.MAP_URLS['w6-l4'], lv.backdropImage);
  for (const k of ['pathUv', 'extraPathsUv', 'riftUv', 'extraRiftsUv', 'campUv', 'wardenUv', 'noBuildPolys']) assert.deepEqual(JSON.parse(JSON.stringify(lv[k])), m[k], k);
  assert.equal(lv.separateRoads, false); assert.deepEqual(lv.bridgePolys, []);
  assert.equal(lv.noBuildPolys.filter((p: any) => p.label === 'No tower can stand in open sky').length, 3);
  assert.notEqual(BG.BUILD_GROUND['w6-l4'], BG.BUILD_GROUND['w6-l3']); assert.equal(BG.BUILD_GROUND['w6-l4'].length, 90);
  assert.deepEqual(lv.balance, { easy: 0.22, normal: 0.36, hard: 0.34, expert: 0.29 });
  assert.equal(lv.startCrystals, 700); assert.equal(lv.minWaves, 7); assert.equal(lv.waves.length, 7); assert.equal(lv.trapPower, undefined);
  assert.deepEqual(lv.defenders, [...l3.defenders, 'missile']); assert.deepEqual(lv.lockedSpecs, { drone: 'a' });
  const w = JSON.parse(fs.readFileSync(path.join(REPO, 'tools/power-plan/step9w6l4/waves_traced.json'), 'utf8'));
  assert.deepEqual(JSON.parse(JSON.stringify(lv.waves)), w.waves); assert.deepEqual(JSON.parse(JSON.stringify(lv.wavesByDifficulty.easy)), w.wavesEasy);
  assert.ok(eng.includes("this.level.id === 'w6-l3' || this.level.id === 'w6-l4' ? this.campPos.y - 66"), 'Anchor badge above the crystal');
  // Cloud Deck keeps its own map, waves and health.
  assert.ok(l3.backdropImage.includes('cloud_deck')); assert.equal(l3.nextLevelId, 'w6-l4');
  assert.deepEqual(l3.balance, { easy: 0.2, normal: 0.3, hard: 0.32, expert: 0.3 });
  // The first Hornet Drone and Airship come alone at the end of Waves 1 and 2.
  const lastOf = (wv: any) => wv.groups[wv.groups.length - 1];
  for (const list of [lv.waves, lv.wavesByDifficulty.easy]) {
    assert.equal(lastOf(list[0]).type, 'gundrone'); assert.equal(lastOf(list[0]).count, 1);
    assert.equal(lastOf(list[1]).type, 'airship'); assert.equal(lastOf(list[1]).count, 1);
    assert.ok(!list[0].groups.slice(0, -1).some((g: any) => g.type === 'gundrone'));
    assert.ok(!list[0].groups.some((g: any) => g.type === 'airship') && !list[1].groups.slice(0, -1).some((g: any) => g.type === 'airship'));
  }
});
ok('S-332 battle orders: 48, key in the text, choices not; Cloud Deck keeps its 48', () => {
  const b = BO.BATTLE_ORDER_BANKS['w6-l4']; assert.equal(b.length, 48); assert.equal(new Set(b.map((o: any) => o.id)).size, 48);
  for (const o of b) { const ws = o.text.toLowerCase().match(/[a-z']+/g); assert.ok(ws.includes(o.key), o.id); for (const x of o.others) assert.ok(!ws.includes(x), o.id); }
  assert.equal(BO.BATTLE_ORDER_BANKS['w6-l3'].length, 48);
  const others = new Set(Object.entries(BO.BATTLE_ORDER_BANKS).filter(([k]) => k !== 'w6-l4').flatMap(([, v]: any) => v.map((o: any) => o.id)));
  for (const o of b) assert.ok(!others.has(o.id), 'id used by another level: ' + o.id);
  for (const o of b) assert.ok(!/\b(gun|tower|mech|missile)\b/i.test(o.text), o.id + ' says a word cards avoid');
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
ok('S-332 scout reports: each answer is right for its own question on Easy and on the main waves; no type twice in a row', () => {
  const rs = SR.SCOUT_REPORTS['w6-l4']; assert.equal(rs.length, 6);
  // "brute" is the Storm Mech; the shared list still names the World 4 Barnacle Brute (nothing reads it).
  const C = { ...SR.SCOUT_CREATURE, brute: 'stormmech' }; let lastType = '';
  assert.equal(SR.SCOUT_CREATURE.airship, 'airship'); assert.equal(SR.SCOUT_CREATURE.hornet, 'gundrone');
  for (const r of rs) {
    for (const list of [lv.waves, lv.wavesByDifficulty.easy]) assert.deepEqual(order(list[r.wave - 1]), r.named, r.id);
    for (const word of [r.answer, ...r.others]) assert.ok(C[word], word);
    const idx = (word: string) => r.named.indexOf(C[word]);
    let m, type;
    if (r.question === 'What will come last?') { type = 'last'; assert.equal(idx(r.answer), r.named.length - 1, r.id); }
    else if (r.question === 'What will not come in this wave?') { type = 'not'; assert.equal(idx(r.answer), -1, r.id); }
    else if ((m = /^What will follow the (?:storm )?(\w+)\?$/.exec(r.question))) { type = 'after'; assert.equal(idx(r.answer), r.named.indexOf(C[m[1]]) + 1, r.id); }
    else if ((m = /^What will the (?:storm )?(\w+) follow\?$/.exec(r.question))) { type = 'before'; assert.equal(idx(r.answer), r.named.indexOf(C[m[1]]) - 1, r.id); }
    else assert.fail('unknown question ' + r.question);
    for (const o of r.others) { assert.ok(idx(o) >= 0, r.id + ' ' + o); assert.notEqual(o, r.answer); }
    assert.notEqual(type, lastType, r.id + ' same question type twice in a row'); lastType = type;
    assert.ok(!/\b(first|last)\b/i.test(r.text), r.id + ' cue word'); assert.ok(r.questionEs, r.id);
    const words = r.text.toLowerCase().match(/[a-z]+/g); assert.notEqual(words[1], r.answer, r.id + ' opens with the answer');
    const sentences = r.text.split(/[.!?]/).filter((x: string) => x.trim()).length; assert.ok(sentences >= 2 && sentences <= 4, r.id);
    assert.ok(r.named.length >= 4 && r.named.length <= 6, r.id);
  }
});
ok('S-332 cards: scout reports before 2, 4 and 6 with the bonus on; three kinds on the cards a student sees', () => {
  const rule = RX.getReadingExtrasRule(lv); const got: Record<number, string> = {};
  for (let w = 1; w <= 8; w++) { const x = RX.getGapExtra(rule, w, 7); if (x) got[w] = x; }
  assert.deepEqual(got, { 2: 'scout', 3: 'order', 4: 'scout', 5: 'order', 6: 'scout', 7: 'order' });
  assert.equal(rule.scoutBonus, true);
  const seen = [2, 4, 6].map((w) => SR.SCOUT_REPORTS['w6-l4'].find((r: any) => r.wave === w).question.replace(/the (storm )?\w+/, 'X'));
  assert.equal(new Set(seen).size, 3, 'three different question kinds on the cards a student sees');
  assert.equal(SR.SCOUT_REPORTS['w6-l3'].length, 6);
});
console.log(`${pass} of ${n} passed`);
if (pass !== n) process.exit(1);
