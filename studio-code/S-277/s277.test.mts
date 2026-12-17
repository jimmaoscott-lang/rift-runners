// S-276 and S-277 test (Claude's, not copied into the Studio). Run from the Studio root:
//   node_modules/.bin/tsx tools/s277.test.mts          (CLIPS=1 also requires every order and Seal word to have a clip)
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
const L: any = await import('../src/data/level1');
const B: any = await import('../src/data/battleOrders');
const S: any = await import('../src/data/riftSeal');
const M: any = await import('../src/lib/metrics');
const K: any = await import('../src/lib/lockRule');
let n = 0, pass = 0;
function ok(name: string, fn: () => void) { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message); } }
const lv = L.LEVELS['w5-l5'];
const orders = B.BATTLE_ORDER_BANKS['w5-l5'];
const LOCKS = ['ar', 'or', 'er', 'air'];
const words = (t: string) => t.toLowerCase().match(/[a-z]+/g)!;

ok('W5-L5 is wired in as the World 5 boss after Charger Ridge', () => {
  assert.equal(lv.name, 'Titan Forge'); assert.equal(lv.num, 5);
  assert.equal(L.LEVELS['w5-l4'].nextLevelId, 'w5-l5'); assert.equal(lv.nextLevelId, undefined);
  assert.equal(L.LEVEL_ORDER[L.LEVEL_ORDER.indexOf('w5-l4') + 1], 'w5-l5');
  assert.equal(L.WORLDS.w5.levelIds[4], 'w5-l5');
});
ok('60 real words and 22 runes, each the same entry as in an earlier level', () => {
  assert.equal(lv.realWords.length, 60); assert.equal(lv.runes.length, 22);
  const earlier: any[] = ['w5-l1', 'w5-l2', 'w5-l3', 'w5-l4'].flatMap((id) => [...L.LEVELS[id].realWords, ...L.LEVELS[id].runes]);
  for (const e of [...lv.realWords, ...lv.runes]) assert.ok(earlier.includes(e), e.w);
});
ok('four locks by sound; every word counts toward one of them or is review', () => {
  assert.deepEqual(lv.vowels, LOCKS);
  const seen: Record<string, number> = {};
  for (const e of [...lv.realWords, ...lv.runes]) { const k = K.lockKeyFor(e.pattern, lv.lockGroups); seen[k] = (seen[k] || 0) + 1; }
  console.log('     ' + JSON.stringify(seen));
  for (const k of Object.keys(seen)) assert.ok(LOCKS.includes(k) || ['ear', 'eer', 'w_rule'].includes(k), k);
});
ok('clean ore and oar reads fill the or lock on this level; the all-time record keeps the spelling', () => {
  let p: any = { patterns: {}, levelPatterns: {} };
  const rule = K.lockRuleFor(lv, 'normal');
  for (const pat of ['ore', 'oar', 'or', 'ir', 'ur', 'er', 'are', 'air']) p = M.recordPatternRead(p, pat, true, 'w5-l5', rule, lv.lockGroups);
  const at = p.levelPatterns['w5-l5'];
  assert.deepEqual(Object.keys(at).sort(), ['air', 'er', 'or']);
  assert.equal(at.or.reads.length, 3); assert.equal(at.er.reads.length, 3); assert.equal(at.air.reads.length, 2);
  assert.equal(p.patterns.ore.reads.length, 1); assert.equal(p.patterns.are.reads.length, 1);
});
ok('a level without lock groups counts exactly as before', () => {
  let p: any = { patterns: {}, levelPatterns: {} };
  p = M.recordPatternRead(p, 'ore', true, 'w5-l1', K.lockRuleFor(L.LEVELS['w5-l1'], 'normal'), L.LEVELS['w5-l1'].lockGroups);
  assert.deepEqual(Object.keys(p.levelPatterns['w5-l1']), ['ore']);
  assert.equal(K.lockKeyFor('ea_short'), 'ea'); assert.equal(K.lockKeyFor('ore'), 'ore');
});
ok('40 battle orders with unique ids; each key is in its order and the wrong choices are not', () => {
  assert.equal(orders.length, 40);
  const all = Object.values(B.BATTLE_ORDER_BANKS as Record<string, any[]>).filter((v, i, a) => a.indexOf(v) === i).flat().map((o) => o.id);
  for (const o of orders) assert.equal(all.filter((i) => i === o.id).length, 1, 'id ' + o.id);
  for (const o of orders) { assert.ok(words(o.text).includes(o.key), o.id); for (const x of o.others) assert.ok(!words(o.text).includes(x), o.id + ' ' + x); }
});
ok('the Seal: 4, 7 and 10 sentences; every tap check is sound', () => {
  const seal = S.getRiftSeal(lv); assert.ok(seal);
  for (const [k, c] of [['short', 4], ['normal', 7], ['long', 10]] as const) {
    assert.equal(seal.sentences[k].length, c, k);
    for (const q of seal.checks[k]) { const w = words(seal.sentences[k][q.sentence]); assert.ok(w.includes(q.key), k + ' ' + q.key); for (const x of q.others) assert.ok(!w.includes(x), k + ' ' + q.key + ' ' + x); }
  }
});
ok('cutscene pictures and the map exist', () => {
  for (const id of ['opening', 'victory', 'defeat']) for (const b of lv.cutscenes[id].beats) assert.ok(fs.existsSync('.' + b.image), b.image);
  assert.ok(fs.existsSync('.' + lv.backdropImage));
});
if (process.env.CLIPS) ok('every word, order word and Seal word has a clip', () => {
  const man = JSON.parse(fs.readFileSync('public/assets/audio/words/manifest.json', 'utf8'));
  const need = new Set<string>();
  for (const o of orders) for (const x of [...words(o.text), o.key, ...o.others]) need.add(x);
  for (const list of Object.values(S.getRiftSeal(lv).sentences as Record<string, string[]>)) for (const t of list) for (const x of words(t)) need.add(x);
  for (const e of lv.realWords) need.add(e.w);
  const miss = [...need].filter((x) => !man.en[x]); assert.deepEqual(miss, []);
});
console.log(pass + '/' + n + ' passed');
if (pass !== n) process.exit(1);
