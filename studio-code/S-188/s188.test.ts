// S-188 test (Claude's, not copied into the Studio). Run from the Studio root after copying this file into tools/:
//   ORDERS_DOC=<path to docs/W4-L4-ORDERS.md> node_modules/.bin/tsx tools/s188.test.ts
// CLIPS=1 (after the clips are recorded) also requires a word clip for every order word, key and choice.
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
import { LEVELS } from '../src/data/level1';
import { W4_L4_BATTLE_ORDERS, W4_L3_BATTLE_ORDERS, W4_L2_BATTLE_ORDERS, W4_L1_BATTLE_ORDERS, W3_BATTLE_ORDERS, W3_L6_BATTLE_ORDERS, BATTLE_ORDER_BANKS, battleOrderDue } from '../src/data/battleOrders';
let n = 0;
function ok(name: string, fn: () => void) { fn(); n++; console.log('PASS ' + name); }
const doc = process.env.ORDERS_DOC ? fs.readFileSync(process.env.ORDERS_DOC, 'utf8') : '';
ok('ids w4d01 to w4d48 do not clash with other banks', () => {
  const all = [...W4_L1_BATTLE_ORDERS, ...W4_L2_BATTLE_ORDERS, ...W4_L3_BATTLE_ORDERS, ...W3_BATTLE_ORDERS, ...W3_L6_BATTLE_ORDERS].map((o) => o.id);
  for (const o of W4_L4_BATTLE_ORDERS) assert.ok(!all.includes(o.id), o.id);
});
ok('48 orders, text equals the doc in order, unique ids', () => {
  assert.equal(W4_L4_BATTLE_ORDERS.length, 48);
  assert.equal(new Set(W4_L4_BATTLE_ORDERS.map((o) => o.id)).size, 48);
  if (doc) {
    const blk = doc.split('<!-- check: w4-l4 -->')[1].split('<!-- end check -->')[0];
    assert.deepEqual(W4_L4_BATTLE_ORDERS.map((o) => o.text), blk.split('\n').map((l) => l.trim()).filter((l) => /^\d+\. /.test(l)).map((l) => l.replace(/^\d+\. /, '')));
  }
});
ok('each key is in its order; the two choices are not; all three differ', () => {
  for (const o of W4_L4_BATTLE_ORDERS) {
    const words: string[] = o.text.toLowerCase().match(/[a-z']+/g) || [];
    assert.ok(words.includes(o.key), o.id);
    for (const x of o.others) assert.ok(!words.includes(x), `${o.id} ${x}`);
    assert.equal(new Set([o.key, ...o.others]).size, 3, o.id);
  }
});
ok('no order names a creature or tower outright (crab, lurker, siren, runner, jelly, drifter, stalker, barnacle, poison, gun)', () => {
  for (const o of W4_L4_BATTLE_ORDERS) assert.ok(!/crab|lurk|siren|runner|jelly|drift|stalk|barnacle|poison|\bgun/i.test(o.text), o.id);
});
ok('Barnacle Wreck uses the bank; four cards on a 7-wave level (before Waves 3, 4, 6, 7); earlier banks unchanged', () => {
  assert.equal(BATTLE_ORDER_BANKS['w4-l4'], W4_L4_BATTLE_ORDERS);
  assert.equal(BATTLE_ORDER_BANKS['w4-l3'], W4_L3_BATTLE_ORDERS);
  assert.equal(BATTLE_ORDER_BANKS['w4-l2'], W4_L2_BATTLE_ORDERS);
  assert.equal(BATTLE_ORDER_BANKS['w4-l1'], W4_L1_BATTLE_ORDERS);
  assert.equal(BATTLE_ORDER_BANKS['w3-l5'], W3_BATTLE_ORDERS);
  assert.equal(BATTLE_ORDER_BANKS['w3-l6'], W3_L6_BATTLE_ORDERS);
  const lv: any = { ...LEVELS['w4-l4'], minWaves: 7, waves: Array.from({ length: 7 }, () => ({ hp: 1, groups: [] })) };
  const due = [2, 3, 4, 5, 6, 7].filter((w) => battleOrderDue(lv, 'normal', w));
  assert.deepEqual(due, [3, 4, 6, 7]);
});
if (process.env.CLIPS) ok('every order word, key and choice has a word clip', () => {
  const man = JSON.parse(fs.readFileSync('public/assets/audio/words/manifest.json', 'utf8')).en;
  const miss = new Set<string>();
  for (const o of W4_L4_BATTLE_ORDERS) for (const w of [...(o.text.toLowerCase().match(/[a-z']+/g) || []), o.key, ...o.others]) if (!man[w]) miss.add(w);
  assert.deepEqual([...miss], []);
});
console.log(`${n} of ${n} passed`);
