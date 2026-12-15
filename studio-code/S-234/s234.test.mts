// S-234 test (Claude's, not copied into the Studio). Run from the Studio root after copying this file into tools/:
//   ORDERS_DOC=<path to docs/W5-L1-ORDERS.md> node_modules/.bin/tsx tools/s234.test.mts
// CLIPS=1 (after the clips are recorded) also requires a word clip for every order word, key and choice.
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
import { LEVELS } from '../src/data/level1';
import * as BO from '../src/data/battleOrders';
import { getReadingExtrasRule } from '../src/balance/readingExtras';
const { W5_L1_BATTLE_ORDERS, BATTLE_ORDER_BANKS, battleOrderDue, pickBattleOrder } = BO as any;
let n = 0;
function ok(name: string, fn: () => void) { fn(); n++; console.log('PASS ' + name); }
const doc = process.env.ORDERS_DOC ? fs.readFileSync(process.env.ORDERS_DOC, 'utf8') : '';
const older = ['W3_BATTLE_ORDERS', 'W3_L6_BATTLE_ORDERS', 'W4_L1_BATTLE_ORDERS', 'W4_L2_BATTLE_ORDERS', 'W4_L3_BATTLE_ORDERS', 'W4_L4_BATTLE_ORDERS', 'W4_L5_BATTLE_ORDERS'];
ok('48 orders, ids w5a01 to w5a48, no clash with an older bank', () => {
  assert.equal(W5_L1_BATTLE_ORDERS.length, 48);
  assert.deepEqual(W5_L1_BATTLE_ORDERS.map((o: any) => o.id), Array.from({ length: 48 }, (_, i) => 'w5a' + String(i + 1).padStart(2, '0')));
  const all = older.flatMap((k) => (BO as any)[k].map((o: any) => o.id));
  for (const o of W5_L1_BATTLE_ORDERS) assert.ok(!all.includes(o.id), o.id);
});
ok('text equals docs/W5-L1-ORDERS.md in order' + (doc ? '' : ' (SKIPPED: no ORDERS_DOC)'), () => {
  if (!doc) return;
  const blk = doc.split('<!-- check: w5-l1 -->')[1].split('<!-- end check -->')[0];
  const lines = blk.split('\n').map((l) => l.trim()).filter((l) => /^\d+\. /.test(l)).map((l) => l.replace(/^\d+\. /, ''));
  assert.equal(lines.length, 48);
  assert.deepEqual(W5_L1_BATTLE_ORDERS.map((o: any) => o.text), lines);
});
ok('each key is in its order; the two choices are not; all three differ', () => {
  for (const o of W5_L1_BATTLE_ORDERS) {
    const words: string[] = o.text.toLowerCase().match(/[a-z']+/g) || [];
    assert.ok(words.includes(o.key), o.id);
    for (const x of o.others) assert.ok(!words.includes(x), `${o.id} ${x}`);
    assert.equal(new Set([o.key, ...o.others]).size, 3, o.id);
  }
});
ok('no order says gun or fire', () => {
  for (const o of W5_L1_BATTLE_ORDERS) assert.ok(!/\bguns?\b|\bfire/i.test([o.text, o.key, ...o.others].join(' ')), o.id);
});
ok('Cinder Gate uses the bank; older banks are the same lists as before', () => {
  assert.equal(BATTLE_ORDER_BANKS['w5-l1'], W5_L1_BATTLE_ORDERS);
  const ids: Record<string, string> = { 'w3-l5': 'W3_BATTLE_ORDERS', 'w3-l6': 'W3_L6_BATTLE_ORDERS', 'w4-l1': 'W4_L1_BATTLE_ORDERS', 'w4-l2': 'W4_L2_BATTLE_ORDERS', 'w4-l3': 'W4_L3_BATTLE_ORDERS', 'w4-l4': 'W4_L4_BATTLE_ORDERS', 'w4-l5': 'W4_L5_BATTLE_ORDERS' };
  for (const [lv, k] of Object.entries(ids)) assert.equal(BATTLE_ORDER_BANKS[lv], (BO as any)[k], lv);
  assert.equal(Object.keys(BATTLE_ORDER_BANKS).length, 8);
});
ok('five cards on a 7-wave battle (before Waves 3 to 7), on every difficulty; no scouts, no Seal', () => {
  const rule: any = getReadingExtrasRule(LEVELS['w5-l1']);
  assert.equal(rule.orders, true); assert.equal(rule.cards, 5); assert.ok(!rule.scouts); assert.ok(!rule.seal);
  const lv: any = { ...LEVELS['w5-l1'], minWaves: 7, waves: Array.from({ length: 7 }, () => ({ hp: 1, groups: [] })) };
  for (const d of ['easy', 'normal', 'hard', 'expert']) assert.deepEqual([2, 3, 4, 5, 6, 7].filter((w) => battleOrderDue(lv, d, w)), [3, 4, 5, 6, 7], d);
});
ok('pickBattleOrder gives a Cinder Gate order and does not repeat within a battle', () => {
  const shown: string[] = [];
  for (let i = 0; i < 5; i++) { const o = pickBattleOrder(LEVELS['w5-l1'], shown); assert.ok(o && /^w5a/.test(o.id)); assert.ok(!shown.includes(o.id)); shown.push(o.id); }
});
if (process.env.CLIPS) ok('every order word, key and choice has a word clip', () => {
  const man = JSON.parse(fs.readFileSync('public/assets/audio/words/manifest.json', 'utf8')).en;
  const miss = new Set<string>();
  for (const o of W5_L1_BATTLE_ORDERS) for (const w of [...(o.text.toLowerCase().match(/[a-z']+/g) || []), o.key, ...o.others]) if (!man[w]) miss.add(w);
  assert.deepEqual([...miss], []);
});
console.log(`${n} of ${n} passed`);
