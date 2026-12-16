// S-253 test (Claude's, not copied into the Studio). Run from the Studio root:
//   node_modules/.bin/tsx tools/s253.test.mts        (copy this file into <studio>/tools/ first)
// WORDS_TS=<path to studio-code/S-253/w5l3-words.ts> checks the level's rows equal that file.
// CLIPS=1 also requires a clip for every word, choice and rune and the three rule lines (S-254).
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const L: any = await import('../src/data/level1');
const S: any = await import('../src/lib/speech');
const A: any = await import('../src/lib/audio');
const T: any = await import('../src/lib/tapCheck');
const E: any = await import('../src/data/ellSpanish');
const X: any = await import('../src/balance/readingExtras');
let n = 0, pass = 0;
function ok(name: string, fn: () => void) { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message); } }
const lv = L.LEVELS['w5-l3'];
const all = () => [...lv.realWords, ...lv.runes];
const get = (w: string) => all().find((e: any) => e.w === w);
const KEYS = ['ore', 'oar', 'w_rule'];

ok('Obsidian Hall follows Lava Steps and borrows its battle until the World sitting', () => {
  const g = L.LEVELS['w5-l2'];
  assert.equal(lv.worldId, 'w5'); assert.equal(lv.num, 3); assert.equal(lv.name, 'Obsidian Hall');
  assert.deepEqual(lv.vowels, KEYS); assert.equal(lv.runeRate, 0.3);
  assert.equal(g.nextLevelId, 'w5-l3'); assert.equal(lv.nextLevelId, undefined);
  assert.deepEqual(L.LEVEL_ORDER.slice(-2), ['w5-l2', 'w5-l3']);
  assert.deepEqual(L.WORLDS.w5.levelIds, ['w5-l1', 'w5-l2', 'w5-l3']);
  assert.equal(lv.realWords.length, 57); assert.equal(lv.runes.length, 23);
  if (lv.backdropImage === g.backdropImage) {
    for (const k of ['waves', 'balance', 'pathUv', 'defenders', 'startCrystals', 'lockedSpecs']) assert.deepEqual(lv[k], g[k], k);
  }
});
ok('every word: tiles spell it, ore, oar or the w-rule vowel is the target tile, two choices that never sound like it', () => {
  const pool = new Set(all().map((e: any) => e.w));
  const key = (w: string) => w.replace(/oar|ore/g, 'or');
  for (const e of all()) {
    assert.equal(e.tiles.join(''), e.w, e.w);
    if (e.pattern !== 'w_rule') { assert.equal(e.tiles[e.targetTileIdx], e.pattern, e.w); assert.equal(e.vowelSound, ['ore', 'oar'].includes(e.pattern) ? 'or' : e.pattern, e.w); }
    else {
      assert.equal(e.vowelSound, S.wRuleSound(e.w), e.w);
      assert.ok(['a', 'ar', 'or'].includes(e.tiles[e.targetTileIdx]), e.w);
    }
    assert.equal(new Set(e.options).size, 2, e.w);
    for (const o of e.options) {
      assert.notEqual(key(o), key(e.w), `${e.w}: ${o} sounds the same`);
      if (e.kind === 'rune') assert.ok(!pool.has(o), `${e.w}: ${o}`);
    }
    if (e.kind === 'rune') { assert.equal(e.azureRef, e.w); assert.notEqual(e.pattern, 'w_rule'); }
  }
  if (process.env.WORDS_TS) {
    const rows = fs.readFileSync(process.env.WORDS_TS, 'utf8').split('\n').filter((l) => l.startsWith('  { w:'));
    assert.equal(rows.length, 80);
    const src = fs.readFileSync('src/data/level1.ts', 'utf8');
    for (const r of rows) assert.ok(src.includes(r + '\n'), r.slice(0, 40));
  }
});
ok('three rule cards with key words more, roar, war; the w card names all three sounds', () => {
  for (const [k, w, id, sh] of [['ore', 'more', 'rule.ore.v1', 'ore'], ['oar', 'roar', 'rule.oar.v1', 'oar'], ['w_rule', 'war', 'rule.w.v1', 'w']]) {
    const r = L.getPatternRule(k);
    assert.equal(r.ruleAudioId, id); assert.equal(r.word, w); assert.equal(r.shortLabel, sh);
    assert.ok(get(w), w);
    assert.ok(fs.readFileSync('src/components/SoundRuleModal.tsx', 'utf8').includes(`pattern === '${k}'`));
    assert.ok(E.getSpanishRuleTip(k)?.tipEs && E.getSpanishRuleTip(k)?.bridgeEs, k);
    assert.ok(fs.readFileSync('src/components/QuickVoiceCheckModal.tsx', 'utf8').includes(`  ${k}: {\n    label:`), k);
    assert.ok(fs.readFileSync('src/components/BattleHUD.tsx', 'utf8').includes(`  ${k}: LOCK_STYLE_PALETTE[`), k);
  }
  const t = L.getPatternRule('w_rule').ruleLine;
  for (const w of ['want', 'war', 'word']) assert.ok(t.includes(w), w);
});
ok('tile sounds use clips already recorded: ore and oar play or; want o, war or, word er, wall aw', () => {
  const key = (w: string) => { const e = get(w); return e.tiles.map((_: string, i: number) => A.tileSoundKey(e.tiles, i, { pattern: e.pattern, vowelSound: e.vowelSound, targetTileIdx: e.targetTileIdx })); };
  assert.deepEqual(key('more'), ['m', 'or']); assert.deepEqual(key('board'), ['b', 'or', 'd']); assert.deepEqual(key('coarse'), ['c', 'or', 's']);
  assert.deepEqual(key('want'), ['w', 'o', 'nt']); assert.deepEqual(key('war'), ['w', 'or']); assert.deepEqual(key('word'), ['w', 'er', 'd']);
  assert.deepEqual(key('wall'), ['w', 'aw', 'l']); assert.deepEqual(key('worse'), ['w', 'er', 's']);
  const man = JSON.parse(fs.readFileSync('public/assets/audio/words/manifest.json', 'utf8')).en;
  const missing = new Set<string>();
  for (const e of all()) e.tiles.forEach((_t: string, i: number) => {
    let k = A.tileSoundKey(e.tiles, i, { pattern: e.pattern, vowelSound: e.vowelSound, targetTileIdx: e.targetTileIdx });
    k = k === 'll' ? 'l' : k === 'ss' ? 's' : k === 'ff' ? 'f' : k === 'zz' ? 'z' : k;
    if (!man['snd:' + k]) missing.add(k);
  });
  assert.deepEqual([...missing], []);
  if (process.env.CLIPS) {
    const need = new Set<string>();
    for (const e of all()) for (const w of [e.w, ...e.options]) if (!man[w]) need.add(w);
    for (const w of ['store', 'star', 'board', 'bard', 'wash', 'cash']) if (!man[w]) need.add(w);
    assert.deepEqual([...need], []);
  }
});
ok('inferWordPatterns: the new patterns get no short-vowel key; no earlier word changes', () => {
  assert.ok(S.inferWordPatterns('want', 'w_rule').includes('w_rule'));
  assert.ok(!S.inferWordPatterns('want', 'w_rule').includes('a'));
  assert.ok(!S.inferWordPatterns('more', 'ore').includes('o_e'));
  for (const id of L.LEVEL_ORDER.filter((x: string) => x !== 'w5-l3')) {
    for (const e of [...(L.LEVELS[id].realWords || []), ...(L.LEVELS[id].runes || [])]) {
      assert.ok(!S.inferWordPatterns(e.w, e.pattern).some((k: string) => KEYS.includes(k)), `${id} ${e.w}`);
    }
  }
});
type B = Array<[string, number]>;
function ph(p: string, score = 95, best?: B) { return { p, score, best: (best || [[p, score]]).map(([q, s]) => ({ p: q, score: s })) }; }
function az(word: string, onset: string[], vRef: string, best: B, coda: string[] = []) {
  const vs = best.find((b) => b[0] === vRef)?.[1] ?? 5;
  return { status: 'Success', heard: word, word: { accuracy: 88, phonemes: [...onset.map((c) => ph(c)), ph(vRef, vs, best), ...coda.map((c) => ph(c))] } };
}
const sc = (res: any, w: string, spanishL1 = false, rune = false) => {
  const e = get(w) || { pattern: 'ore', vowelSound: 'or' };
  return S.scoreAzureWord(res, w, rune, { pattern: e.pattern, grace: false, profile: null, spanishL1, vowelSound: e.vowelSound });
};
ok('speech: ore and oar say or; ar and long o alone decide as before', () => {
  for (const w of ['more', 'board']) {
    for (const v of ['ɔ', 'ɔɹ', 'oʊ', 'o', 'oɹ']) assert.equal(sc(az(w, ['m'], v, [[v, 93]]), w).outcome, 'match', w + ' ' + v);
    const ar = sc(az('mar', ['m'], 'ɔ', [['ɑɹ', 96], ['ɔ', 8]]), w);
    assert.equal(ar.outcome, 'miss', w); assert.equal(ar.diagnostic.expected, get(w).pattern); assert.equal(ar.diagnostic.heard, 'ar');
  }
  assert.equal(sc(az('floard', ['f', 'l'], 'ɔ', [['ɔ', 92]], ['d']), 'floard', false, true).outcome, 'match');
});
ok('speech: each w-rule word wants its own sound', () => {
  const good: Array<[string, string]> = [['want', 'ɑ'], ['want', 'ɔ'], ['wash', 'ɑ'], ['wall', 'ɔ'], ['wall', 'ɑ'], ['war', 'ɔɹ'], ['warm', 'ɔɹ'], ['swarm', 'ɔ'], ['word', 'ɝ'], ['work', 'ɚ']];
  for (const [w, v] of good) assert.equal(sc(az(w, ['w'], v, [[v, 93]], ['d']), w).outcome, 'match', w + ' ' + v);
  const bad: Array<[string, string, string]> = [['want', 'æ', 'ɑ'], ['wash', 'eɪ', 'ɑ'], ['wall', 'æ', 'ɔ'], ['war', 'ɑɹ', 'ɔ'], ['warm', 'ɑɹ', 'ɔ'], ['word', 'ɔɹ', 'ɝ'], ['work', 'ɑɹ', 'ɝ']];
  for (const [w, v, ref] of bad) assert.equal(sc(az('x', ['w'], ref, [[v, 96], [ref, 8]], ['d']), w).outcome, 'miss', w + ' said ' + v);
});
ok('Spanish voice fit: a clear a on a wa word, or a clear vowel on a wor word, goes to the tap check; fit off is a plain miss', () => {
  for (const [w, v, ref] of [['want', 'æ', 'ɑ'], ['wash', 'a', 'ɑ'], ['word', 'ɛ', 'ɝ']]) {
    const e = get(w);
    const fit = sc(az('x', ['w'], ref, [[v, 96], [ref, 8]], ['d']), w, true);
    const off = sc(az('x', ['w'], ref, [[v, 96], [ref, 8]], ['d']), w, false);
    assert.equal(off.outcome, 'miss', w);
    assert.notEqual(off.diagnostic?.heard, 'clear vowel', w);
    if (v === 'a' && fit.outcome === 'match') continue;
    assert.equal(fit.outcome, 'miss', w); assert.equal(fit.diagnostic.heard, 'clear vowel', w);
    const tc = T.decideTapCheck({ target: w, pattern: e.pattern, partner: e.options[0], spanishL1: true, fitScore: fit, taughtPatterns: KEYS });
    assert.deepEqual(tc && [tc.reason, tc.partner], ['r_vowel', e.options[0]], w);
  }
  for (const e of lv.realWords.filter((x: any) => x.pattern === 'w_rule')) assert.ok(T.TAP_CHECK_PARTNERS.includes(e.options[0]), e.w);
});
ok('glosses, captions and World 5 reading extras', () => {
  for (const e of lv.realWords) assert.ok(E.WORD_GLOSSES[e.w]?.enDef && E.WORD_GLOSSES[e.w].es === e.es, e.w);
  for (const id of ['w5-l03-open-v1-1', 'w5-l03-vic-v1-1', 'w5-l03-def-v1-1']) assert.ok(E.SPANISH_CUTSCENE_CAPTIONS[id], id);
  const r = X.getReadingExtrasRule(lv);
  assert.deepEqual([r.orders, r.scouts, r.cards], [true, true, 5]);
});
console.log(`${pass} of ${n} passed`);
process.exit(pass === n ? 0 : 1);
