// S-404 test (Claude's, not copied into the Studio). Run from a Studio copy root with S-395, S-396 and S-404 in:
//   BASE=<pristine Studio ea4c66b root> IPA=<w7l3_list.py --mic OUT.json> node_modules/.bin/tsx <this file>
// The prefix mic rule. No real checker reply exists yet for a prefix word: the replies here are made up from each word's
// sounds, and the bases join and charge use saved robot voice replies.
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
import * as path from 'node:path';
const store: Record<string, string> = {};
(globalThis as any).localStorage = { getItem: (k: string) => store[k] ?? null, setItem: (k: string, v: string) => { store[k] = String(v); }, removeItem: (k: string) => { delete store[k]; } };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const here = process.cwd(), BASE = process.env.BASE!;
const imp = (r: string, f: string) => import(path.join(r, f)) as Promise<any>;
const L = await imp(here, 'src/data/level1.ts'), S = await imp(here, 'src/lib/speech.ts'), A = await imp(here, 'src/lib/audio.ts');
const E = await imp(here, 'src/data/ellSpanish.ts'), W = await imp(here, 'src/data/prefixWords.ts'), W2 = await imp(here, 'src/data/endingWords.ts'), T = await imp(here, 'src/lib/tapCheck.ts');
const LB = await imp(BASE, 'src/data/level1.ts'), AB = await imp(BASE, 'src/lib/audio.ts'), SB = await imp(BASE, 'src/lib/speech.ts'), TB = await imp(BASE, 'src/lib/tapCheck.ts');
let n = 0, pass = 0;
function ok(name: string, fn: () => void) { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message.slice(0, 700)); } }
const js = (a: any) => JSON.stringify(a, (_k, v) => (typeof v === 'function' ? String(v) : v));
const LOCK: any = { un: 'un', re: 're', pre: 'pre', dis: 'dis_mis', mis: 'dis_mis' };
const IPA = JSON.parse(fs.readFileSync(process.env.IPA!, 'utf8')) as Record<string, string[]>;
const REAL = Object.keys(IPA), ALL = Object.keys(W.PREFIX_WORDS);
const LEN: any = { un: 2, re: 2, pre: 3, dis: 3, mis: 3 };
type P = [string, number, string?];
const reply = (heard: string, acc: number, ph: P[]) => ({ status: 'Success', heard, word: { word: heard, accuracy: acc, error: 'None', phonemes: ph.map(([p, score, top]) => ({ p, score, best: [{ p: top || p, score: top ? 100 : score }] })) } });
const sc = (w: string, r: any, o: any = {}) => S.scoreAzureWord(r, w, false, { pattern: LOCK[W.PREFIX_WORDS[w].prefix], grace: false, spanishL1: false, profile: null, ...o });
const kind = (r: any) => r.outcome + ':' + r.diagnostic.kind;
const say = (w: string, f: (p: string, i: number, n: number, len: number) => P = (p) => [p, 88]) => IPA[w].map((p, i) => f(p, i, IPA[w].length, LEN[W.PREFIX_WORDS[w].prefix]));
const MODES = [{}, { grace: true }, { spanishL1: true }, { grace: true, spanishL1: true }];
const cutPre = (w: string, f: (p: string, k: number) => P) => say(w, (p, i, _n, len) => (i < len ? f(p, i) : [p, 88]));
ok('every base has its own rule, and it is that word\'s own row where an earlier level has the word', () => {
  for (const w of REAL) { const b = W.PREFIX_WORDS[w].base, r = W.PREFIX_BASE_RULES[b]; assert.ok(r, b);
    for (const id of LB.LEVEL_ORDER) { const e = L.LEVELS[id].realWords.find((x: any) => x.w === b); if (e) assert.deepEqual([r.pattern, r.vowelSound], [e.pattern || L.LEVELS[id].vowels[0], e.vowelSound], b + ' ' + id); } }
});
ok('all 64 words read clearly pass, in every mode, through the prefix rule', () => {
  const bad: string[] = []; for (const w of REAL) for (const m of MODES) { const r = sc(w, reply(w, 88, say(w)), m); if (r.outcome !== 'match' || !r.note.startsWith('prefix')) bad.push(w + ' ' + js(m) + r.note); } assert.deepEqual(bad, []);
});
ok('re- and pre- with a quick weak vowel pass; un- said "on", "um" or "ung" passes; Spanish mode takes "an", "ray-" and "pray-"', () => {
  const bad: string[] = []; const t = (w: string, i: number, top: string, m: any = {}) => { const r = sc(w, reply(w, 78, say(w, (p, k) => (k === i ? [p, 5, top] : [p, 88]))), m); if (r.outcome !== 'match') bad.push(`${w} ${top} ${r.note}`); };
  for (const w of REAL) { const p = W.PREFIX_WORDS[w].prefix;
    if (p === 're' || p === 'pre') { for (const v of ['ɪ', 'ə', 'ɛ', 'i']) t(w, LEN[p] - 1, v); t(w, LEN[p] - 1, 'eɪ', { spanishL1: true }); }
    if (p === 'un') { for (const v of ['ɑ', 'ɔ', 'ə']) t(w, 0, v); t(w, 1, 'm'); t(w, 1, 'ŋ'); t(w, 0, 'æ', { spanishL1: true }); }
    if (p === 'dis' || p === 'mis') { t(w, 1, 'i'); t(w, 2, 'z'); } if (p === 'dis') t(w, 0, 'ð'); }
  assert.deepEqual(bad, []);
});
ok('the prefix left off is kind "ending" with the base as the choice, for all 64, never a pass', () => {
  const bad: string[] = [];
  for (const w of REAL) for (const m of MODES) { const r = sc(w, reply(W.PREFIX_WORDS[w].base, 62, cutPre(w, (p) => [p, 3, 'h'])), m); const want = W.PREFIX_WORDS[w].base; if (kind(r) !== 'miss:ending' || r.diagnostic.heard !== want) bad.push(w + ' ' + kind(r) + ' ' + r.diagnostic.heard + ' ' + r.note); }
  assert.deepEqual(bad, []);
});
ok('a clearly different prefix is a plain miss (relock, mislike, displace, rye-start)', () => {
  const r1 = sc('unlock', reply('relock', 66, [['ʌ', 10, 'ɹ'], ['n', 12, 'i'], ...say('unlock').slice(2)] as P[])); assert.equal(kind(r1), 'miss:vowel_swap');
  const r2 = sc('dislike', reply('mislike', 70, [['d', 8, 'm'], ['ɪ', 90], ['s', 90], ...say('dislike').slice(3)] as P[])); assert.equal(kind(r2), 'miss:consonant'); assert.equal(r2.diagnostic.heard, 'm');
  assert.equal(kind(sc('misplace', reply('displace', 70, [['m', 8, 'd'], ['ɪ', 90], ['s', 90], ...say('misplace').slice(3)] as P[]))), 'miss:consonant');
  assert.equal(kind(sc('restart', reply('rystart', 70, [['ɹ', 90], ['i', 6, 'aɪ'], ...say('restart').slice(2)] as P[]))), 'miss:vowel_swap');
  assert.equal(kind(sc('restart', reply('unstart', 66, [['ɹ', 6, 'ʌ'], ['i', 6, 'n'], ...say('restart').slice(2)] as P[]))), 'miss:consonant');
});
ok('reset for preset is a Sound check with reset as the choice', () => {
  const r = sc('preset', reply('reset', 74, [['p', 6, 'ɹ'], ['ɹ', 90], ['i', 90], ...say('preset').slice(3)] as P[])); assert.equal(kind(r), 'miss:ending'); assert.equal(r.diagnostic.heard, 're-');
  const c = T.decidePrefixCheck('preset', W.PREFIX_WORDS.preset, 're-', ['reset'], ['reset', 'prepaid']); assert.equal(c.partner, 'reset'); assert.deepEqual(T.tapCheckChoices(c, ['reset', 'prepaid'], () => true), ['preset', 'reset']);
  assert.equal(T.decidePrefixCheck('prejudge', W.PREFIX_WORDS.prejudge, 're-', [], ['misjudge', 'x']).partner, 'judge');
});
ok('a wrong base stays a miss with a clear prefix (unluck, rebill, prepad, mistack)', () => {
  const t = (w: string, i: number, top: string) => { const r = sc(w, reply('x', 66, say(w, (p, k) => (k === i ? [p, 6, top] : [p, 88])))); assert.equal(r.outcome, 'miss', w + ' ' + r.note); assert.notEqual(r.diagnostic.kind, 'ending', w); };
  t('unlock', 3, 'eɪ'); t('prepaid', 4, 'æ'); t('mistake', 4, 'æ'); t('unsafe', 3, 'æ'); t('rewrite', 3, 'ɪ');
  for (const w of REAL) assert.equal(sc(w, reply('x', 14, say(w, (p) => [p, 6, 'z']))).outcome, 'miss', w);
  for (const w of REAL) assert.notEqual(sc(w, reply(W.PREFIX_WORDS[w].prefix, 34, say(w, (p, i, _n, len) => (i >= len ? [p, 3, 'k'] : [p, 88])))).outcome, 'match', w);
});
ok('unfinished with a soft last t opens the Sound check with the word\'s own three choices, or passes; misspell with one s passes', () => {
  const r = sc('unfinished', reply('unfinish', 74, say('unfinished', (p, i, n) => (i === n - 1 ? [p, 3, 'ʃ'] : [p, 88])))); assert.equal(kind(r), 'miss:ending', r.note); assert.equal(r.diagnostic.heard, '');
  const c = T.decidePrefixCheck('unfinished', W.PREFIX_WORDS.unfinished, '', [], ['finished', 'unlimited']); assert.deepEqual(T.tapCheckChoices(c, ['finished', 'unlimited'], (w: string) => Boolean(w)), ['unfinished', 'finished', 'unlimited']);
  for (const ph of [['m', 'ɪ', 's', 'p', 'ɛ', 'l'], ['m', 'ɪ', 's', 's', 'p', 'ɛ', 'l']]) assert.equal(kind(sc('misspell', reply('misspell', 88, ph.map((p) => [p, 88] as P)))), 'match:pass');
});
ok('Sound check choices: the word and its base; the browser writing another prefix is a plain miss', () => {
  for (const w of REAL) { const i = W.PREFIX_WORDS[w], c = T.decidePrefixCheck(w, i, i.base, [i.base], []); assert.deepEqual([c.partner, c.reason], [i.base, 'ending']); assert.deepEqual(T.tapCheckChoices(c, ['a', 'b'], () => true), [w, i.base]); }
  assert.equal(T.decidePrefixCheck('unlock', W.PREFIX_WORDS.unlock, 'lock', ['relock'], []), null); assert.equal(T.decidePrefixCheck('dislike', W.PREFIX_WORDS.dislike, 'like', ['i unlike it'], []), null);
});
ok('a word the checker splits another way falls back to the part check, never a crash', () => {
  for (const w of REAL) { for (const cut of [1, 2, 3]) for (const m of MODES) assert.ok(['match', 'miss', 'nothing'].includes(sc(w, reply(w, 60, say(w).slice(cut)), m).outcome), w); assert.ok(sc(w, reply(w, 60, [['z', 80], ...say(w)] as P[])).note.includes('parts'), w); }
});
// Saved robot replies of two base words, with a clear, a missing and a swapped prefix put in front.
const dir = path.join(process.env.REPO || '/home/user/rift-runners', 'tools/robot-voice-test/2026-12-23');
ok('saved robot replies of join and charge behind a prefix: the base is judged as in its own level', () => {
  const seen = new Set<string>(); let c = 0;
  for (const l of fs.readFileSync(path.join(dir, 'replies-all-worlds.jsonl'), 'utf8').trim().split('\n')) { const r = JSON.parse(l); if (!['join', 'charge'].includes(r.target) || seen.has(r.file) || !r.json?.word) continue; seen.add(r.file);
    const w = 're' + r.target, own = S.scoreAzureWord(r.json, r.target, false, { pattern: r.pattern, vowelSound: r.vowelSound || undefined, spanishL1: false, grace: false, profile: null });
    const mk = (a: number, top?: [string, string]) => ({ ...r.json, heard: 're' + (r.json.heard || ''), word: { ...r.json.word, phonemes: [{ p: 'ɹ', score: a, best: [{ p: top?.[0] || 'ɹ', score: 95 }] }, { p: 'i', score: a, best: [{ p: top?.[1] || 'i', score: 95 }] }, ...r.json.word.phonemes] } });
    assert.equal(sc(w, mk(90)).outcome, own.outcome, r.said + ' ' + r.voice); if (own.outcome === 'match') { assert.equal(kind(sc(w, mk(4, ['h', 'h']))), 'miss:ending'); assert.equal(sc(w, mk(4, ['ʌ', 'n'])).outcome, 'miss'); } c++; }
  assert.ok(c >= 25, String(c)); console.log('     ' + c + ' replies');
});
ok('every older word scores as before S-404, clear, half and poor', () => {
  let c = 0; for (const id of LB.LEVEL_ORDER) for (const e of L.LEVELS[id].realWords) for (const [a, b] of [[90, 90], [45, 60], [10, 20]]) { const r = reply(e.w, a, [['p', b], ['æ', a], ['k', b], ['ə', a], ['n', b]]), o = { pattern: e.pattern || L.LEVELS[id].vowels[0], vowelSound: e.vowelSound, grace: false, spanishL1: false, profile: null }; assert.equal(js(S.scoreAzureWord(r, e.w, false, o)), js(SB.scoreAzureWord(r, e.w, false, o)), e.w); c++; }
  console.log('     ' + c + ' cases');
});
console.log(`${pass} of ${n} passed`); process.exit(pass === n ? 0 : 1);
