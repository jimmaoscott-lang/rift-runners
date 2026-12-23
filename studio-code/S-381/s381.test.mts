// S-381 test (Claude's, not copied into the Studio). Run from a Studio copy root:
//   BASE=<pristine Studio 0c465c4 root> FIX=<tools/studio-tests/mic-fixtures> node_modules/.bin/tsx <this file>
// Rune Hall reading code: tiles, seven rule cards, the mic on -er -est -ly -ful -less -ness -ment, the ending Sound check.
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
import * as path from 'node:path';
const store: Record<string, string> = {};
(globalThis as any).localStorage = { getItem: (k: string) => store[k] ?? null, setItem: (k: string, v: string) => { store[k] = String(v); }, removeItem: (k: string) => { delete store[k]; } };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const here = process.cwd(), BASE = process.env.BASE!;
const imp = (r: string, f: string) => import(path.join(r, f)) as Promise<any>;
const L = await imp(here, 'src/data/level1.ts'), S = await imp(here, 'src/lib/speech.ts'), A = await imp(here, 'src/lib/audio.ts');
const E = await imp(here, 'src/data/ellSpanish.ts'), W = await imp(here, 'src/data/endingWords.ts'), T = await imp(here, 'src/lib/tapCheck.ts');
const LB = await imp(BASE, 'src/data/level1.ts'), AB = await imp(BASE, 'src/lib/audio.ts'), SB = await imp(BASE, 'src/lib/speech.ts'), WB = await imp(BASE, 'src/data/endingWords.ts'), TB = await imp(BASE, 'src/lib/tapCheck.ts');
let n = 0, pass = 0;
function ok(name: string, fn: () => void) { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message.slice(0, 500)); } }
const js = (a: any) => JSON.stringify(a, (_k, v) => (typeof v === 'function' ? String(v) : v));
const NEW = Object.keys(W.ENDING_WORDS).filter((k) => !WB.ENDING_WORDS[k]);
const LOCK: any = { er: 'er_est', est: 'er_est', ly: 'ly', ful: 'ful_less', less: 'ful_less', ness: 'ness_ment', ment: 'ness_ment' };
const keys = (tiles: string[], pattern: string) => tiles.map((_, i) => A.tileSoundKey(tiles, i, { pattern, targetTileIdx: 1 }));

