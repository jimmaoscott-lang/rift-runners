// S-246 test (Claude's, not copied into the Studio). Run from the Studio root:
//   node_modules/.bin/tsx tools/s246.test.mts        (copy this file into <studio>/tools/ first)
// WORDS_TS=<path to studio-code/S-246/w5l2-words.ts> checks the level's rows equal that file.
// CLIPS=1 also requires snd:er, the partner clips and a clip for every word, choice and rune (recorded in S-247).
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
const I: any = await import('../src/data/intel');
let n = 0, pass = 0;
function ok(name: string, fn: () => void) { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message); } }
const lv = L.LEVELS['w5-l2'];
const all = () => [...lv.realWords, ...lv.runes];
const get = (w: string) => all().find((e: any) => e.w === w);
const KEYS = ['er', 'ir', 'ur'];

ok('Lava Steps follows Cinder Gate and borrows its battle until the World sitting', () => {
  const g = L.LEVELS['w5-l1'];
  assert.equal(lv.worldId, 'w5'); assert.equal(lv.num, 2); assert.equal(lv.name, 'Lava Steps');
  assert.deepEqual(lv.vowels, KEYS); assert.equal(lv.runeRate, 0.28);
  assert.equal(g.nextLevelId, 'w5-l2'); assert.equal(lv.nextLevelId, undefined);
  assert.deepEqual(L.LEVEL_ORDER.slice(-2), ['w5-l1', 'w5-l2']);
  assert.deepEqual(L.WORLDS.w5.levelIds, ['w5-l1', 'w5-l2']);
  assert.equal(lv.realWords.length, 58); assert.equal(lv.runes.length, 22);
  assert.deepEqual(KEYS.map((k) => lv.realWords.filter((e: any) => e.pattern === k).length), [17, 19, 22]);
  assert.deepEqual(KEYS.map((k) => lv.runes.filter((e: any) => e.pattern === k).length), [8, 7, 7]);
  if (lv.backdropImage === g.backdropImage) {
    for (const k of ['waves', 'balance', 'pathUv', 'defenders', 'startCrystals', 'lockedSpecs']) assert.deepEqual(lv[k], g[k], k);
  }
});
ok('every word: tiles spell it, er ir or ur is the target tile, two choices that never sound like the word', () => {
  const pool = new Set(all().map((e: any) => e.w));
  const key = (w: string) => w.replace(/ear|er|ir|ur/g, '3');
  for (const e of all()) {
    assert.equal(e.tiles.join(''), e.w, e.w);
    assert.equal(e.tiles[e.targetTileIdx], e.pattern, e.w);
    assert.equal(e.vowelSound, 'er', e.w);
    assert.equal(new Set(e.options).size, 2, e.w);
    for (const o of e.options) {
      assert.notEqual(key(o), key(e.w), `${e.w}: ${o} sounds the same`);
      if (e.kind === 'rune') assert.ok(!pool.has(o), `${e.w}: ${o}`);
    }
    assert.ok(e.options.some((o: string) => /ar|or/.test(o)), `${e.w} has no ar or or choice`);
    if (e.kind === 'rune') assert.equal(e.azureRef, e.w);
  }
  if (process.env.WORDS_TS) {
    const rows = fs.readFileSync(process.env.WORDS_TS, 'utf8').split('\n').filter((l) => l.startsWith('  { w:'));
    assert.equal(rows.length, 80);
    const src = fs.readFileSync('src/data/level1.ts', 'utf8');
    for (const r of rows) assert.ok(src.includes(r + '\n'), r.slice(0, 40));
  }
});
ok('three rule cards, one sound, key words her, bird, turn', () => {
  for (const [k, w, v] of [['er', 'her', 'e'], ['ir', 'bird', 'i'], ['ur', 'turn', 'u']]) {
    const r = L.getPatternRule(k);
    assert.equal(r.ruleAudioId, `rule.${k}.v1`); assert.equal(r.sound, 'er'); assert.equal(r.word, w); assert.equal(r.shortLabel, k);
    assert.equal(r.ruleLine, `When r comes after ${v}, the two letters make one sound: ${k}, like in ${w}. er, ir and ur all say the same sound.`);
    assert.ok(get(w), w);
    assert.ok(fs.readFileSync('src/components/SoundRuleModal.tsx', 'utf8').includes(`pattern === '${k}'`));
    assert.ok(E.getSpanishRuleTip(k)?.tipEs && E.getSpanishRuleTip(k)?.bridgeEs, k);
    assert.ok(fs.readFileSync('src/components/QuickVoiceCheckModal.tsx', 'utf8').includes(`  ${k}: {\n    label:`), k);
    assert.ok(fs.readFileSync('src/components/BattleHUD.tsx', 'utf8').includes(`  ${k}: LOCK_STYLE_PALETTE[`), k);
  }
});
ok('tile sounds: er, ir and ur tiles play one sound; nurse ends in s, curve in v, merge in ge', () => {
  const key = (w: string) => { const e = get(w); return e.tiles.map((_: string, i: number) => A.tileSoundKey(e.tiles, i, { pattern: e.pattern, vowelSound: e.vowelSound, targetTileIdx: e.targetTileIdx })); };
  assert.deepEqual(key('her'), ['h', 'er']); assert.deepEqual(key('bird'), ['b', 'er', 'd']); assert.deepEqual(key('turn'), ['t', 'er', 'n']);
  assert.deepEqual(key('nurse'), ['n', 'er', 's']); assert.deepEqual(key('curve'), ['c', 'er', 'v']);
  assert.deepEqual(key('merge'), ['m', 'er', 'ge']); assert.deepEqual(key('surge'), ['s', 'er', 'ge']);
  assert.deepEqual(key('church'), ['ch', 'er', 'ch']); assert.deepEqual(key('third'), ['th', 'er', 'd']);
  const man = JSON.parse(fs.readFileSync('public/assets/audio/words/manifest.json', 'utf8')).en;
  const missing = new Set<string>();
  for (const e of all()) e.tiles.forEach((_t: string, i: number) => {
    let k = A.tileSoundKey(e.tiles, i, { pattern: e.pattern, vowelSound: e.vowelSound, targetTileIdx: e.targetTileIdx });
    k = k === 'll' ? 'l' : k === 'ss' ? 's' : k === 'ff' ? 'f' : k === 'zz' ? 'z' : k;
    if (['er', 'squ', 'nt'].includes(k) && !process.env.CLIPS) return; // recorded in S-247
    if (!man['snd:' + k]) missing.add(k);
  });
  assert.deepEqual([...missing], []);
  if (process.env.CLIPS) {
    const need = new Set<string>();
    for (const e of all()) for (const w of [e.w, ...e.options]) if (!man[w]) need.add(w);
    assert.deepEqual([...need], []);
  }
});
ok('inferWordPatterns: er, ir, ur words get no short-vowel key; no earlier word changes', () => {
  assert.ok(S.inferWordPatterns('bird', 'ir').includes('ir'));
  assert.ok(!S.inferWordPatterns('bird', 'ir').includes('i'));
  for (const id of L.LEVEL_ORDER.filter((x: string) => x !== 'w5-l2')) {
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
const sc = (res: any, w: string, pat: string, rune = false, spanishL1 = false) =>
  S.scoreAzureWord(res, w, rune, { pattern: pat, grace: false, profile: null, spanishL1, vowelSound: 'er' });
ok('speech: er, ir, ur pass on any spelling of the er sound and miss on ar, or or a short vowel', () => {
  for (const [w, k] of [['bird', 'ir'], ['burn', 'ur'], ['fern', 'er']]) {
    for (const v of ['ɝ', 'ɚ', 'ɜ', 'ɜɹ', 'ɝɹ', 'əɹ']) {
      assert.equal(sc(az(w, ['b'], v, [[v, 93]], ['d']), w, k).outcome, 'match', w + ' ' + v);
    }
    const ar = sc(az('barn', ['b'], 'ɝ', [['ɑɹ', 96], ['ɝ', 8]], ['n']), w, k);
    assert.equal(ar.outcome, 'miss'); assert.equal(ar.diagnostic.kind, 'vowel_swap');
    assert.equal(ar.diagnostic.expected, k); assert.equal(ar.diagnostic.heard, 'ar');
    const or = sc(az('born', ['b'], 'ɝ', [['ɔɹ', 96], ['ɝ', 8]], ['n']), w, k);
    assert.equal(or.outcome, 'miss'); assert.equal(or.diagnostic.heard, 'or');
    assert.equal(sc(az('bun', ['b'], 'ɝ', [['ʌ', 96], ['ɝ', 8]], ['n']), w, k).outcome, 'miss', 'short u');
  }
  // the reference vowel written ɚ (as in her) is the same sound
  assert.equal(sc(az('her', ['h'], 'ɚ', [['ɚ', 92]]), 'her', 'er').outcome, 'match');
  // a rune read right passes; read with ar misses
  assert.equal(sc(az('virf', ['v'], 'ɝ', [['ɝ', 91]], ['f']), 'virf', 'ir', true).outcome, 'match');
  assert.equal(sc(az('virf', ['v'], 'ɝ', [['ɑɹ', 93], ['ɝ', 15]], ['f']), 'virf', 'ir', true).outcome, 'miss');
});
ok('Spanish voice fit: a clear vowel goes to the tap check with the ar or or choice; ar and or stay misses', () => {
  const clear = (v: string, spanishL1: boolean) => sc(az('beerd', ['b'], 'ɝ', [[v, 96], ['ɝ', 8]], ['d']), 'bird', 'ir', false, spanishL1);
  for (const v of ['ɛ', 'e', 'i', 'ɪ', 'u', 'ʊ', 'eɪ']) {
    const fit = clear(v, true);
    assert.equal(fit.outcome, 'miss', v); assert.equal(fit.diagnostic.heard, 'clear vowel', v);
    const tc = T.decideTapCheck({ target: 'bird', pattern: 'ir', partner: 'bard', spanishL1: true, fitScore: fit, taughtPatterns: KEYS });
    assert.deepEqual(tc && [tc.reason, tc.partner, tc.expected], ['r_vowel', 'bard', 'ir'], v);
    assert.deepEqual(T.tapCheckChoices(tc, ['vird', 'bard'], () => true), ['bird', 'bard']);
  }
  // fit off: a plain miss, no tap check
  const off = clear('i', false);
  assert.equal(off.outcome, 'miss'); assert.notEqual(off.diagnostic.heard, 'clear vowel');
  assert.equal(T.decideTapCheck({ target: 'bird', pattern: 'ir', partner: 'bard', spanishL1: false, fitScore: off }), null);
  // ar heard: a plain miss with the card, even with the fit on
  const ar = sc(az('bard', ['b'], 'ɝ', [['ɑɹ', 96], ['ɝ', 8]], ['d']), 'bird', 'ir', false, true);
  assert.equal(ar.diagnostic.heard, 'ar');
  assert.equal(T.decideTapCheck({ target: 'bird', pattern: 'ir', partner: 'bard', spanishL1: true, fitScore: ar }), null);
  // every partner the level can ask for is on Claude's list
  for (const e of all()) assert.ok(T.TAP_CHECK_PARTNERS.includes(e.options.find((o: string) => /ar|or/.test(o))), e.w);
});
ok('glosses, captions, and the World 5 rules already in the game (scout reports from level 2)', () => {
  for (const e of lv.realWords) assert.ok(E.WORD_GLOSSES[e.w]?.enDef && E.WORD_GLOSSES[e.w].es === e.es, e.w);
  for (const id of ['w5-l02-open-v1-1', 'w5-l02-vic-v1-1', 'w5-l02-def-v1-1']) assert.ok(E.SPANISH_CUTSCENE_CAPTIONS[id], id);
  const r = X.getReadingExtrasRule(lv);
  assert.deepEqual([r.orders, r.scouts, r.cards], [true, true, 5]);
  assert.equal(I.getIntelAudioMode(5), 'none');
});
console.log(`${pass} of ${n} passed`);
process.exit(pass === n ? 0 : 1);
