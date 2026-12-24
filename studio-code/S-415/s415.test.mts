// S-415 test (Claude's, not copied into the Studio). Run from a Studio copy root:
//   BASE=<the Studio before S-415> IPA=<w7l4_list.py --mic OUT.json> node_modules/.bin/tsx <this file>
// Shifting Sands reading code: tiles, eight rule cards, lock colours, the mic check, the Sound check; older words unchanged.
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
import * as path from 'node:path';
const store: Record<string, string> = {};
(globalThis as any).localStorage = { getItem: (k: string) => store[k] ?? null, setItem: (k: string, v: string) => { store[k] = String(v); }, removeItem: (k: string) => { delete store[k]; } };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const here = process.cwd(), BASE = process.env.BASE!;
const imp = (r: string, f: string) => import(path.join(r, f)) as Promise<any>;
const L = await imp(here, 'src/data/level1.ts'), S = await imp(here, 'src/lib/speech.ts'), A = await imp(here, 'src/lib/audio.ts'), T = await imp(here, 'src/lib/tapCheck.ts');
const E = await imp(here, 'src/data/ellSpanish.ts'), P = await imp(here, 'src/data/partWords.ts');
const LB = await imp(BASE, 'src/data/level1.ts'), AB = await imp(BASE, 'src/lib/audio.ts'), SB = await imp(BASE, 'src/lib/speech.ts');
let n = 0, pass = 0;
function ok(name: string, fn: () => void) { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message.slice(0, 900)); } }
const js = (a: any) => JSON.stringify(a, (_k, v) => (typeof v === 'function' ? String(v) : v));
const IPA = JSON.parse(fs.readFileSync(process.env.IPA!, 'utf8')) as Record<string, string[]>;
const REAL = Object.keys(IPA), ALL = Object.keys(P.PART_WORDS);
const pat = (w: string) => { const i = P.PART_WORDS[w]; return i.root ? 'roots' : i.end === 'cher' ? 'ture' : i.end === 'able' ? 'able' : 'tion_sion'; };
const LEN: any = { shun: 3, zhun: 3, cher: 1, able: 4 };
const ends = (w: string) => { const e = P.PART_WORDS[w].end; return !e ? 0 : e === 'cher' ? (IPA[w].at(-1) === 'ɹ' ? 3 : 2) : LEN[e]; };
type Ph = [string, number, string?];
const reply = (heard: string, acc: number, ph: Ph[]) => ({ status: 'Success', heard, word: { word: heard, accuracy: acc, error: 'None', phonemes: ph.map(([p, score, top]) => ({ p, score, best: [{ p: top || p, score: top ? 100 : score }] })) } });
const sc = (w: string, r: any, o: any = {}) => S.scoreAzureWord(r, w, false, { pattern: pat(w), grace: false, spanishL1: false, profile: null, ...o });
const MODES = [{}, { grace: true }, { spanishL1: true }, { grace: true, spanishL1: true }];
ok('76 words; every tile has its own sound; the ending tile plays the ending and the root tile the root', () => {
  assert.equal(ALL.length, 76); assert.equal(REAL.length, 64);
  const k = (t: string[], p: string) => t.map((_, i) => A.tileSoundKey(t, i, { pattern: p, targetTileIdx: t.length - 1 }));
  assert.deepEqual(k(['in', 'spec', 'tion'], 'tion_sion'), ['syl:in', 'syl:spec', 'syl:tion']); assert.deepEqual(k(['in', 'va', 'sion'], 'tion_sion'), ['syl:in', 'base:vay', 'syl:zhun']);
  assert.deepEqual(k(['pic', 'ture'], 'ture'), ['base:pick', 'syl:ture']); assert.deepEqual(k(['vis', 'ible'], 'able'), ['syl:vis', 'syl:able']); assert.deepEqual(k(['re', 'port'], 'roots'), ['syl:re', 'base:port']);
});
const CARDS = ['tion_sion', 'ture', 'able', 'roots', 'port_struct', 'ject_rupt', 'spect_dict', 'tract_form'];
ok('eight rule cards with Spanish tips, four lock colours; every root has a card; older cards unchanged', () => {
  const hud = fs.readFileSync('src/components/BattleHUD.tsx', 'utf8');
  for (const k of CARDS) { assert.equal(L.getPatternRule(k).ruleAudioId, `rule.${k}.v1`); assert.ok(E.getSpanishRuleTip(k)?.tipEs && E.getSpanishRuleTip(k)?.bridgeEs, k); assert.ok(A.isSyllablePattern(k) && P.isPartPattern(k), k); }
  assert.equal(new Set(CARDS.slice(0, 4).map((k) => hud.match(new RegExp(`  ${k}: LOCK_STYLE_PALETTE\\[(\\d)`))![1])).size, 4);
  for (const w of ALL) assert.equal(Boolean(P.rootCardOf(w)), Boolean(P.PART_WORDS[w].root), w); assert.equal(P.rootCardOf('inspect'), 'spect_dict'); assert.equal(P.rootCardOf('perform'), 'tract_form');
  assert.deepEqual(Object.keys(L.PATTERN_RULES).filter((k) => !(k in LB.PATTERN_RULES)), CARDS);
  for (const k in LB.PATTERN_RULES) assert.equal(js(L.PATTERN_RULES[k]), js(LB.PATTERN_RULES[k]), k);
});
ok('every built level: words, tile sounds and speech keys unchanged', () => {
  let words = 0;
  for (const id of LB.LEVEL_ORDER) { const a = { ...L.LEVELS[id] }, b = { ...LB.LEVELS[id] }; delete a.nextLevelId; delete b.nextLevelId; assert.equal(js(a), js(b), id);
    for (const e of [...a.realWords, ...a.runes]) { words++; const o = { pattern: e.pattern || a.vowels[0], vowelSound: e.vowelSound, targetTileIdx: e.targetTileIdx }, t = e.tiles || e.w.split('');
      assert.deepEqual(t.map((_: string, i: number) => A.tileSoundKey(t, i, o)), t.map((_: string, i: number) => AB.tileSoundKey(t, i, o)), e.w); assert.deepEqual(S.inferWordPatterns(e.w, e.pattern), SB.inferWordPatterns(e.w, e.pattern), e.w); } }
  console.log('     ' + words + ' words');
});
ok('mic: all 64 words read clearly pass, in every mode', () => {
  const bad: string[] = []; for (const w of REAL) for (const m of MODES) { const r = sc(w, reply(w, 88, IPA[w].map((p) => [p, 88] as Ph)), m); if (r.outcome !== 'match' || r.diagnostic.doubt) bad.push(w + ' ' + r.note); } assert.deepEqual(bad, []);
});
ok('mic: a clear first part with no ending is a Sound check, never a pass; an ending alone is a miss', () => {
  const bad: string[] = [];
  for (const w of REAL) { const e = ends(w); if (!e) continue; const len = IPA[w].length;
    const a = sc(w, reply('x', 60, IPA[w].map((p, i) => (i >= len - e ? [p, 2, 'd'] : [p, 90]) as Ph))), b = sc(w, reply('x', 45, IPA[w].map((p, i) => (i < len - e ? [p, 2, 'h'] : [p, 90]) as Ph)));
    if (!(a.outcome === 'miss' && a.diagnostic.kind === 'ending')) bad.push(w + ' no ending ' + a.outcome + a.diagnostic.kind + a.note); if (!(b.outcome === 'miss' && b.diagnostic.kind !== 'ending')) bad.push(w + ' ending alone ' + b.note); }
  assert.deepEqual(bad, []);
});
ok('Sound check partner: the base when it is a word, else the three choices; a browser "inspector" or "fraction" is a plain miss', () => {
  const d = (w: string, h: string[]) => T.decidePartCheck(w, P.PART_WORDS[w], h);
  assert.equal(d('inspection', ['inspect']).partner, 'inspect'); assert.equal(d('inspection', ['inspector']), null); assert.equal(d('fracture', ['fraction']), null); assert.equal(d('station', ['stay']).partner, ''); assert.equal(d('readable', ['reader']), null);
  assert.equal(d('inspection', ['inspection']).partner, 'inspect'); assert.equal(d('report', ['port']), null); assert.equal(d('nature', ['nation']), null);
  const has = () => true; assert.deepEqual(T.tapCheckChoices(d('inspection', []), ['inspect', 'construction'], has), ['inspection', 'inspect']);
  assert.deepEqual(T.tapCheckChoices(d('station', []), ['state', 'action'], (w: string) => Boolean(w)), ['station', 'state', 'action']);
});
console.log(`${pass} of ${n} passed`); process.exit(pass === n ? 0 : 1);
