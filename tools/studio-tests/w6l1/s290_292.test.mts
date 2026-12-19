// S-290 to S-292 test (Claude's, not copied into the Studio). Run from the Studio root:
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
let n = 0, pass = 0;
function ok(name: string, fn: () => void) { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message); } }
const lv = L.LEVELS['w6-l1'];

ok('S-290 Drone Bay: planned numbers, zap damage, two targets, fires like the Archer, Drone Swarm opens in World 7', () => {
  const d = L.DEFENDERS.drone, p = PD.PLANNED_DEFENDERS.drone;
  assert.equal(d.behavior, 'archer'); assert.equal(d.damageType, 'electric'); assert.equal(d.kind, 'tower');
  assert.equal(d.cost, p.cost); assert.deepEqual(d.up, p.up); assert.deepEqual(d.levels, p.levels);
  assert.deepEqual(d.spec.a.stats, p.spec.a.stats); assert.deepEqual(d.spec.b.stats, p.spec.b.stats);
  assert.equal(L.SPEC_OPENS_IN.drone, 'World 7'); assert.ok(L.ALL_DEFENDER_ORDER.includes('drone'));
  assert.equal(L.specOpensLabel(lv, 'drone', 'a'), 'Opens in World 7'); assert.equal(L.specOpensLabel(lv, 'drone', 'b'), null);
  assert.ok(ES.ELL_DEFENDER_ES?.drone || JSON.stringify(ES).includes('Bahía de Drones'));
  assert.ok(SP.SPRITE_URLS.drone.includes('drone_bay'));
});
ok('S-290 Sky Glider and Hover Bot: planned numbers; Glider flies; Bot is a shielded ground creature; Intel and pictures', () => {
  for (const [id, pic] of [['skyglider', 'sky_glider'], ['hoverbot', 'hover_bot']]) {
    const c = L.CREATURES[id], p = { ...PC.PLANNED_CREATURES[id] }; delete p.first; delete p.machine;
    assert.deepEqual(c, p, id); assert.ok(SP.SPRITE_URLS[id].includes(pic), id);
    const card = IN.getCreatureIntel(id); assert.ok(card && card.does && card.beats && card.esDoes && card.esBeats, id);
  }
  assert.equal(L.CREATURES.skyglider.flying, true); assert.equal(L.CREATURES.hoverbot.shielded, true);
  assert.ok(!L.CREATURES.hoverbot.flying);
});
ok('S-290 contact has the choice cantact (recorded in S-289); every Skyport choice has a recorded sound spelling', () => {
  const e = lv.realWords.find((x: any) => x.w === 'contact'); assert.deepEqual(e.options, ['cantact', 'condact']);
  const ch = JSON.parse(fs.readFileSync(path.join(REPO, 'docs/drafts/w6l1-choice-ipa.json'), 'utf8'));
  for (const x of [...lv.realWords, ...lv.runes]) for (const o of x.options) assert.ok(o in ch, o);
});
ok('S-291 map, ground, waves, health, crystals, towers and locked specialties', () => {
  assert.ok(lv.backdropImage.includes('skyport_docks')); assert.equal(SP.MAP_URLS['w6-l1'], lv.backdropImage);
  assert.equal(lv.extraPathsUv.length, 1); assert.equal(lv.extraRiftsUv.length, 1); assert.equal(lv.separateRoads, false);
  assert.equal(lv.noBuildPolys.filter((p: any) => p.label === 'No tower can stand in open sky').length, 7);
  assert.deepEqual(lv.bridgePolys.map((p: any) => p.label), ['West rope bridge', 'East rope bridge', 'South bridge']);
  assert.notEqual(BG.BUILD_GROUND['w6-l1'], BG.BUILD_GROUND['w5-l4']); assert.equal(BG.BUILD_GROUND['w6-l1'].length, 90);
  assert.deepEqual(lv.balance, { easy: 0.12, normal: 0.2, hard: 0.24, expert: 0.22 });
  assert.equal(lv.startCrystals, 700); assert.equal(lv.minWaves, 7); assert.equal(lv.waves.length, 7);
  assert.equal(lv.trapPower, undefined);
  assert.deepEqual(lv.defenders, [...L.LEVELS['w5-l5'].defenders, 'drone']); assert.deepEqual(lv.lockedSpecs, { drone: 'a' });
  const w = JSON.parse(fs.readFileSync(path.join(REPO, 'tools/power-plan/step9w6l1/waves_traced.json'), 'utf8'));
  assert.deepEqual(JSON.parse(JSON.stringify(lv.waves)), w.waves); assert.deepEqual(JSON.parse(JSON.stringify(lv.wavesByDifficulty.easy)), w.wavesEasy);
});
ok('S-292 battle orders: 48, key in the text, choices not', () => {
  const b = BO.BATTLE_ORDER_BANKS['w6-l1']; assert.equal(b.length, 48); assert.equal(new Set(b.map((o: any) => o.id)).size, 48);
  for (const o of b) { const ws = o.text.toLowerCase().match(/[a-z']+/g); assert.ok(ws.includes(o.key), o.id); for (const x of o.others) assert.ok(!ws.includes(x), o.id); }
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
ok('S-292 scout reports: each answer is right for its own question on Easy and on the main waves; no type twice in a row', () => {
  const rs = SR.SCOUT_REPORTS['w6-l1']; assert.equal(rs.length, 6);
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
ok('S-292 cards: World 6 has a card before Waves 2 to 7, scout reports before 2, 4 and 6', () => {
  const rule = RX.getReadingExtrasRule(lv); const got: Record<number, string> = {};
  for (let w = 1; w <= 8; w++) { const x = RX.getGapExtra(rule, w, 7); if (x) got[w] = x; }
  assert.deepEqual(got, { 2: 'scout', 3: 'order', 4: 'scout', 5: 'order', 6: 'scout', 7: 'order' });
  // World 5 reports had no question until S-297 (Dec 19); that is checked in tools/studio-tests/w5scout/s297.test.mts.
  assert.equal(SR.SCOUT_REPORTS['w5-l5'].length, 7);
});
console.log(`${pass} of ${n} passed`);
if (pass !== n) process.exit(1);
