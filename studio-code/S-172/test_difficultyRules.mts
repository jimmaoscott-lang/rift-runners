// S-172 unit checks (Claude's, not copied into the Studio). Copy to the Studio root, then:
//   node_modules/.bin/tsx test_difficultyRules.mts
import assert from 'node:assert/strict';
import * as R from './src/lib/difficultyRules.ts';
let n = 0; const ok = (name: string, f: () => void) => { f(); n++; console.log('PASS', name); };
const none = {};
ok('Expert is locked on a fresh device; Easy, Normal, Hard open', () => {
  for (const d of ['easy', 'normal', 'hard'] as const) assert.equal(R.isDifficultyOpen(d, none, 'w1-l1', false), true);
  assert.equal(R.isDifficultyOpen('expert', none, 'w1-l1', false), false);
  assert.equal(R.isExpertOpen(undefined, 'w1-l1', false), false);
});
ok('a Hard win opens Expert on that level only', () => {
  const s = { 'w1-l1': { hard: 1 } };
  assert.equal(R.isExpertOpen(s, 'w1-l1', false), true);
  assert.equal(R.isExpertOpen(s, 'w1-l2', false), false);
});
ok('Normal or Easy wins do not open Expert; an older Expert win keeps it open', () => {
  assert.equal(R.isExpertOpen({ x: { easy: 3, normal: 3 } }, 'x', false), false);
  assert.equal(R.isExpertOpen({ x: { expert: 2 } }, 'x', false), true);
  assert.equal(R.isExpertOpen({ x: { hard: 0 } }, 'x', false), false);
});
ok('Teacher Mode opens Expert everywhere', () => assert.equal(R.isExpertOpen(none, 'w4-l2', true), true));
ok('a battle starts on Hard where Expert is locked, otherwise on the chosen difficulty', () => {
  assert.equal(R.difficultyForLevel('expert', none, 'x', false), 'hard');
  assert.equal(R.difficultyForLevel('expert', { x: { hard: 2 } }, 'x', false), 'expert');
  assert.equal(R.difficultyForLevel('expert', none, 'x', true), 'expert');
  for (const d of ['easy', 'normal', 'hard'] as const) assert.equal(R.difficultyForLevel(d, none, 'x', false), d);
  assert.equal(R.difficultyForLevel(undefined, none, 'x', false), 'normal');
  assert.equal(R.difficultyForLevel('bogus' as any, none, 'x', false), 'normal');
});
ok('in a battle a change can go down, never up', () => {
  assert.equal(R.battleDifficultyChange('easy', 'expert'), 'easy');
  assert.equal(R.battleDifficultyChange('hard', 'expert'), 'hard');
  assert.equal(R.battleDifficultyChange('hard', 'normal'), 'normal');
  assert.equal(R.battleDifficultyChange('expert', 'easy'), 'easy');
  assert.equal(R.battleDifficultyChange('normal', 'normal'), 'normal');
});
ok('the battle button steps down one and stops at Easy', () => {
  assert.equal(R.stepDownDifficulty('expert'), 'hard');
  assert.equal(R.stepDownDifficulty('hard'), 'normal');
  assert.equal(R.stepDownDifficulty('normal'), 'easy');
  assert.equal(R.stepDownDifficulty('easy'), null);
});
ok('student text', () => {
  assert.equal(R.loweredToast('Normal', 'Standard.'), 'Difficulty: Normal. Standard. In a battle, difficulty can only go down.');
  assert.equal(R.DIFFICULTY_TEXT.expertLocked, 'Win this level on Hard to open Expert.');
  for (const t of Object.values(R.DIFFICULTY_TEXT)) assert.ok(!/—/.test(t));
});
console.log(n, 'of 8 passed');
