// S-146 test. Run from the repo root: node_modules/.bin/tsx tools/battle-orders.test.ts
import assert from 'node:assert/strict';
import { LEVELS, DIFFICULTY_ORDER, FORGE_CONFIG } from '../src/data/level1';
import {
  W3_BATTLE_ORDERS, BATTLE_ORDER_BANKS, battleOrderDue, battleOrderPay, battleOrderAllowsSecondTry, pickBattleOrder,
  battleOrderTokens, battleOrderChoices, newBattleOrderRun, nextBattleOrder, readingPayScale,
} from '../src/data/battleOrders';
import { getReadingExtrasRule, getGapExtra } from '../src/balance/readingExtras';
import * as fs from 'node:fs';

let n = 0;
function ok(name: string, fn: () => void) { fn(); n++; console.log('PASS ' + name); }
function rng(seed: number) { let s = seed >>> 0; return () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; }
const L5 = LEVELS['w3-l5'], L6 = LEVELS['w3-l6'];

ok('48 orders, unique ids, the text matches docs/W3-ORDERS-AND-SEAL.md section 1 in order', () => {
  assert.equal(W3_BATTLE_ORDERS.length, 48);
  assert.equal(new Set(W3_BATTLE_ORDERS.map((o) => o.id)).size, 48);
  const doc = process.env.ORDERS_DOC;
  if (doc) {
    const blk = fs.readFileSync(doc, 'utf8').split('<!-- check: w3-l5 W3-L5 orders 3-8 words -->')[1].split('<!-- end check -->')[0];
    const lines = blk.split('\n').map((l) => l.trim()).filter((l) => /^\d+\. /.test(l)).map((l) => l.replace(/^\d+\. /, ''));
    assert.deepEqual(W3_BATTLE_ORDERS.map((o) => o.text), lines);
  }
});
ok('each check: key is in the order, the others are not, every choice word is a word of the bank', () => {
  const bank = new Set(W3_BATTLE_ORDERS.flatMap((o) => o.text.toLowerCase().match(/[a-z]+/g)!));
  for (const o of W3_BATTLE_ORDERS) {
    const ws = o.text.toLowerCase().match(/[a-z]+/g)!;
    assert.ok(ws.includes(o.key), o.id);
    for (const x of o.others) { assert.ok(!ws.includes(x), o.id + ' ' + x); assert.ok(bank.has(x), x); }
    assert.equal(new Set([o.key, ...o.others]).size, 3);
  }
});
ok('banks: W3-L5 and W3-L6 only', () => {
  assert.deepEqual(Object.keys(BATTLE_ORDER_BANKS).sort(), ['w3-l5', 'w3-l6']);
  assert.equal(pickBattleOrder(LEVELS['w3-l4'], []), null);
});
ok('due gaps equal the Lab rule for every level and difficulty (and only order levels get any)', () => {
  for (const id of Object.keys(LEVELS)) for (const d of DIFFICULTY_ORDER) {
    const lv: any = LEVELS[id];
    const rule = getReadingExtrasRule(lv);
    const waves = Math.max((lv.wavesByDifficulty?.[d] ?? lv.waves).length, lv.minWaves);
    for (let w = 0; w <= waves + 3; w++) {
      const lab = rule ? getGapExtra(rule, w, waves) === 'order' : false;
      assert.equal(battleOrderDue(lv, d as any, w), lab && !!BATTLE_ORDER_BANKS[id as 'w3-l5'], `${id} ${d} ${w}`);
    }
  }
  const due = (lv: any) => [1, 2, 3, 4, 5, 6, 7, 8, 9].filter((w) => battleOrderDue(lv, 'normal', w));
  console.log('   W3-L5 order gaps:', due(L5), 'minWaves', L5.minWaves, 'waves', L5.waves.length, '| W3-L6:', due(L6));
  assert.equal(due(L5).length, 3); assert.equal(due(L6).length, 3);
  assert.equal(battleOrderDue(L5, 'normal', due(L5)[0], true), false, 'never in a Bonus Surge');
});
ok('pay: World 3 27 / 18 / 9 / 5 (the Lab table)', () => {
  assert.equal(battleOrderPay(L5, true, 'first'), 27);
  assert.equal(battleOrderPay(L5, false, 'first'), 18);
  assert.equal(battleOrderPay(L5, true, 'second'), 9);
  assert.equal(battleOrderPay(L5, false, 'miss'), 5);
  assert.equal(battleOrderPay(L5, true, 'miss'), 5);
  assert.equal(readingPayScale(L5), 1);
  // World 4 table (31 / 21 / 10 / 6) with a stand-in world id
  const w4: any = { ...L5, worldId: 'w4' };
  assert.deepEqual([battleOrderPay(w4, true, 'first'), battleOrderPay(w4, false, 'first'), battleOrderPay(w4, true, 'second'), battleOrderPay(w4, true, 'miss')], [31, 21, 10, 6]);
  assert.equal(FORGE_CONFIG.speak, 18);
});
ok('second try only on Expert', () => {
  assert.equal(battleOrderAllowsSecondTry('expert'), true);
  for (const d of ['easy', 'normal', 'hard'] as const) assert.equal(battleOrderAllowsSecondTry(d), false);
});
ok('tokens: words tappable, punctuation not, exactly one hidden word (the first match)', () => {
  for (const o of W3_BATTLE_ORDERS) {
    const t = battleOrderTokens(o);
    assert.equal(t.map((x) => x.text).join(''), o.text);
    assert.equal(t.filter((x) => x.hidden).length, 1, o.id);
    assert.equal(t.find((x) => x.hidden)!.word, o.key);
    for (const x of t) if (x.word === null) assert.ok(!/[A-Za-z]/.test(x.text));
  }
  const t = battleOrderTokens(W3_BATTLE_ORDERS[2]); // Lock the gate. Lock it twice.
  assert.deepEqual(t.filter((x) => x.word).map((x) => x.word), ['lock', 'the', 'gate', 'lock', 'it', 'twice']);
});
ok('choices: the key and both others, shuffled', () => {
  const r = rng(7); const firsts = new Set<string>();
  for (let i = 0; i < 60; i++) { const c = battleOrderChoices(W3_BATTLE_ORDERS[0], r); assert.deepEqual([...c].sort(), ['bridge', 'ledge', 'ridge']); firsts.add(c[0]); }
  assert.equal(firsts.size, 3);
});
ok('pick: no repeat until the bank runs out, then starts over', () => {
  const r = rng(3); const shown: string[] = [];
  for (let i = 0; i < 48; i++) { const o = pickBattleOrder(L5, shown, r)!; assert.ok(!shown.includes(o.id)); shown.push(o.id); }
  assert.ok(pickBattleOrder(L5, shown, r));
});
ok('run: orders show only in calm moments, once per gap, 3 a battle, missed gaps catch up', () => {
  const run = newBattleOrderRun(); const r = rng(11);
  const gaps = [1, 2, 3, 4, 5, 6, 7, 8, 9].filter((w) => battleOrderDue(L5, 'normal', w));
  const got: number[] = [];
  const snap = (phase: string, wave: number) => ({ phase, wave, difficulty: 'normal' as const, bonusActive: false });
  assert.equal(nextBattleOrder(L5, snap('build', 0), run, r), null);
  for (let w = 1; w <= 9; w++) {
    assert.equal(nextBattleOrder(L5, snap('wave', w), run, r), null, 'never during a wave');
    const a = nextBattleOrder(L5, snap('between', w), run, r);
    if (a) got.push(a.beforeWave);
    assert.equal(nextBattleOrder(L5, snap('between', w), run, r), null, 'same gap never twice');
  }
  assert.deepEqual(got, gaps);
  assert.equal(new Set(run.shownIds).size, 3);
  // a gap missed because the next wave started at once shows at the next calm moment
  const run2 = newBattleOrderRun();
  const a = nextBattleOrder(L5, snap('between', gaps[0]), run2, r)!; // gap before gaps[0]+1? no: due wave is gaps[0]
  assert.equal(a.beforeWave, gaps[0]);
  const late = nextBattleOrder(L5, snap('between', gaps[1] + 1), run2, r)!; // skipped the calm moment before gaps[1]
  assert.equal(late.beforeWave, gaps[1]);
  // Bonus Surge and victory: nothing
  assert.equal(nextBattleOrder(L5, { ...snap('between', 9), bonusActive: true }, newBattleOrderRun(), r), null);
  assert.equal(nextBattleOrder(L5, snap('victory', 7), newBattleOrderRun(), r), null);
  // levels with no bank: nothing
  assert.equal(nextBattleOrder(LEVELS['w3-l4'], snap('between', 4), newBattleOrderRun(), r), null);
});
console.log(`${n} checks passed`);
