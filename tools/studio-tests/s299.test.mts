// S-299 test (Claude's, not copied into the Studio). Run from the Studio root:  node_modules/.bin/tsx <this file>
import assert from 'node:assert/strict';
import * as path from 'node:path';
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const here = process.cwd();
const S: any = await import(path.join(here, 'src/data/riftSeal.ts'));
let n = 0, pass = 0;
function ok(name: string, fn: () => void) { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message); } }
const seals = Object.values(S.RIFT_SEALS) as any[];
ok('three seals; every length has a set of 3 (short, normal) or 4 (long) checks, in reading order, no sentence twice', () => {
  assert.equal(seals.length, 3);
  for (const s of seals) for (const len of S.SEAL_LENGTHS) {
    const set = S.sealCheckSet(s, len);
    assert.equal(set.length, len === 'long' ? 4 : 3, s.id + len);
    for (let i = 1; i < set.length; i++) assert.ok(set[i].sentence > set[i - 1].sentence, s.id + len);
  }
});
ok('every check key is in its sentence and the wrong choices are not; three different choices', () => {
  for (const s of seals) for (const len of S.SEAL_LENGTHS) for (const c of S.sealCheckSet(s, len)) {
    const words = S.sealWords(S.sealSentences(s, len)[c.sentence]);
    assert.ok(words.includes(c.key), s.id + len + c.key);
    for (const o of c.others) assert.ok(!words.includes(o), s.id + len + o);
    assert.equal(new Set([c.key, ...c.others]).size, 3);
    assert.equal(S.sealCheckChoices(c).slice().sort().join(), [c.key, ...c.others].sort().join());
  }
});
ok('needed right: 1 of 1, 2 of 3, 3 of 4', () => {
  assert.equal(S.sealTapNeeded(1), 1); assert.equal(S.sealTapNeeded(2), 2); assert.equal(S.sealTapNeeded(3), 2); assert.equal(S.sealTapNeeded(4), 3);
});
ok('results: 2 of 3 full, 1 of 3 help, 3 of 4 full, 2 of 4 help, 0 help', () => {
  assert.equal(S.sealTapSetResult(2, 3), 'full'); assert.equal(S.sealTapSetResult(3, 3), 'full'); assert.equal(S.sealTapSetResult(1, 3), 'help');
  assert.equal(S.sealTapSetResult(3, 4), 'full'); assert.equal(S.sealTapSetResult(2, 4), 'help'); assert.equal(S.sealTapSetResult(0, 3), 'help');
});
ok('a blind guesser (every pick at random, 20000 reads) earns a full read about 26% of the time on 3 and 11% on 4', () => {
  let seed = 12345; const rnd = () => { seed = (seed * 1664525 + 1013904223) >>> 0; return seed / 2 ** 32; };
  for (const [total, want] of [[3, 0.259], [4, 0.111]] as const) {
    let full = 0; const N = 20000;
    for (let i = 0; i < N; i++) { let r = 0; for (let q = 0; q < total; q++) if (Math.floor(rnd() * 3) === 0) r++; if (S.sealTapSetResult(r, total) === 'full') full++; }
    assert.ok(Math.abs(full / N - want) < 0.015, total + ' ' + full / N);
  }
});
ok('the old single pick and the pay are unchanged', () => {
  assert.equal(S.sealTapResult(true), 'full'); assert.equal(S.sealTapResult(false), 'help'); assert.equal(typeof S.sealPay, 'function'); assert.equal(typeof S.pickSealCheck, 'function');
});
console.log(pass + ' of ' + n + ' passed'); process.exit(pass === n ? 0 : 1);