ok('tiles: 76 new words; the base tile plays the base, the ending tile its beat', () => {
  assert.equal(NEW.length, 76);
  assert.deepEqual(keys(['happi', 'ness'], 'ness_ment'), ['base:happy', 'syl:ness']); assert.deepEqual(keys(['bigg', 'er'], 'er_est'), ['base:big', 'syl:er']);
  assert.deepEqual(keys(['saf', 'er'], 'drop_e_er'), ['base:safe', 'syl:er']); assert.deepEqual(keys(['quick', 'ly'], 'ly'), ['base:quick', 'syl:ly']);
  assert.deepEqual(keys(['care', 'less'], 'ful_less'), ['base:care', 'syl:less']); assert.deepEqual(keys(['pay', 'ment'], 'ness_ment'), ['base:pay', 'syl:ment']);
  assert.equal(js(Object.fromEntries(Object.keys(WB.ENDING_WORDS).map((k) => [k, W.ENDING_WORDS[k]]))), js(WB.ENDING_WORDS));
});
const CARDS = ['er_est', 'ly', 'ful_less', 'ness_ment', 'dbl_er', 'drop_e_er', 'y_to_i'];
ok('seven rule cards with Spanish tips, four lock colours; Vault Gate cards unchanged', () => {
  const hud = fs.readFileSync('src/components/BattleHUD.tsx', 'utf8');
  for (const k of CARDS) { assert.equal(L.getPatternRule(k).ruleAudioId, `rule.${k}.v1`); assert.ok(E.getSpanishRuleTip(k)?.tipEs && E.getSpanishRuleTip(k)?.bridgeEs, k); assert.ok(A.isSyllablePattern(k) && W.isEndingPattern(k) && !A.isMultiPartPattern(k), k); }
  for (const k of CARDS.slice(0, 4)) assert.ok(hud.includes(`  ${k}: LOCK_STYLE_PALETTE[`), k);
  assert.deepEqual(Object.keys(L.PATTERN_RULES).filter((k) => !(k in LB.PATTERN_RULES)), CARDS);
  for (const k in LB.PATTERN_RULES) assert.equal(js(L.PATTERN_RULES[k]), js(LB.PATTERN_RULES[k]), k);
});
ok('every built level: words, tile sounds and speech keys unchanged', () => {
  let words = 0;
  for (const id of LB.LEVEL_ORDER) { const a = { ...L.LEVELS[id] }, b = { ...LB.LEVELS[id] }; if (id === 'w7-l1') { delete a.nextLevelId; delete b.nextLevelId; } assert.equal(js(a), js(b), id);
    for (const e of [...a.realWords, ...a.runes]) { words++; const o = { pattern: e.pattern || a.vowels[0], vowelSound: e.vowelSound, targetTileIdx: e.targetTileIdx }, t = e.tiles || e.w.split('');
      assert.deepEqual(t.map((_: string, i: number) => A.tileSoundKey(t, i, o)), t.map((_: string, i: number) => AB.tileSoundKey(t, i, o)), e.w); assert.deepEqual(S.inferWordPatterns(e.w, e.pattern), SB.inferWordPatterns(e.w, e.pattern), e.w); } }
  console.log('     ' + words + ' words');
});
// --- the mic. A word's sounds, from its IPA in the list (tools/studio-tests/w7l2_list.py --mic OUT.json).
const IPA = JSON.parse(fs.readFileSync(process.env.IPA!, 'utf8')) as Record<string, string[]>;
const LEN: any = { er: 1, est: 3, ly: 2, ful: 3, less: 3, ness: 3, ment: 4 };
type P = [string, number, string?];
const reply = (heard: string, acc: number, ph: P[]) => ({ status: 'Success', heard, word: { word: heard, accuracy: acc, error: 'None', phonemes: ph.map(([p, score, top]) => ({ p, score, best: [{ p: top || p, score: top ? 100 : score }] })) } });
const sc = (w: string, r: any, o: any = {}) => S.scoreAzureWord(r, w, false, { pattern: LOCK[W.ENDING_WORDS[w].end], grace: false, spanishL1: false, profile: null, ...o });
const kind = (r: any) => r.outcome + ':' + r.diagnostic.kind;
const REAL = NEW.filter((w) => W.ENDING_WORDS[w].basePattern);
const say = (w: string, f: (p: string, i: number, n: number, len: number) => P = (p) => [p, 88]) => IPA[w].map((p, i) => f(p, i, IPA[w].length, LEN[W.ENDING_WORDS[w].end]));
ok('mic: all 64 words read clearly pass', () => {
  const bad = REAL.map((w) => [w, sc(w, reply(w, 88, say(w)))] as any).filter(([, r]) => r.outcome !== 'match').map(([w, r]) => w + ' ' + r.note); assert.equal(REAL.length, 64); assert.deepEqual(bad, []);
});
ok('mic: any weak vowel in the ending passes (scored 5, heard as another weak vowel)', () => {
  const bad: string[] = [];
  for (const w of REAL) for (const other of ['ɪ', 'ə', 'ɛ', 'ʊ']) { const r = sc(w, reply(w, 80, say(w, (p, i, n, len) => (len >= 3 && i === n - len + (W.ENDING_WORDS[w].end === 'est' ? 0 : 1) ? [p, 5, other] : [p, 88])))); if (r.outcome !== 'match') bad.push(w + ' ' + other + ' ' + r.note); }
  assert.deepEqual(bad, []);
});
ok('mic: a soft last t (-est, -ment), a soft last l (-ful), the t or d dropped before a consonant all pass', () => {
  for (const w of REAL.filter((x) => /(est|ment|ful)$/.test(x))) assert.equal(kind(sc(w, reply(w, 78, say(w, (p, i, n) => (i === n - 1 ? [p, 3, 's'] : [p, 88]))))), 'match:pass', w);
  for (const w of ['exactly', 'directly', 'instantly', 'perfectly', 'kindness', 'endless', 'respectful', 'thankful']) { const at = IPA[w].length - LEN[W.ENDING_WORDS[w].end] - 1; const r = sc(w, reply(w, 78, say(w, (p, i) => (i === at && w !== 'thankful' ? [p, 3, 'k'] : [p, 88])))); assert.equal(kind(r), 'match:pass', w + ' ' + r.note); }
});
ok('mic: the base alone is kind "ending" for all 64, never a pass', () => {
  const bad: string[] = [];
  for (const w of REAL) { const r = sc(w, reply(W.ENDING_WORDS[w].base, 62, say(w, (p, i, n, len) => (i >= n - len ? [p, 3, 'k'] : [p, 88])))); if (kind(r) !== 'miss:ending') bad.push(w + ' ' + kind(r) + ' ' + r.note); }
  assert.deepEqual(bad, []);
  // "fast" for fastest: the s and t of the ending sound clear, the beat before them does not.
  assert.equal(kind(sc('biggest', reply('big', 60, [['b', 90], ['ɪ', 88], ['g', 86], ['ə', 3, 'k'], ['s', 5, 'k'], ['t', 80]]))), 'miss:ending');
  assert.equal(kind(sc('longest', reply('long', 60, [['l', 90], ['ɔ', 88], ['ŋ', 86], ['g', 80], ['ə', 3, 's'], ['s', 70], ['t', 80]]))), 'miss:ending');
});
ok('mic: another ending is never a pass (darkest for darkness, helpful for helpless, quicker for quickly, darker for darkest)', () => {
  assert.equal(kind(sc('darkness', reply('darkest', 66, [...say('darkness').slice(0, 3), ['n', 5, 'k'], ['ə', 80], ['s', 90]] as P[]))), 'miss:ending');
  assert.equal(kind(sc('helpless', reply('helpful', 66, [...say('helpless').slice(0, 4), ['l', 6, 'f'], ['ə', 80], ['s', 4, 'l']] as P[]))), 'miss:ending');
  assert.equal(kind(sc('quickly', reply('quicker', 66, [...say('quickly').slice(0, 4), ['l', 5, 'ɚ'], ['i', 5, 'ɚ']] as P[]))), 'miss:ending');
  assert.equal(kind(sc('biggest', reply('bigger', 66, [['b', 90], ['ɪ', 88], ['g', 86], ['ə', 60, 'ɚ'], ['s', 5, 'ɚ'], ['t', 4]]))), 'miss:ending');
});
ok('mic: -ly read "lie" is a plain vowel miss; a wrong base stays a miss (hopeful read "hop-ful", safer read "saffer")', () => {
  const r = sc('quickly', reply('quick lie', 70, [...say('quickly').slice(0, 4), ['l', 88], ['i', 6, 'aɪ']] as P[])); assert.equal(kind(r), 'miss:vowel_swap'); assert.equal(r.diagnostic.heard, 'long i');
  assert.equal(kind(sc('hopeful', reply('hopful', 66, [['h', 90], ['oʊ', 8, 'ɑ'], ['p', 88], ['f', 88], ['ə', 80], ['l', 88]]))), 'miss:vowel_swap');
  assert.equal(kind(sc('safer', reply('saffer', 66, [['s', 90], ['eɪ', 8, 'æ'], ['f', 88], ['ɚ', 88]]))), 'miss:vowel_swap');
  assert.equal(sc('weakness', reply('wickedness', 40, [['w', 90], ['i', 6, 'ɪ'], ['k', 60], ['n', 80], ['ə', 80], ['s', 88]])).outcome, 'miss');
  for (const w of REAL) assert.equal(sc(w, reply('x', 14, say(w, (p) => [p, 6, 'z']))).outcome, 'miss', w);
});
ok('mic: Spanish voice fit on: a clear e in -est passes, a clear e in -er is a Sound check (it sounds like -est); careful read with a clear e before r is not a flat miss', () => {
  assert.equal(kind(sc('faster', reply('faster', 74, [...say('faster').slice(0, 4), ['ɚ', 12, 'ɛ']] as P[]), { spanishL1: true })), 'miss:ending');
  assert.equal(kind(sc('strongest', reply('strongest', 74, say('strongest', (p, i, n) => (i === n - 3 ? [p, 12, 'ɛ'] : [p, 86]))), { spanishL1: true })), 'match:pass');
  assert.ok(fs.readFileSync('src/lib/speech.ts', 'utf8').includes("'w_rule', 'are', 'ear']"));
});
// Real worker replies (ending_replies.json). A reply to another word gives its last sound to a clear reading of "faster".
const RR = JSON.parse(fs.readFileSync(new URL('./ending_replies.json', import.meta.url), 'utf8')).rows as any[];
const asReply = (r: any) => ({ status: 'Success', heard: r.heard, word: { word: r.heard, accuracy: r.accuracy, error: 'None', phonemes: r.phonemes } });
const lastOn = (r: any) => { const x: any = reply('faster', 88, say('faster')); x.word.phonemes[x.word.phonemes.length - 1] = r.phonemes.at(-1); return x; };
const id = (r: any) => `${r.said} ${r.voice}`;
const MODES = [{}, { grace: true }, { spanishL1: true }, { grace: true, spanishL1: true }];
ok('real replies: -est (or -ly) read for -er never passes, in any mode, by its own reply or by its last sound', () => {
  const wrong = RR.filter((r) => r.ref.endsWith('er') && /(est|\+test|ily)$/.test(r.said)); assert.ok(wrong.length >= 18, String(wrong.length));
  for (const r of wrong) for (const m of MODES) { assert.notEqual(sc(r.ref, asReply(r), m).outcome, 'match', `${r.said} ${r.voice} ${js(m)}`); assert.equal(kind(sc('faster', lastOn(r), m)), 'miss:ending', `${r.said} ${r.voice} ${js(m)}`); }
  console.log('     ' + wrong.length + ' replies');
});
ok('real replies: a real -er still passes (Leda clips, American and British robot voices)', () => {
  const right = RR.filter((r) => r.ref.endsWith('er') && (r.said === r.ref || r.said === 'fast+er')); assert.ok(right.length >= 24, String(right.length));
  // British "explorer" ends in "uh" with a clear e close behind: Sound check, the price of stopping -est.
  for (const r of right) for (const m of MODES) assert.equal(kind(sc('faster', lastOn(r), m)), id(r) === 'explorer en-gb' ? 'miss:ending' : 'match:pass', `${r.said} ${r.voice} ${js(m)}`);
  console.log('     ' + right.length + ' replies');
});
ok('real replies: another ending never passes for the other endings', () => {
  for (const r of RR.filter((x) => NEW.includes(x.ref) && !x.ref.endsWith('er') && x.said !== x.ref && x.said !== 'payments')) for (const m of MODES) assert.notEqual(sc(r.ref, asReply(r), m).outcome, 'match', r.said + ' for ' + r.ref);
});
// Later on Dec 23. "quick-lie" scored the long e up to 79; "explore" gave explorer an r; "happy" and "big" slipped by for -er.
const passes = (r: any) => MODES.some((m) => sc(r.ref, asReply(r), m).outcome === 'match');
const lyOn = (r: any) => { const x: any = reply('quickly', 88, say('quickly')); x.word.phonemes.splice(-2, 2, ...r.phonemes.slice(-2)); return x; };
ok('real replies: -ly read "lie" never passes and is a long i miss; a real -ly always passes', () => {
  const lie = RR.filter((r) => r.said.endsWith('-lie')), right = RR.filter((r) => r.ref.endsWith('ly') && r.said === r.ref);
  assert.ok(lie.length >= 120 && right.length >= 75, lie.length + ' ' + right.length); assert.ok(lie.some((r) => r.phonemes.at(-1).score >= 79));
  assert.deepEqual(lie.filter(passes).map(id), []);
  for (const r of right) for (const m of MODES) assert.equal(kind(sc('quickly', lyOn(r), m)), 'match:pass', id(r));
  const slip = lie.filter((r) => kind(sc('quickly', lyOn(r))) === 'miss:vowel_swap').length; assert.equal(slip, lie.length);
  console.log(`     ${lie.length} lie (${slip} named as long i), ${right.length} right`);
});
ok('real replies: the base read for -er never passes (one "explore" sounds the same to the checker); happy for happier offers happy', () => {
  const base = RR.filter((r) => r.ref.endsWith('er') && (r.said.endsWith('(base)') || r.said === W.ENDING_WORDS[r.ref]?.base)); assert.ok(base.length >= 75, String(base.length));
  assert.deepEqual(base.filter(passes).map(id), ['explor(base) libri87']);
  const happy = base.filter((r) => r.ref === 'happier'); assert.ok(happy.length >= 10); for (const r of happy) assert.notEqual(sc('happier', asReply(r)).diagnostic.heard, '-est', id(r));
  console.log(`     ${base.length} base readings`);
});
ok('real replies: explorer passes, except two voices that get the Sound check', () => {
  const x = RR.filter((r) => r.said === 'explorer'); assert.ok(x.length >= 10);
  const no = x.filter((r) => sc('explorer', asReply(r)).outcome !== 'match'); assert.deepEqual(no.map(id).sort(), ['explorer en-gb', 'explorer libri12']); for (const r of no) assert.equal(kind(sc('explorer', asReply(r))), 'miss:ending');
});
ok('Sound check choices: fastest read for faster offers faster and fastest; the base alone offers the base', () => {
  const est = sc('faster', lastOn(RR.find((r) => r.said === 'fastest'))), only = sc('faster', reply('fast', 60, [...say('faster').slice(0, 4), ['ɚ', 3, 't']] as P[]));
  assert.equal(est.diagnostic.heard, '-est'); assert.equal(only.diagnostic.heard, 'fast');
  assert.ok(fs.readFileSync('src/lib/speech.ts', 'utf8').includes("scored.diagnostic.heard === '-est' ? word.options?.find((o) => o.endsWith('est'))"));
  assert.deepEqual(T.tapCheckChoices({ ...T.decideEndingCheck('faster', 'fast', []), partner: 'fastest' }, ['fastest', 'fast'], () => true), ['faster', 'fastest']);
  assert.equal(T.decideEndingCheck('faster', 'fast', ['fastest']), null);
});
ok('mic: a word the checker splits another way falls back to the part check, never a crash', () => {
  for (const w of REAL) for (const cut of [1, 2, 3]) assert.ok(['match', 'miss', 'nothing'].includes(sc(w, reply(w, 60, say(w).slice(0, -cut))).outcome), w);
});
ok('Vault Gate words score as before: every word, clear, base only and vowel wrong', () => {
  const tails: any = { s: ['s'], z: ['z'], t: ['t'], d: ['d'], iz: ['ɪ', 'z'], id: ['ɪ', 'd'], ing: ['ɪ', 'ŋ'] }; let c = 0;
  for (const [w, i] of Object.entries(WB.ENDING_WORDS) as any) for (const v of ['æ', 'oʊ', 'ɪ', 'ɑ', 'eɪ', 'ɝ']) for (const s of [90, 45, 4]) for (const b of [90, 30]) {
    const r = reply(w, 70, [['p', 90], [v, b], ['k', 80], ...tails[i.end].map((p: string) => [p, s, s < 50 ? 'k' : undefined])] as P[]), o = { pattern: 'ed', grace: false, spanishL1: false, profile: null };
    assert.equal(js(S.scoreAzureWord(r, w, false, o)), js(SB.scoreAzureWord(r, w, false, o)), w); c++; }
  console.log('     ' + c + ' cases');
});
ok('Sound check: the word and its base; a clearly different ending is a plain miss; Vault Gate as before', () => {
  const t = T.decideEndingCheck('darkness', 'dark', ['dark']); assert.deepEqual([t.partner, t.reason], ['dark', 'ending']); assert.deepEqual(T.tapCheckChoices(t, ['darkest', 'dark'], () => true), ['darkness', 'dark']);
  assert.ok(T.decideEndingCheck('teacher', 'teach', ['teach her'])); assert.ok(T.decideEndingCheck('happiness', 'happy', ['happy']));
  for (const [w, b, h] of [['darkness', 'dark', 'darkest'], ['happiness', 'happy', 'happily'], ['bigger', 'big', 'biggest'], ['safer', 'safe', 'safest'], ['helpless', 'help', 'helpful'], ['treatment', 'treat', 'treated']]) assert.equal(T.decideEndingCheck(w, b, [h]), null, h);
  for (const w in WB.ENDING_WORDS) for (const h of ['x', w, WB.ENDING_WORDS[w].base, WB.ENDING_WORDS[w].base + 'er', WB.ENDING_WORDS[w].base + 'ing']) assert.equal(js(T.decideEndingCheck(w, WB.ENDING_WORDS[w].base, [h])), js(TB.decideEndingCheck(w, WB.ENDING_WORDS[w].base, [h])), w + h);
});
console.log(`${pass} of ${n} passed`); process.exit(pass === n ? 0 : 1);
