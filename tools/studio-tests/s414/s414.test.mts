// S-414 test (Claude's, not copied into the Studio). Run from the Studio root:  node_modules/.bin/tsx <this file>
// Set BASE to a Studio folder without S-414 (dfa11ff) to also check that nothing but the checks changed.
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
import * as path from 'node:path';
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const at = (root: string) => import(path.join(path.resolve(root), 'src/data/riftSeal.ts'));
const S: any = await at('.');
let n = 0, pass = 0;
function ok(name: string, fn: () => void) { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message); } }
const sets: any[] = [];
for (const [lv, s] of Object.entries(S.RIFT_SEALS) as any) for (const len of S.SEAL_LENGTHS)
  sets.push({ at: `${lv} ${len}`, len, s, set: S.sealCheckSet(s, len), sen: S.sealSentences(s, len).map((x: string) => S.sealWords(x)) });
ok('3 questions on short and normal, 4 on long, each on a later sentence', () => { for (const x of sets) { assert.equal(x.set.length, x.len === 'long' ? 4 : 3, x.at);
  for (let i = 1; i < x.set.length; i++) assert.ok(x.set[i].sentence > x.set[i - 1].sentence, x.at); } });
ok('the answer shows once in its sentence, no wrong choice is in it, three different choices', () => { for (const x of sets) for (const c of x.set) {
  const w = x.sen[c.sentence]; assert.equal(w.filter((y: string) => y === c.key).length, 1, x.at + c.key);
  for (const o of c.others) assert.ok(!w.includes(o), x.at + o); assert.equal(new Set([c.key, ...c.others]).size, 3); } });
ok('the answer is never in the title, which stays on screen', () => { for (const x of sets) for (const c of x.set) assert.ok(!S.sealWords(x.s.title).includes(c.key), x.at + ' ' + c.key); });
ok('no earlier question shows a later answer', () => { for (const x of sets) x.set.forEach((c: any, i: number) => { for (let j = 0; j < i; j++) assert.ok(!x.sen[x.set[j].sentence].includes(c.key), x.at + ' ' + c.key); }); });
ok('"a" or "an" never rules out a choice', () => { const v = (w: string) => /^[aeiou]/.test(w); for (const x of sets) for (const c of x.set) {
  const w = x.sen[c.sentence], p = w[w.indexOf(c.key) - 1]; if (p === 'a' || p === 'an') for (const y of [c.key, ...c.others]) assert.equal(v(y), p === 'an', x.at + ' ' + y); } });
ok('every choice has a recorded clip', () => { const have = new Set(['words', 'words2'].flatMap((f) => Object.keys(JSON.parse(fs.readFileSync(`public/assets/audio/${f}/manifest.json`, 'utf8')).en)));
  assert.deepEqual([...new Set(sets.flatMap((x) => x.set.flatMap((c: any) => [c.key, ...c.others])))].filter((w: any) => !have.has(w)), []); });
if (process.env.BASE) { const B: any = await at(process.env.BASE);
  ok('against the Studio before S-414: same titles, same sentences; only checks differ', () => { const strip = (r: any) => JSON.stringify(Object.entries(r).map(([k, s]: any) => [k, { ...s, checks: 0 }]));
    assert.equal(strip(S.RIFT_SEALS), strip(B.RIFT_SEALS)); assert.equal(S.sealTapNeeded(3), 2); assert.equal(S.sealTapNeeded(4), 3); }); }
console.log(`${pass} of ${n} passed`); if (pass !== n) process.exit(1); process.exit(0);
