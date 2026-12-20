// S-316 to S-318 test (W6-L3 Cloud Deck World batch) (Claude's, not copied into the Studio). Run from the Studio root:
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
const lv = L.LEVELS['w6-l3'];
const l2 = L.LEVELS['w6-l2'];
const eng = fs.readFileSync(path.join(here, 'src/game/CanvasBattleEngine.ts'), 'utf8');

ok('S-316 Radar Tower: planned numbers, a seeing ring that also shoots, plain damage, both specialties open', () => {
  const d = L.DEFENDERS.radar, p = PD.PLANNED_DEFENDERS.radar;
  assert.equal(d.behavior, 'archer'); assert.equal(d.damageType, 'physical'); assert.equal(d.kind, 'tower'); assert.equal(d.detects, true);
  assert.equal(d.cost, p.cost); assert.deepEqual(d.up, p.up); assert.deepEqual(d.levels, p.levels);
  assert.deepEqual(d.spec.a.stats, p.spec.a.stats); assert.deepEqual(d.spec.b.stats, p.spec.b.stats);
  assert.ok(L.ALL_DEFENDER_ORDER.includes('radar'));
  assert.equal(L.specOpensLabel(lv, 'radar', 'a'), null); assert.equal(L.specOpensLabel(lv, 'radar', 'b'), null);
  assert.equal(L.specOpensLabel(lv, 'drone', 'a'), 'Opens in World 7');
  assert.equal(d.desc, 'Set it by the road. If a ray is in the ring, you can see it and hit it. The radar can hit, too.');
  assert.equal(d.spec.a.desc, 'A wide ring. It can see far.'); assert.equal(d.spec.b.desc, 'A hard hit on a single target.');
  assert.ok(JSON.stringify(ES).includes('Torre de Radar')); assert.ok(SP.SPRITE_URLS.radar.includes('radar_tower'));
  assert.ok(eng.includes("def.type === 'archer' || def.type === 'lens' || def.type === 'drone' || def.type === 'radar'"), 'radar shoots in the archer branch');
  assert.ok(eng.includes("p.sourceDef?.type === 'radar' ? 'physical'"), 'radar shots do plain damage');
});
ok('S-316 Cloud Ray and Storm Mech: planned numbers, Intel text, pictures; ray hidden, visible on Easy; zap cannot hurt the mech', () => {
  for (const [id, pic] of [['cloudray', 'cloud_ray'], ['stormmech', 'storm_mech']]) {
    const c = { ...L.CREATURES[id] }, p = { ...PC.PLANNED_CREATURES[id] }; delete p.first; delete p.machine; delete c.camoEasyVisible;
    assert.deepEqual(c, p, id); assert.ok(SP.SPRITE_URLS[id].includes(pic), id);
    const card = IN.getCreatureIntel(id); assert.ok(card && card.does && card.beats && card.esDoes && card.esBeats, id);
  }
  const ray = L.CREATURES.cloudray, mech = L.CREATURES.stormmech;
  assert.equal(ray.flying, true); assert.equal(ray.camo, true); assert.equal(ray.camoEasyVisible, true);
  assert.equal(L.zapCannotHurt(mech), true); assert.equal(L.zapCannotHurt(ray), false); assert.ok(!mech.flying); assert.ok(!mech.camo);
  // The Lab's seeing rule: hidden outside a ring, seen inside a Radar's ring.
  const r = L.DEFENDERS.radar.levels[0].range * 26; // RANGE_UNIT_PX in sim.ts
  assert.equal(SIM.camoVisible({ x: 0, y: 0, cfg: ray }, []), false);
  assert.equal(SIM.camoVisible({ x: r * 0.9, y: 0, cfg: ray }, [{ x: 0, y: 0, r }]), true);
  assert.equal(SIM.camoVisible({ x: r * 1.1, y: 0, cfg: ray }, [{ x: 0, y: 0, r }]), false);
});
ok('S-317 map, ground, waves, health, crystals, towers and locked specialties', () => {
  const m = JSON.parse(fs.readFileSync(path.join(REPO, 'tools/power-plan/step9w6l3/map_traced.json'), 'utf8'));
  assert.ok(lv.backdropImage.includes('cloud_deck')); assert.equal(SP.MAP_URLS['w6-l3'], lv.backdropImage);
  for (const k of ['pathUv', 'extraPathsUv', 'riftUv', 'extraRiftsUv', 'campUv', 'wardenUv', 'noBuildPolys']) assert.deepEqual(JSON.parse(JSON.stringify(lv[k])), m[k], k);
  assert.equal(lv.separateRoads, false); assert.deepEqual(lv.bridgePolys, []);
  assert.equal(lv.noBuildPolys.filter((p: any) => p.label === 'No tower can stand in open sky').length, 3);
  assert.notEqual(BG.BUILD_GROUND['w6-l3'], BG.BUILD_GROUND['w6-l2']); assert.equal(BG.BUILD_GROUND['w6-l3'].length, 90);
  assert.deepEqual(lv.balance, { easy: 0.2, normal: 0.3, hard: 0.32, expert: 0.3 });
  assert.equal(lv.startCrystals, 700); assert.equal(lv.minWaves, 7); assert.equal(lv.waves.length, 7); assert.equal(lv.trapPower, undefined);
  assert.deepEqual(lv.defenders, [...l2.defenders, 'radar']); assert.deepEqual(lv.lockedSpecs, { drone: 'a' });
  const w = JSON.parse(fs.readFileSync(path.join(REPO, 'tools/power-plan/step9w6l3/waves_traced.json'), 'utf8'));
  assert.deepEqual(JSON.parse(JSON.stringify(lv.waves)), w.waves); assert.deepEqual(JSON.parse(JSON.stringify(lv.wavesByDifficulty.easy)), w.wavesEasy);
  assert.ok(eng.includes("this.level.id === 'w6-l2' || this.level.id === 'w6-l3' ? this.campPos.y - 66"), 'Anchor badge above the crystal');
  // Hangar Nine keeps its own map, waves and health.
  assert.ok(l2.backdropImage.includes('hangar_nine')); assert.equal(l2.nextLevelId, 'w6-l3');
  assert.deepEqual(l2.balance, { easy: 0.2, normal: 0.26, hard: 0.42, expert: 0.42 });
  // The first Cloud Ray and Storm Mech come alone at the end of Waves 1 and 2.
  const lastOf = (wv: any) => wv.groups[wv.groups.length - 1];
  for (const list of [lv.waves, lv.wavesByDifficulty.easy]) {
    assert.equal(lastOf(list[0]).type, 'cloudray'); assert.equal(lastOf(list[0]).count, 1);
    assert.equal(lastOf(list[1]).type, 'stormmech'); assert.equal(lastOf(list[1]).count, 1);
    assert.ok(!list[0].groups.slice(0, -1).some((g: any) => g.type === 'cloudray'));
    assert.ok(!list[0].groups.some((g: any) => g.type === 'stormmech') && !list[1].groups.slice(0, -1).some((g: any) => g.type === 'stormmech'));
  }
});
ok('S-318 battle orders: 48, key in the text, choices not; Hangar Nine keeps its 48', () => {
  const b = BO.BATTLE_ORDER_BANKS['w6-l3']; assert.equal(b.length, 48); assert.equal(new Set(b.map((o: any) => o.id)).size, 48);
  for (const o of b) { const ws = o.text.toLowerCase().match(/[a-z']+/g); assert.ok(ws.includes(o.key), o.id); for (const x of o.others) assert.ok(!ws.includes(x), o.id); }
  assert.equal(BO.BATTLE_ORDER_BANKS['w6-l2'].length, 48);
  const others = new Set(Object.entries(BO.BATTLE_ORDER_BANKS).filter(([k]) => k !== 'w6-l3').flatMap(([, v]: any) => v.map((o: any) => o.id)));
  for (const o of b) assert.ok(!others.has(o.id), 'id used by another level: ' + o.id);
  for (const o of b) assert.ok(!/\bdeck\b/i.test(o.text), o.id + ' says deck');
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
ok('S-318 scout reports: each answer is right for its own question on Easy and on the main waves; no type twice in a row', () => {
  const rs = SR.SCOUT_REPORTS['w6-l3']; assert.equal(rs.length, 6);
  // On Cloud Deck "brute" is the Storm Mech; the shared list still names the World 4 Barnacle Brute (nothing reads it).
  const C = { ...SR.SCOUT_CREATURE, brute: 'stormmech' }; let lastType = '';
  assert.equal(SR.SCOUT_CREATURE.ray, 'cloudray');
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
ok('S-318 cards: scout reports before 2, 4 and 6 with the bonus on; three kinds on the cards a student sees', () => {
  const rule = RX.getReadingExtrasRule(lv); const got: Record<number, string> = {};
  for (let w = 1; w <= 8; w++) { const x = RX.getGapExtra(rule, w, 7); if (x) got[w] = x; }
  assert.deepEqual(got, { 2: 'scout', 3: 'order', 4: 'scout', 5: 'order', 6: 'scout', 7: 'order' });
  assert.equal(rule.scoutBonus, true);
  const seen = [2, 4, 6].map((w) => SR.SCOUT_REPORTS['w6-l3'].find((r: any) => r.wave === w).question.replace(/the (storm )?\w+/, 'X'));
  assert.equal(new Set(seen).size, 3, 'three different question kinds on the cards a student sees');
  assert.equal(SR.SCOUT_REPORTS['w6-l2'].length, 6);
});
console.log(`${pass} of ${n} passed`);
if (pass !== n) process.exit(1);
