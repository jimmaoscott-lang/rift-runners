// S-425 test (Claude's, not copied into the Studio). Run from a Studio copy root with S-425:
//   BASE=<the Studio before S-425> IPA=<w7l4_list.py --mic OUT.json> REPLIES="a.jsonl b.jsonl" node_modules/.bin/tsx <this file>
// The loud vowel of a Shifting Sands word read as another vowel is a miss or a Sound check; no right reading changes.
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
import * as path from 'node:path';
const store: Record<string, string> = {};
(globalThis as any).localStorage = { getItem: (k: string) => store[k] ?? null, setItem: (k: string, v: string) => { store[k] = String(v); }, removeItem: (k: string) => { delete store[k]; } };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const here = process.cwd(), BASE = process.env.BASE!;
const imp = (r: string, f: string) => import(path.join(r, f)) as Promise<any>;
const L = await imp(here, 'src/data/level1.ts'), S = await imp(here, 'src/lib/speech.ts'), P = await imp(here, 'src/data/partWords.ts'), S0 = await imp(BASE, 'src/lib/speech.ts');
const IPA: Record<string, string[]> = JSON.parse(fs.readFileSync(process.env.IPA!, 'utf8'));
const rows = process.env.REPLIES!.split(/\s+/).filter(Boolean).flatMap((f) => fs.readFileSync(f, 'utf8').trim().split('\n').map((l) => JSON.parse(l))).filter((r) => r.json?.word);
let n = 0; const t = (name: string, f: () => void) => { f(); n++; console.log('PASS ' + name); };
const MODES = [{}, { grace: true }, { spanishL1: true }];
const sc = (M: any, r: any, m: any = {}, json = r.json) => M.scoreAzureWord(json, r.target, r.kind === 'rune', { pattern: r.pattern, profile: null, grace: false, spanishL1: false, ...m });
const call = (v: any) => (v.outcome === 'match' ? (v.diagnostic?.doubt ? 'check' : 'pass') : v.outcome === 'miss' ? (v.diagnostic?.kind === 'ending' ? 'check' : 'miss') : 'check');
const VOW = ['æ', 'ɑ', 'ɔ', 'ʌ', 'ɛ', 'ɪ', 'i', 'u', 'ʊ', 'eɪ', 'aɪ', 'oʊ', 'aʊ', 'ɔɪ', 'ju'];

t('the table: every word is a Shifting Sands word, the spot is its loud vowel, never a weak vowel or a vowel with r', () => {
  const words = new Set(L.LEVELS['w7-l4'].realWords.map((w: any) => String(w.w).toLowerCase()));
  assert.equal(Object.keys(P.PART_LOUD_VOWEL).length, 55);
  for (const [w, [at, count]] of Object.entries<any>(P.PART_LOUD_VOWEL)) { assert.ok(words.has(w), w); assert.equal(IPA[w].length, count, w); assert.ok(VOW.includes(IPA[w][at]), w + ' ' + IPA[w][at]); }
});
// a saved right reading of construction, with the loud vowel's score and first guess set by hand
const good = rows.find((r) => r.target === 'construction' && r.ok === 1 && sc(S0, r).outcome === 'match' && !sc(S0, r).diagnostic.doubt)!;
const withVowel = (score: number, top: string, topScore = 100) => { const j = JSON.parse(JSON.stringify(good.json)); const q = j.word.phonemes[6]; assert.equal(q.p, 'ʌ'); q.score = score; q.best = [{ p: top, score: topScore }, { p: 'ʌ', score: Math.min(score, 60) }]; return j; };
t('constriction for construction: under 50 is a miss that names tile 2; 50 to 84 passes with a Sound check; 85 or more passes', () => {
  for (const m of MODES) {
    const a = sc(S, good, m, withVowel(38, 'ɪ')); assert.equal(a.outcome, 'miss'); assert.equal(a.diagnostic.kind, 'vowel_swap'); assert.deepEqual(a.diagnostic.firstPart, { tile: 1 });
    const b = sc(S, good, m, withVowel(60, 'ɪ')); assert.equal(b.outcome, 'match'); assert.ok(b.diagnostic.doubt);
    const c = sc(S, good, m, withVowel(90, 'ɪ')); assert.equal(c.outcome, 'match'); assert.ok(!c.diagnostic.doubt);
  }
});
t('left alone: a near vowel (uh), a first guess under 95, the same vowel, a consonant as the first guess', () => {
  for (const j of [withVowel(38, 'ə'), withVowel(38, 'ɪ', 90), withVowel(38, 'ʌ'), withVowel(38, 'k')]) assert.equal(JSON.stringify(sc(S, good, {}, j)), JSON.stringify(sc(S0, good, {}, j)));
});
t('the Spanish voice fit keeps its near vowels: a for u is left alone there', () => {
  const r = rows.find((x) => x.target === 'expansion' && x.ok === 1 && sc(S0, x, { spanishL1: true }).outcome === 'match')!; const j = JSON.parse(JSON.stringify(r.json)); const q = j.word.phonemes[4]; q.score = 30; q.best = [{ p: 'ʌ', score: 100 }];
  assert.equal(JSON.stringify(sc(S, r, { spanishL1: true }, j)), JSON.stringify(sc(S0, r, { spanishL1: true }, j))); assert.equal(sc(S, r, {}, j).outcome, 'miss');
});
t('a root word: a slip in the root itself opens the root card (no tile named)', () => {
  const r = rows.find((x) => x.target === 'distract' && x.said === 'destruct' && x.voice === 'libri12')!; // a saved reading: the a scored 32, first guess u at 100
  assert.equal(sc(S0, r).outcome, 'match'); const a = sc(S, r); assert.equal(a.outcome, 'miss'); assert.equal(a.diagnostic.kind, 'vowel_swap'); assert.equal(a.diagnostic.firstPart, undefined);
});
t('saved robot voice answers: every right reading is the same as before; no wrong reading moves toward a pass', () => {
  const rank: any = { pass: 0, check: 1, miss: 2 }; let right = 0, wrong = 0, caught = 0, checks = 0, pb = 0, pa = 0;
  for (const m of MODES) for (const r of rows) { const a = sc(S0, r, m), b = sc(S, r, m);
    if (r.ok !== 0) { right++; assert.equal(JSON.stringify(a), JSON.stringify(b), r.target + ' ' + r.voice); continue; }
    wrong++; assert.ok(rank[call(b)] >= rank[call(a)], r.target + ' ' + r.said); if (!Object.keys(m).length) { pb += call(a) === 'pass' ? 1 : 0; pa += call(b) === 'pass' ? 1 : 0; if (call(a) === 'pass' && call(b) === 'miss') caught++; if (call(a) === 'pass' && call(b) === 'check') checks++; } }
  console.log(`     ${right} right lines the same; wrong readings that pass: ${pb} before, ${pa} after (${caught} now a miss, ${checks} now a Sound check)`);
  assert.ok(pa < pb);
});
console.log(`${n} of 6`);
