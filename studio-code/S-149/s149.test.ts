// S-149 test. Run from the Studio root: ORDERS_DOC=<path to docs/W3-ORDERS-AND-SEAL.md> node_modules/.bin/tsx tools/s149.test.ts
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
import { LEVELS, DIFFICULTY_ORDER } from '../src/data/level1';
import { W3_BATTLE_ORDERS, W3_BOSS_ORDERS, W3_L6_BATTLE_ORDERS, W3_BOSS_REUSED_L5, BATTLE_ORDER_BANKS, battleOrderDue, battleOrderPay,
  pickBattleOrder, battleOrderTokens, newBattleOrderRun, nextBattleOrder } from '../src/data/battleOrders';
import { RIFT_SEALS, getRiftSeal, sealSentences, sealWords, sealWordCount, sealTokens, pickSealCheck, sealCheckChoices, sealReadResult,
  sealTapResult, sealPay, riftSealDue, asSealLength, SEAL_LENGTHS } from '../src/data/riftSeal';
let n = 0;
function ok(name: string, fn: () => void) { fn(); n++; console.log('PASS ' + name); }
function rng(seed: number) { let s = seed >>> 0; return () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; }
const L5: any = LEVELS['w3-l5'], L6: any = LEVELS['w3-l6'];
const doc = process.env.ORDERS_DOC ? fs.readFileSync(process.env.ORDERS_DOC, 'utf8') : '';
const manifest = JSON.parse(fs.readFileSync('public/assets/audio/words/manifest.json', 'utf8')).en;
const NEW_CLIPS = ['boss', 'pass', 'ran', 'shrank', 'was', 'we', 'went', 'where', 'white', 'witch'];

