// S-368 test (Claude's, not copied into the Studio). Run from a Studio copy root:
//   BASE=<pristine Studio 8f84675 root> FIX=<tools/studio-tests/mic-fixtures> node_modules/.bin/tsx <this file>
// Checks the Vault Gate reading code: base and ending tiles, five rule cards, speech, the ending Sound check.
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
import * as path from 'node:path';
const store: Record<string, string> = {};
(globalThis as any).localStorage = { getItem: (k: string) => store[k] ?? null, setItem: (k: string, v: string) => { store[k] = String(v); }, removeItem: (k: string) => { delete store[k]; } };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const here = process.cwd();
const imp = (r: string, f: string) => import(path.join(r, f)) as Promise<any>;
const L = await imp(here, 'src/data/level1.ts'), S = await imp(here, 'src/lib/speech.ts'), A = await imp(here, 'src/lib/audio.ts');
const E = await imp(here, 'src/data/ellSpanish.ts'), W = await imp(here, 'src/data/endingWords.ts'), T = await imp(here, 'src/lib/tapCheck.ts');
const BASE = process.env.BASE;
const LB = BASE ? await imp(BASE, 'src/data/level1.ts') : null, AB = BASE ? await imp(BASE, 'src/lib/audio.ts') : null, SB = BASE ? await imp(BASE, 'src/lib/speech.ts') : null;
let n = 0, pass = 0;
function ok(name: string, fn: () => void) { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message); } }
const keys = (tiles: string[], pattern: string) => tiles.map((_, i) => A.tileSoundKey(tiles, i, { pattern, targetTileIdx: 1 }));
const js = (a: any) => JSON.stringify(a, (_k, v) => (typeof v === 'function' ? String(v) : v));

