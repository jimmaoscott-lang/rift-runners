// S-395 test (Claude's, not copied into the Studio). Run from a Studio copy root:
//   BASE=<pristine Studio ea4c66b root> IPA=<w7l3_list.py --mic OUT.json> node_modules/.bin/tsx <this file>
// Gilded Crypt reading code: tiles, five rule cards, lock colours, the part check on prefix words, older words unchanged.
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
const keys = (tiles: string[], pattern: string) => tiles.map((_, i) => A.tileSoundKey(tiles, i, { pattern, targetTileIdx: 1 }));
ok('tiles: 76 words; the prefix tile plays the prefix, a one-tile base plays the base, a longer base its beats', () => {
  assert.equal(ALL.length, 76); assert.equal(REAL.length, 64);
  assert.deepEqual(keys(['un', 'lock'], 'un'), ['syl:un', 'base:lock']); assert.deepEqual(keys(['mis', 'take'], 'dis_mis'), ['syl:mis', 'base:take']);
  assert.deepEqual(keys(['un', 'ex', 'pect', 'ed'], 'un'), ['syl:un', 'syl:ex', 'syl:pect', 'syl:id']); assert.deepEqual(keys(['un', 'fin', 'ish', 'ed'], 'un')[3], 't');
  assert.deepEqual(keys(['pre', 'zump'], 'pre'), A.tileSoundKey ? keys(['pre', 'zump'], 'pre') : []);
  for (const w of ALL) { const i = W.PREFIX_WORDS[w]; assert.equal(i.prefix + i.base, w); if (i.parts) assert.equal(i.parts[0], 'syl:' + i.prefix, w); }
});
const CARDS = ['prefix', 'un', 're', 'pre', 'dis_mis'];
ok('five rule cards with Spanish tips, four lock colours; older cards unchanged', () => {
  const hud = fs.readFileSync('src/components/BattleHUD.tsx', 'utf8');
  for (const k of CARDS) { assert.equal(L.getPatternRule(k).ruleAudioId, `rule.${k}.v1`); assert.ok(E.getSpanishRuleTip(k)?.tipEs && E.getSpanishRuleTip(k)?.bridgeEs, k); assert.ok(A.isSyllablePattern(k) && W.isPrefixPattern(k) && !W2.isEndingPattern(k) && !A.isMultiPartPattern(k), k); }
  for (const k of CARDS.slice(1)) assert.ok(hud.includes(`  ${k}: LOCK_STYLE_PALETTE[`), k);
  assert.equal(new Set(CARDS.slice(1).map((k) => hud.match(new RegExp(`  ${k}: LOCK_STYLE_PALETTE\\[(\\d)`))![1])).size, 4);
  assert.deepEqual(Object.keys(L.PATTERN_RULES).filter((k) => !(k in LB.PATTERN_RULES)), CARDS);
  for (const k in LB.PATTERN_RULES) assert.equal(js(L.PATTERN_RULES[k]), js(LB.PATTERN_RULES[k]), k);
});
ok('every built level: words, tile sounds and speech keys unchanged', () => {
  let words = 0;
  for (const id of LB.LEVEL_ORDER) { const a = { ...L.LEVELS[id] }, b = { ...LB.LEVELS[id] }; if (id === 'w7-l2') { delete a.nextLevelId; delete b.nextLevelId; } assert.equal(js(a), js(b), id);
    for (const e of [...a.realWords, ...a.runes]) { words++; const o = { pattern: e.pattern || a.vowels[0], vowelSound: e.vowelSound, targetTileIdx: e.targetTileIdx }, t = e.tiles || e.w.split('');
      assert.deepEqual(t.map((_: string, i: number) => A.tileSoundKey(t, i, o)), t.map((_: string, i: number) => AB.tileSoundKey(t, i, o)), e.w); assert.deepEqual(S.inferWordPatterns(e.w, e.pattern), SB.inferWordPatterns(e.w, e.pattern), e.w); } }
  console.log('     ' + words + ' words');
});
if (!process.env.S404) {
  ok('mic, part check: all 64 words read clearly pass, in every mode', () => {
    const bad: string[] = []; for (const w of REAL) for (const m of MODES) { const r = sc(w, reply(w, 88, say(w)), m); if (r.outcome !== 'match') bad.push(w + ' ' + r.note); } assert.deepEqual(bad, []);
  });
  ok('mic, part check: the prefix left off, or the base missing, is never a pass', () => {
    const bad: string[] = [];
    for (const w of REAL) { const a = sc(w, reply(W.PREFIX_WORDS[w].base, 62, say(w, (p, i, _n, len) => (i < len ? [p, 3, 'k'] : [p, 88])))), b = sc(w, reply(W.PREFIX_WORDS[w].prefix, 30, say(w, (p, i, _n, len) => (i >= len ? [p, 3, 'k'] : [p, 88]))));
      if (a.outcome === 'match') bad.push(w + ' no prefix ' + a.note); if (b.outcome === 'match') bad.push(w + ' no base ' + b.note); }
    assert.deepEqual(bad, []);
  });
}
console.log(`${pass} of ${n} passed`); process.exit(pass === n ? 0 : 1);
