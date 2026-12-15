// S-250 test (Claude's, not copied into the Studio). Run from the Studio root after S-246 to S-251:
//   node_modules/.bin/tsx tools/s250.test.mts
import assert from 'node:assert/strict';
const L: any = await import('../src/data/level1');
const B: any = await import('../src/data/battleOrders');
const S: any = await import('../src/lib/scoutReport');
const R: any = await import('../src/data/scoutReports');
let n = 0, pass = 0;
function ok(name: string, fn: () => void) { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message); } }
const lv = L.LEVELS['w5-l2'];
const snap = (wave: number, difficulty = 'normal', phase = 'between') => ({ phase, wave, difficulty, bonusActive: false });

ok('on every difficulty: scout before Waves 3, 5, 7 and a Battle Order before Waves 4 and 6', () => {
  for (const d of ['easy', 'normal', 'hard', 'expert']) {
    const or = B.newBattleOrderRun(), sr = S.newScoutRun();
    const seen: string[] = [];
    for (let w = 0; w < 7; w++) {
      const c = S.nextGapCard(lv, snap(w, d), or, sr);
      if (c) seen.push(`${c.kind}${c.beforeWave}`);
      assert.equal(S.nextGapCard(lv, snap(w, d), or, sr), null, 'only one card a gap');
    }
    assert.deepEqual(seen, ['scout3', 'order4', 'scout5', 'order6', 'scout7'], d);
  }
});
ok('no card during a wave or the bonus; a missed order comes before the next scout report', () => {
  const or = B.newBattleOrderRun(), sr = S.newScoutRun();
  assert.equal(S.nextGapCard(lv, snap(2, 'normal', 'wave'), or, sr), null);
  assert.equal(S.nextGapCard(lv, { ...snap(2), bonusActive: true }, or, sr), null);
  const first = S.nextGapCard(lv, snap(4), or, sr);
  const second = S.nextGapCard(lv, snap(4), or, sr);
  assert.equal(`${first.kind}${first.beforeWave} ${second.kind}${second.beforeWave}`, 'order4 scout5');
});
ok('World 4 and Cinder Gate never get a scout card', () => {
  for (const id of ['w4-l5', 'w5-l1']) {
    const or = B.newBattleOrderRun(), sr = S.newScoutRun();
    for (let w = 0; w < 9; w++) assert.notEqual(S.nextGapCard(L.LEVELS[id], snap(w), or, sr)?.kind, 'scout', id);
  }
});
ok('pay: reading is 2 words, a right answer 1, a miss less, Expert second try between', () => {
  const read = S.scoutReadPay(lv, true), first = S.scoutQuestionPay(lv, true, 'first');
  const second = S.scoutQuestionPay(lv, true, 'second'), miss = S.scoutQuestionPay(lv, true, 'miss');
  assert.ok(Math.abs(read - 2 * first) <= 1, `${read} ${first}`);
  assert.ok(first > second && second >= miss && miss > 0, `${first} ${second} ${miss}`);
  assert.ok(S.scoutReadPay(lv, false) <= read);
  console.log('     pay speak: read', read, 'first', first, 'second', second, 'miss', miss);
});
ok('every report splits into tappable words and offers its three choices', () => {
  for (const r of R.SCOUT_REPORTS['w5-l2']) {
    assert.equal(S.scoutTokens(r.text).map((t: any) => t.text).join(''), r.text);
    assert.deepEqual([...S.scoutChoices(r)].sort(), [r.answer, ...r.others].sort());
  }
});
console.log(`${pass} of ${n} passed`);
process.exit(pass === n ? 0 : 1);