ok('tiles: the base tile plays the base word, the ending tile its sound in that word', () => {
  assert.deepEqual(keys(['jump', 'ed'], 'ed'), ['base:jump', 't']); assert.deepEqual(keys(['play', 'ed'], 'ed'), ['base:play', 'd']);
  assert.deepEqual(keys(['land', 'ed'], 'ed'), ['base:land', 'syl:id']); assert.deepEqual(keys(['stopp', 'ed'], 'ed'), ['base:stop', 't']);
  assert.deepEqual(keys(['hop', 'ing'], 'ing'), ['base:hope', 'syl:ing']); assert.deepEqual(keys(['box', 'es'], 's_es'), ['base:box', 'syl:iz']);
  assert.deepEqual(keys(['step', 's'], 's_es'), ['base:step', 's']); assert.deepEqual(keys(['day', 's'], 's_es'), ['base:day', 'z']);
  assert.deepEqual(keys(['hop', 'ing'], 'drop_e'), ['base:hope', 'syl:ing']); // the same on the spelling card
  assert.ok(A.isSyllableSoundKey('base:hope')); for (const p of ['s_es', 'ed', 'ing', 'dbl', 'drop_e']) assert.ok(A.isSyllablePattern(p) && !A.isMultiPartPattern(p));
  assert.equal(Object.keys(W.ENDING_WORDS).length, 76);
});
ok('base clips: base:cap never plays a syl: clip', () => {
  const m = A.sound as any; m.wordManifest = { en: { 'syl:plan': [0, 1], plan: [5, 1], 'syl:iz': [9, 1] }, es: {} };
  assert.deepEqual(m.syllableClip('base:plan'), [5, 1]); assert.deepEqual(m.syllableClip('syl:plan'), [0, 1]); assert.equal(m.syllableClip('base:none'), undefined);
});
ok('five rule cards with lines, Spanish tips; three lock colours', () => {
  const hud = fs.readFileSync('src/components/BattleHUD.tsx', 'utf8');
  for (const k of ['s_es', 'ed', 'ing', 'dbl', 'drop_e']) {
    assert.equal(L.getPatternRule(k).ruleAudioId, `rule.${k}.v1`); assert.ok(E.getSpanishRuleTip(k)?.tipEs && E.getSpanishRuleTip(k)?.bridgeEs, k);
  }
  for (const k of ['s_es', 'ed', 'ing']) assert.ok(hud.includes(`  ${k}: LOCK_STYLE_PALETTE[`), k);
  if (LB) assert.deepEqual(Object.keys(L.PATTERN_RULES).filter((k) => !(k in LB.PATTERN_RULES)), ['s_es', 'ed', 'ing', 'dbl', 'drop_e']);
});
ok('every built level: words, tile sounds and speech keys unchanged', () => {
  if (!LB) throw new Error('set BASE');
  let words = 0;
  for (const id of LB.LEVEL_ORDER) {
    const a = { ...L.LEVELS[id] }, b = { ...LB.LEVELS[id] }; if (id === 'w6-l5') { delete a.nextLevelId; delete b.nextLevelId; } assert.equal(js(a), js(b), id);
    for (const e of [...a.realWords, ...a.runes]) {
      words++; const o = { pattern: e.pattern || a.vowels[0], vowelSound: e.vowelSound, targetTileIdx: e.targetTileIdx }, t = e.tiles || e.w.split('');
      assert.deepEqual(t.map((_: string, i: number) => A.tileSoundKey(t, i, o)), t.map((_: string, i: number) => AB.tileSoundKey(t, i, o)), e.w);
      assert.deepEqual(S.inferWordPatterns(e.w, e.pattern), SB.inferWordPatterns(e.w, e.pattern), e.w);
    }
  }
  console.log('     ' + words + ' words'); assert.ok(words > 1690, String(words));
});
type P = [string, number, string?];
const reply = (heard: string, acc: number, ph: P[]) => ({ status: 'Success', heard, word: { word: heard, accuracy: acc, error: 'None', phonemes: ph.map(([p, score, top]) => ({ p, score, best: [{ p: top || p, score: top ? 100 : score }] })) } });
const sc = (w: string, pat: string, r: any, o: any = {}) => S.scoreAzureWord(r, w, false, { pattern: pat, grace: false, spanishL1: false, ...o });
const kind = (r: any) => r.outcome + ':' + r.diagnostic.kind;
ok('speech: whole readings pass, with a soft ending, a twin sound (t for d, s for z) or "runnin"', () => {
  assert.equal(kind(sc('jumped', 'ed', reply('jumped', 88, [['dʒ', 90], ['ʌ', 88], ['m', 86], ['p', 84], ['t', 80]]))), 'match:pass');
  assert.equal(kind(sc('played', 'ed', reply('played', 86, [['p', 90], ['l', 88], ['eɪ', 90], ['d', 12, 't']]))), 'match:pass');
  assert.equal(kind(sc('days', 's_es', reply('days', 80, [['d', 90], ['eɪ', 90], ['z', 20, 's']]))), 'match:pass');
  assert.equal(kind(sc('boxes', 's_es', reply('boxes', 86, [['b', 90], ['ɑ', 88], ['k', 86], ['s', 84], ['ɪ', 70], ['z', 60]]))), 'match:pass');
  assert.equal(kind(sc('started', 'ed', reply('started', 86, [['s', 90], ['t', 88], ['ɑɹ', 86], ['t', 60], ['ə', 66], ['d', 80]]))), 'match:pass');
  assert.equal(kind(sc('running', 'ing', reply('running', 78, [['ɹ', 90], ['ʌ', 88], ['n', 86], ['ɪ', 74], ['ŋ', 4, 'n']]))), 'match:pass');
  assert.equal(kind(sc('collected', 'ed', reply('collected', 84, [['k', 88], ['ə', 60], ['l', 86], ['ɛ', 84], ['k', 80], ['t', 80], ['ɪ', 70], ['d', 82]]))), 'match:pass');
  assert.equal(kind(sc('establishes', 's_es', reply('establishes', 82, [['ɪ', 70], ['s', 86], ['t', 80], ['æ', 86], ['b', 84], ['l', 80], ['ɪ', 76], ['ʃ', 90], ['ɪ', 70], ['z', 74]]))), 'match:pass');
});
ok('speech: base read, ending not heard is kind "ending" (jump, box, land, run, hope)', () => {
  const r = sc('jumped', 'ed', reply('jumped', 72, [['dʒ', 90], ['ʌ', 88], ['m', 86], ['p', 84], ['t', 6, 'p']]));
  assert.equal(kind(r), 'miss:ending'); assert.ok(r.note.includes('ending not heard'), r.note);
  assert.equal(kind(sc('boxes', 's_es', reply('box', 60, [['b', 90], ['ɑ', 88], ['k', 86], ['s', 84], ['ɪ', 2], ['z', 30, 's']]))), 'miss:ending');
  assert.equal(kind(sc('landed', 'ed', reply('land', 60, [['l', 90], ['æ', 88], ['n', 86], ['d', 84], ['ɪ', 3], ['d', 40, 't']]))), 'miss:ending');
  assert.equal(kind(sc('running', 'ing', reply('run', 60, [['ɹ', 90], ['ʌ', 88], ['n', 86], ['ɪ', 3], ['ŋ', 5]]))), 'miss:ending');
  assert.equal(kind(sc('hoped', 'ed', reply('hope', 70, [['h', 90], ['oʊ', 88], ['p', 86], ['t', 3, 'p']]))), 'miss:ending');
});
ok('speech: a wrong base is a miss of its own kind (hopped for hoped, hoping read hopping, parked for marched)', () => {
  assert.equal(kind(sc('hoped', 'ed', reply('hopped', 60, [['h', 90], ['oʊ', 12, 'ɑ'], ['p', 86], ['t', 84]]))), 'miss:vowel_swap');
  assert.equal(kind(sc('hoping', 'ing', reply('hopping', 70, [['h', 90], ['oʊ', 70, 'ɑ'], ['p', 86], ['ɪ', 84], ['ŋ', 84]]))), 'miss:vowel_swap');
  assert.equal(kind(sc('stopped', 'ed', reply('stoped', 60, [['s', 90], ['t', 88], ['ɑ', 10, 'oʊ'], ['p', 86], ['t', 84]]))), 'miss:vowel_swap');
  assert.equal(sc('marched', 'ed', reply('parked', 30, [['m', 5, 'p'], ['ɑɹ', 88], ['tʃ', 4, 'k'], ['t', 84]])).outcome, 'miss');
  assert.equal(sc('jumped', 'ed', reply('jumped', 20, [['dʒ', 30], ['ʌ', 20, 'ɪ'], ['m', 10], ['p', 5], ['t', 80]])).outcome, 'miss');
});
ok('speech: a tail the checker writes another way falls back to the part check, never a crash', () => {
  assert.equal(sc('opened', 'ed', reply('opened', 84, [['oʊ', 90], ['p', 88], ['ə', 60], ['n', 86]])).outcome, 'match');
  assert.ok(['match', 'miss'].includes(sc('days', 's_es', reply('days', 50, [['d', 90]])).outcome));
});
ok('speech: real saved tries of a base word, with a clear or a missing ending added, follow the base word\'s own score', () => {
  const dir = process.env.FIX; if (!dir) throw new Error('set FIX');
  let used = 0; const tails: Record<string, string[]> = { s: ['s'], z: ['z'], t: ['t'], d: ['d'], iz: ['ɪ', 'z'], id: ['ɪ', 'd'], ing: ['ɪ', 'ŋ'] };
  for (const f of fs.readdirSync(dir)) for (const t of JSON.parse(fs.readFileSync(path.join(dir, f), 'utf8')).tries || []) {
    const body = t.azure?.body; if (!body?.word?.phonemes?.length || body.status !== 'Success') continue;
    for (const [w, i] of Object.entries(W.ENDING_WORDS) as any) {
      if (i.base !== t.word || i.rule === 'drop_e' || body.word.error === 'Omission') continue;
      used++;
      const b0 = S.scoreAzureWord({ ...body, heard: '' }, i.base, false, { pattern: i.basePattern, vowelSound: i.baseSound, grace: false, profile: null, spanishL1: false });
      const add = (s: number) => ({ ...body, word: { ...body.word, phonemes: [...body.word.phonemes, ...tails[i.end].map((p) => ({ p, score: s, best: [{ p: s > 50 ? p : 'k', score: 100 }] }))] } });
      const good = sc(w, 's_es', add(90), { profile: null }), none = sc(w, 's_es', add(2), { profile: null });
      if (b0.outcome === 'match') { assert.equal(good.outcome, 'match', w + ' ' + good.note); assert.equal(kind(none), 'miss:ending', w); }
      else { assert.equal(good.outcome, 'miss', w); assert.notEqual(kind(none), 'miss:ending', w); }
    }
  }
  console.log('     ' + used + ' real tries'); assert.ok(used > 5);
});
ok('Sound check: word and base for everyone; a clearly different ending is a plain miss', () => {
  const t = T.decideEndingCheck('jumped', 'jump', ['jump']); assert.deepEqual([t.partner, t.reason], ['jump', 'ending']);
  assert.ok(T.decideEndingCheck('jumped', 'jump', [])); assert.ok(T.decideEndingCheck('stopped', 'stop', ['stop it']));
  assert.equal(T.decideEndingCheck('jumped', 'jump', ['jumping']), null); assert.equal(T.decideEndingCheck('hoping', 'hope', ['hopes']), null);
  assert.equal(T.decideEndingCheck('stopped', 'stop', ['stopping']), null);
  assert.deepEqual(T.tapCheckChoices(t, ['jumpid', 'jumping'], () => true), ['jumped', 'jump']);
  assert.deepEqual(T.tapCheckChoices(t, ['jumpid', 'jumping'], () => false), ['jumped', 'jumpid', 'jumping']);
});
console.log(`${pass} of ${n} passed`); process.exit(pass === n ? 0 : 1);
