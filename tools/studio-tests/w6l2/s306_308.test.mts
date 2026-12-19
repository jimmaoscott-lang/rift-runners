// S-306 to S-308 test (W6-L2 Hangar Nine World batch) (Claude's, not copied into the Studio). Run from the Studio root:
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
const lv = L.LEVELS['w6-l2'];
const l1 = L.LEVELS['w6-l1'];

ok('S-306 Sonic Cannon: planned numbers, road defender with the Snare code, plain damage, limit 2, both specialties open', () => {
  const d = L.DEFENDERS.sonic, p = PD.PLANNED_DEFENDERS.sonic;
  assert.equal(d.behavior, 'gravity'); assert.equal(d.damageType, 'physical'); assert.equal(d.kind, 'trail');
  assert.equal(d.cost, p.cost); assert.deepEqual(d.up, p.up); assert.deepEqual(d.levels, p.levels);
  assert.deepEqual(d.spec.a.stats, p.spec.a.stats); assert.deepEqual(d.spec.b.stats, p.spec.b.stats);
  assert.equal(SIM.DEFENDER_FIELD_LIMITS.sonic, 2); assert.ok(L.ALL_DEFENDER_ORDER.includes('sonic'));
  assert.equal(L.specOpensLabel(lv, 'sonic', 'a'), null); assert.equal(L.specOpensLabel(lv, 'sonic', 'b'), null);
  assert.equal(L.specOpensLabel(lv, 'drone', 'a'), 'Opens in World 7');
  assert.equal(d.desc, 'Set it on the road. The blast will slow a robot and push it back up the road. It can reach up in the air, too.');
  assert.equal(d.spec.a.desc, 'A big blast. It can push hard and reach far.'); assert.equal(d.spec.b.desc, 'A sharp blast. It can crack a metal coat.');
  assert.ok(JSON.stringify(ES).includes('Cañón Sónico')); assert.ok(SP.SPRITE_URLS.sonic.includes('sonic_cannon'));
  const eng = fs.readFileSync(path.join(here, 'src/game/CanvasBattleEngine.ts'), 'utf8');
  assert.ok(eng.includes("def.type === 'gravity' || def.type === 'sonic'")); assert.ok(eng.includes("isSonic ? 'physical' : 'gravity'"));
});
ok('S-306 Jet Trooper and Riot Mech: planned numbers, Intel text, pictures', () => {
  for (const [id, pic] of [['jettrooper', 'jet_trooper'], ['riotmech', 'riot_mech']]) {
    const c = L.CREATURES[id], p = { ...PC.PLANNED_CREATURES[id] }; delete p.first; delete p.machine;
    assert.deepEqual(c, p, id); assert.ok(SP.SPRITE_URLS[id].includes(pic), id);
    const card = IN.getCreatureIntel(id); assert.ok(card && card.does && card.beats && card.esDoes && card.esBeats, id);
  }
  assert.equal(IN.getCreatureIntel('jettrooper').does + ' ' + IN.getCreatureIntel('jettrooper').beats,
    'A robot with a jet pack. It can fly fast. The metal coat will block part of a hit.');
  assert.equal(IN.getCreatureIntel('riotmech').does + ' ' + IN.getCreatureIntel('riotmech').beats,
    'A heavy robot with a metal coat and a hard shell. It is slow, but it can take a big hit and keep on. A zap or a big blast will pass the shell.');
  assert.equal(L.CREATURES.jettrooper.flying, true); assert.equal(L.CREATURES.riotmech.shielded, true); assert.ok(!L.CREATURES.riotmech.flying);
});
ok('S-307 map, ground, waves, health, crystals, towers and locked specialties', () => {
  const m = JSON.parse(fs.readFileSync(path.join(REPO, 'tools/power-plan/step9w6l2/map_traced.json'), 'utf8'));
  assert.ok(lv.backdropImage.includes('hangar_nine')); assert.equal(SP.MAP_URLS['w6-l2'], lv.backdropImage);
  for (const k of ['pathUv', 'extraPathsUv', 'riftUv', 'extraRiftsUv', 'campUv', 'wardenUv', 'noBuildPolys']) assert.deepEqual(JSON.parse(JSON.stringify(lv[k])), m[k], k);
  assert.equal(lv.separateRoads, false); assert.deepEqual(lv.bridgePolys, []);
  assert.equal(lv.noBuildPolys.filter((p: any) => p.label === 'No tower can stand in open sky').length, 3);
  assert.notEqual(BG.BUILD_GROUND['w6-l2'], BG.BUILD_GROUND['w6-l1']); assert.equal(BG.BUILD_GROUND['w6-l2'].length, 90);
  assert.deepEqual(lv.balance, { easy: 0.2, normal: 0.26, hard: 0.42, expert: 0.42 });
  assert.equal(lv.startCrystals, 700); assert.equal(lv.minWaves, 7); assert.equal(lv.waves.length, 7); assert.equal(lv.trapPower, undefined);
  assert.deepEqual(lv.defenders, [...l1.defenders, 'sonic']); assert.deepEqual(lv.lockedSpecs, { drone: 'a' });
  const w = JSON.parse(fs.readFileSync(path.join(REPO, 'tools/power-plan/step9w6l2/waves_traced.json'), 'utf8'));
  assert.deepEqual(JSON.parse(JSON.stringify(lv.waves)), w.waves); assert.deepEqual(JSON.parse(JSON.stringify(lv.wavesByDifficulty.easy)), w.wavesEasy);
  // Skyport Docks keeps its own map and words.
  assert.ok(l1.backdropImage.includes('skyport_docks')); assert.equal(l1.nextLevelId, 'w6-l2');
});
ok('S-308 battle orders: 48, key in the text, choices not; Skyport Docks keeps its 48', () => {
  const b = BO.BATTLE_ORDER_BANKS['w6-l2']; assert.equal(b.length, 48); assert.equal(new Set(b.map((o: any) => o.id)).size, 48);
  for (const o of b) { const ws = o.text.toLowerCase().match(/[a-z']+/g); assert.ok(ws.includes(o.key), o.id); for (const x of o.others) assert.ok(!ws.includes(x), o.id); }
  assert.equal(BO.BATTLE_ORDER_BANKS['w6-l1'].length, 48);
  const others = new Set(Object.entries(BO.BATTLE_ORDER_BANKS).filter(([k]) => k !== 'w6-l2').flatMap(([, v]: any) => v.map((o: any) => o.id)));
  for (const o of b) assert.ok(!others.has(o.id), 'id used by another level: ' + o.id);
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
ok('S-308 scout reports: each answer is right for its own question on Easy and on the main waves; no type twice in a row', () => {
  const rs = SR.SCOUT_REPORTS['w6-l2']; assert.equal(rs.length, 6);
  const C = SR.SCOUT_CREATURE; let lastType = '';
  for (const r of rs) {
    for (const list of [lv.waves, lv.wavesByDifficulty.easy]) assert.deepEqual(order(list[r.wave - 1]), r.named, r.id);
    for (const word of [r.answer, ...r.others]) assert.ok(C[word], word);
    const idx = (word: string) => r.named.indexOf(C[word]);
    let m, type;
    if (r.question === 'What will come last?') { type = 'last'; assert.equal(idx(r.answer), r.named.length - 1, r.id); }
    else if (r.question === 'What will not come in this wave?') { type = 'not'; assert.equal(idx(r.answer), -1, r.id); }
    else if ((m = /^What will follow the (\w+)\?$/.exec(r.question))) { type = 'after'; assert.equal(idx(r.answer), r.named.indexOf(C[m[1]]) + 1, r.id); }
    else if ((m = /^What will the (\w+)(?: beast)? follow\?$/.exec(r.question))) { type = 'before'; assert.equal(idx(r.answer), r.named.indexOf(C[m[1]]) - 1, r.id); }
    else assert.fail('unknown question ' + r.question);
    if (type !== 'not') for (const o of r.others) { assert.ok(idx(o) >= 0, r.id + ' ' + o); assert.notEqual(o, r.answer); }
    else for (const o of r.others) assert.ok(idx(o) >= 0, r.id + ' ' + o);
    assert.notEqual(type, lastType, r.id + ' same question type twice in a row'); lastType = type;
    assert.ok(!/\b(first|last)\b/i.test(r.text), r.id + ' cue word'); assert.ok(r.questionEs, r.id);
    const words = r.text.toLowerCase().match(/[a-z]+/g); assert.notEqual(words[1], r.answer, r.id + ' opens with the answer');
  }
});
ok('S-308 cards: scout reports before 2, 4 and 6, and the bonus is on here and off on Skyport Docks', () => {
  const rule = RX.getReadingExtrasRule(lv); const got: Record<number, string> = {};
  for (let w = 1; w <= 8; w++) { const x = RX.getGapExtra(rule, w, 7); if (x) got[w] = x; }
  assert.deepEqual(got, { 2: 'scout', 3: 'order', 4: 'scout', 5: 'order', 6: 'scout', 7: 'order' });
  assert.equal(rule.scoutBonus, true); assert.equal(RX.getReadingExtrasRule(l1).scoutBonus, false);
  const seen = [2, 4, 6].map((w) => SR.SCOUT_REPORTS['w6-l2'].find((r: any) => r.wave === w).question.replace(/the \w+/, 'X'));
  assert.equal(new Set(seen).size, 3, 'three different question kinds on the cards a student sees');
  assert.equal(SR.SCOUT_REPORTS['w6-l1'].length, 6);
});
console.log(`${pass} of ${n} passed`);
if (pass !== n) process.exit(1);