ok('W3-L5 bank unchanged: 48 orders, same text as the doc', () => {
  assert.equal(W3_BATTLE_ORDERS.length, 48);
  if (doc) {
    const blk = doc.split('<!-- check: w3-l5 W3-L5 orders 3-8 words -->')[1].split('<!-- end check -->')[0];
    assert.deepEqual(W3_BATTLE_ORDERS.map((o) => o.text), blk.split('\n').map((l) => l.trim()).filter((l) => /^\d+\. /.test(l)).map((l) => l.replace(/^\d+\. /, '')));
  }
  assert.equal(BATTLE_ORDER_BANKS['w3-l5'], W3_BATTLE_ORDERS);
});
ok('boss bank: 34 orders equal the doc section 2 in order; Keep bank is 47 with unique ids', () => {
  assert.equal(W3_BOSS_ORDERS.length, 34);
  if (doc) {
    const blk = doc.split('<!-- check: w3-boss Boss orders 3-8 words -->')[1].split('<!-- end check -->')[0];
    assert.deepEqual(W3_BOSS_ORDERS.map((o) => o.text), blk.split('\n').map((l) => l.trim()).filter((l) => /^\d+\. /.test(l)).map((l) => l.replace(/^\d+\. /, '')));
  }
  assert.equal(W3_L6_BATTLE_ORDERS.length, 47);
  assert.equal(new Set(W3_L6_BATTLE_ORDERS.map((o) => o.id)).size, 47);
  assert.equal(new Set(W3_L6_BATTLE_ORDERS.map((o) => o.text)).size, 47);
  assert.deepEqual(W3_L6_BATTLE_ORDERS.slice(34).map((o) => o.id), W3_BOSS_REUSED_L5.map((k) => 'w3o' + String(k).padStart(2, '0')));
  assert.equal(BATTLE_ORDER_BANKS['w3-l6'], W3_L6_BATTLE_ORDERS);
  assert.ok(!W3_L6_BATTLE_ORDERS.some((o) => /bridge|rope/.test(o.text)), 'no bridge on this map');
});
ok('every boss check: key in the order, others not, three different choices, 3 to 8 words', () => {
  for (const o of W3_L6_BATTLE_ORDERS) {
    const ws = o.text.toLowerCase().match(/[a-z]+/g)!;
    assert.ok(ws.length >= 3 && ws.length <= 8, o.id);
    assert.ok(ws.includes(o.key), o.id);
    for (const x of o.others) assert.ok(!ws.includes(x), o.id + ' ' + x);
    assert.equal(new Set([o.key, ...o.others]).size, 3);
    assert.equal(battleOrderTokens(o).filter((t) => t.hidden).length, 1);
    assert.equal(battleOrderTokens(o).map((t) => t.text).join(''), o.text);
  }
});
ok('every word and choice in the Keep bank and the Seal has a clip, or is one of the 10 new clips', () => {
  const words = new Set<string>();
  for (const o of W3_L6_BATTLE_ORDERS) { for (const w of o.text.toLowerCase().match(/[a-z]+/g)!) words.add(w); words.add(o.others[0]); words.add(o.others[1]); }
  const seal = RIFT_SEALS['w3-l6']!;
  for (const len of SEAL_LENGTHS) { for (const s of seal.sentences[len]) for (const w of sealWords(s)) words.add(w); for (const c of seal.checks[len]) { words.add(c.others[0]); words.add(c.others[1]); } }
  const missing = [...words].filter((w) => !manifest[w]).sort();
  console.log('   words', words.size, 'no clip yet:', missing.join(' '));
  assert.deepEqual(missing.filter((w) => !NEW_CLIPS.includes(w)), []);
  assert.deepEqual(NEW_CLIPS.filter((w) => !words.has(w)), []);
});
ok('order gaps and pay on W3-L6 unchanged (Waves 3, 5, 7; 27 / 18 / 9 / 5); no repeats in a battle', () => {
  assert.deepEqual([1, 2, 3, 4, 5, 6, 7, 8, 9].filter((w) => battleOrderDue(L6, 'normal', w)), [3, 5, 7]);
  assert.deepEqual([battleOrderPay(L6, true, 'first'), battleOrderPay(L6, false, 'first'), battleOrderPay(L6, true, 'second'), battleOrderPay(L6, true, 'miss')], [27, 18, 9, 5]);
  const r = rng(5); const shown: string[] = [];
  for (let i = 0; i < 47; i++) { const o = pickBattleOrder(L6, shown, r)!; assert.ok(!shown.includes(o.id)); shown.push(o.id); }
  const run = newBattleOrderRun(); const got: number[] = [];
  for (let w = 0; w < 9; w++) { const x = nextBattleOrder(L6, { phase: w === 0 ? 'build' : 'between', wave: w, difficulty: 'normal', bonusActive: false }, run, r); if (x) { got.push(x.beforeWave); assert.ok(W3_L6_BATTLE_ORDERS.includes(x.order)); } }
  assert.deepEqual(got, [3, 5, 7]);
});
ok('Seal text equals the doc (Candidate B, three lengths); 19 / 40 / 59 words', () => {
  const seal = getRiftSeal(L6)!;
  assert.equal(seal.title, 'The Rift Froze');
  assert.deepEqual(SEAL_LENGTHS.map((l) => sealWordCount(seal, l)), [19, 40, 59]);
  if (doc) for (const l of SEAL_LENGTHS) {
    const blk = doc.split(`<!-- check: w3-boss B ${l} -->`)[1].split('<!-- end check -->')[0].trim();
    assert.equal(sealSentences(seal, l).join(' '), blk);
  }
  for (const l of SEAL_LENGTHS) for (const s of sealSentences(seal, l)) { assert.ok(s.length <= 400 && /^[A-Za-z0-9 '.,!?;:"\-]+$/.test(s), 'the speech worker accepts it'); assert.ok(sealWords(s).length <= 22); }
  assert.equal(getRiftSeal(L5), null);
  assert.equal(asSealLength('huge'), 'normal'); assert.equal(asSealLength('short'), 'short');
});
ok('Seal checks: key in its sentence, others not in it, tokens rebuild the sentence with one hidden word', () => {
  const seal = getRiftSeal(L6)!;
  for (const l of SEAL_LENGTHS) {
    assert.ok(seal.checks[l].length >= 3);
    for (const c of seal.checks[l]) {
      const s = sealSentences(seal, l)[c.sentence]; const ws = sealWords(s);
      assert.ok(ws.includes(c.key), l + c.key);
      for (const x of c.others) assert.ok(!ws.includes(x), l + ' ' + x);
      const t = sealTokens(s, c.key);
      assert.equal(t.map((k) => k.text).join(''), s); assert.equal(t.filter((k) => k.hidden).length, 1);
      assert.equal(sealTokens(s).filter((k) => k.hidden).length, 0);
      assert.deepEqual(sealCheckChoices(c, rng(3)).sort(), [c.key, ...c.others].sort());
    }
    const seen = new Set<number>(); const r = rng(9); for (let i = 0; i < 60; i++) seen.add(pickSealCheck(seal, l, r).sentence);
    assert.equal(seen.size, seal.checks[l].length);
  }
});
ok('Seal pay: 90 read aloud, 60 tapped, 18 for the help share; 75% line', () => {
  assert.deepEqual([sealPay(L6, true, 'full'), sealPay(L6, false, 'full'), sealPay(L6, true, 'help'), sealPay(L6, false, 'help')], [90, 60, 18, 18]);
  assert.equal(sealReadResult(30, 40), 'full'); assert.equal(sealReadResult(29, 40), 'help'); assert.equal(sealReadResult(0, 0), 'help');
  assert.equal(sealTapResult(true), 'full'); assert.equal(sealTapResult(false), 'help');
});
ok('Seal due: only W3-L6, locks full, 6 waves done, calm moment, not in a Bonus Surge, not once done', () => {
  const st = (phase: string, wave: number, locksReady = true, bonusActive = false) => ({ phase, wave, locksReady, bonusActive });
  assert.equal(L6.minWaves, 7);
  assert.equal(riftSealDue(L6, st('between', 6), false), true);
  assert.equal(riftSealDue(L6, st('between', 5), false), false);
  assert.equal(riftSealDue(L6, st('wave', 6), false), false);
  assert.equal(riftSealDue(L6, st('between', 6, false), false), false);
  assert.equal(riftSealDue(L6, st('between', 8), false), true);
  assert.equal(riftSealDue(L6, st('between', 6, true, true), false), false);
  assert.equal(riftSealDue(L6, st('between', 6), true), false);
  for (const id of Object.keys(LEVELS)) if (id !== 'w3-l6') assert.equal(riftSealDue((LEVELS as any)[id], st('between', 20), false), false, id);
});
console.log(n + ' of ' + n + ' passed');
