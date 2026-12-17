// S-266 test (Claude's, not copied into the Studio). Run from the Studio root:
//   node_modules/.bin/tsx tools/s266.test.mts        (copy this file into <studio>/tools/ first)
// WORDS_TS=<path to the w5l4 words file made by tools/studio-tests/w5l4_list.py --ts> checks the level's rows equal that file.
// CLIPS=1 also requires a clip for every word, choice, partner and voice-fit word, and the four rule lines (S-267).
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
const lv = L.LEVELS['w5-l4'];
const all = () => [...lv.realWords, ...lv.runes];
const get = (w: string) => all().find((e: any) => e.w === w);
const KEYS = ['air', 'are', 'ear', 'eer'];
const NEW_PAT = new Set(KEYS);

ok('Charger Ridge follows Obsidian Hall and borrows its battle until the World sitting', () => {
  const g = L.LEVELS['w5-l3'];
  assert.equal(lv.worldId, 'w5'); assert.equal(lv.num, 4); assert.equal(lv.name, 'Charger Ridge');
  assert.deepEqual(lv.vowels, KEYS); assert.equal(lv.runeRate, 0.32);
  assert.equal(g.nextLevelId, 'w5-l4'); assert.equal(lv.nextLevelId, undefined);
  assert.deepEqual(L.LEVEL_ORDER.slice(-2), ['w5-l3', 'w5-l4']);
  assert.deepEqual(L.WORLDS.w5.levelIds, ['w5-l1', 'w5-l2', 'w5-l3', 'w5-l4']);
  assert.equal(lv.realWords.length, 58); assert.equal(lv.runes.length, 24);
  if (lv.backdropImage === g.backdropImage) {
    for (const k of ['waves', 'balance', 'pathUv', 'defenders', 'startCrystals', 'lockedSpecs']) assert.deepEqual(lv[k], g[k], k);
  }
});
ok('every word: tiles spell it, the lock tile is the target, two choices that never sound like it; rear is gone', () => {
  const pool = new Set(all().map((e: any) => e.w));
  assert.ok(!pool.has('rear'));
  const key = (w: string) => w.replace(/oar|ore/g, 'or').replace(/air|are/g, 'AIR').replace(/ear|eer/g, 'EAR');
  const homophones = [['hair', 'hare'], ['fair', 'fare'], ['flair', 'flare'], ['stair', 'stare'], ['dear', 'deer'], ['shear', 'sheer'], ['pair', 'pear'], ['bare', 'bear'], ['peer', 'pier']];
  for (const e of all()) {
    assert.equal(e.tiles.join(''), e.w, e.w);
    if (NEW_PAT.has(e.pattern)) {
      assert.equal(e.tiles[e.targetTileIdx], e.pattern, e.w);
      assert.equal(e.vowelSound, ['air', 'are'].includes(e.pattern) ? 'air' : 'ear', e.w);
    }
    assert.equal(new Set(e.options).size, 2, e.w);
    for (const o of e.options) {
      assert.notEqual(o, e.w, e.w);
      if (NEW_PAT.has(e.pattern)) {
        // the swap sets (sh/ch, b/v) differ by a consonant; every other choice differs in the vowel sound
        const swap = ['shair', 'chare', 'chear', 'sheer', 'cheer', 'vare', 'veard', 'chur', 'shore', 'shor', 'char', 'bore', 'bard'].includes(o);
        if (!swap) assert.notEqual(key(o), key(e.w), `${e.w}: ${o} sounds the same`);
      }
      if (e.kind === 'rune') assert.ok(!pool.has(o), `${e.w}: ${o}`);
    }
    for (const [a, b] of homophones) if (e.w === a) assert.ok(!e.options.includes(b), `${a} offered ${b}`);
    if (e.kind === 'rune') { assert.equal(e.azureRef, e.w); assert.notEqual(e.pattern, 'ear'); }
  }
  const by = (p: string) => lv.realWords.filter((e: any) => e.pattern === p).length;
  assert.deepEqual([by('air'), by('are'), by('ear'), by('eer')], [8, 15, 11, 7]);
  assert.equal(lv.runes.filter((e: any) => e.pattern === 'ear').length, 0);
  if (process.env.WORDS_TS) {
    const rows = fs.readFileSync(process.env.WORDS_TS, 'utf8').split('\n').filter((l) => l.startsWith('  { w:'));
    assert.equal(rows.length, 82);
    const src = fs.readFileSync('src/data/level1.ts', 'utf8');
    for (const r of rows) assert.ok(src.includes(r + '\n'), r.slice(0, 40));
  }
});
ok('four rule cards with key words chair, care, near, deer', () => {
  for (const [k, w, id, sound] of [['air', 'chair', 'rule.air.v1', 'air'], ['are', 'care', 'rule.are.v1', 'air'], ['ear', 'near', 'rule.ear.v1', 'ear'], ['eer', 'deer', 'rule.eer.v1', 'ear']]) {
    const r = L.getPatternRule(k);
    assert.equal(r.ruleAudioId, id); assert.equal(r.word, w); assert.equal(r.shortLabel, k); assert.equal(r.sound, sound);
    assert.ok(get(w), w);
    assert.ok(fs.readFileSync('src/components/SoundRuleModal.tsx', 'utf8').includes(`pattern === '${k}'`));
    assert.ok(E.getSpanishRuleTip(k)?.tipEs && E.getSpanishRuleTip(k)?.bridgeEs, k);
    assert.ok(fs.readFileSync('src/components/QuickVoiceCheckModal.tsx', 'utf8').includes(`  ${k}: {\n    label:`), k);
    assert.ok(fs.readFileSync('src/components/BattleHUD.tsx', 'utf8').includes(`  ${k}: LOCK_STYLE_PALETTE[`), k);
  }
  assert.ok(L.getPatternRule('air').ruleLine.endsWith('air and are say the same sound.'));
  assert.ok(L.getPatternRule('eer').ruleLine.endsWith('ear and eer say the same sound.'));
  assert.ok(L.getPatternRule('ear').ruleLine.includes('often'));
});
ok('tile sounds: air and are play snd:air, ear and eer play snd:ear; review words keep their own', () => {
  const key = (w: string) => { const e = get(w); return e.tiles.map((_: string, i: number) => A.tileSoundKey(e.tiles, i, { pattern: e.pattern, vowelSound: e.vowelSound, targetTileIdx: e.targetTileIdx })); };
  assert.deepEqual(key('chair'), ['ch', 'air']); assert.deepEqual(key('care'), ['c', 'air']); assert.deepEqual(key('square'), ['squ', 'air']);
  assert.deepEqual(key('near'), ['n', 'ear']); assert.deepEqual(key('cheer'), ['ch', 'ear']); assert.deepEqual(key('beard'), ['b', 'ear', 'd']);
  assert.deepEqual(key('air'), ['air']); assert.deepEqual(key('farm'), ['f', 'ar', 'm']); assert.deepEqual(key('bird'), ['b', 'er', 'd']); assert.deepEqual(key('warm'), ['w', 'or', 'm']);
  const man = JSON.parse(fs.readFileSync('public/assets/audio/words/manifest.json', 'utf8')).en;
  const missing = new Set<string>();
  for (const e of all()) e.tiles.forEach((_t: string, i: number) => {
    let k = A.tileSoundKey(e.tiles, i, { pattern: e.pattern, vowelSound: e.vowelSound, targetTileIdx: e.targetTileIdx });
    k = k === 'll' ? 'l' : k === 'ss' ? 's' : k === 'ff' ? 'f' : k === 'zz' ? 'z' : k;
    if (!man['snd:' + k]) missing.add(k);
  });
  // snd:air and snd:ear are the two new sound clips (S-267)
  assert.deepEqual([...missing].filter((k) => !['air', 'ear'].includes(k)), []);
  if (process.env.CLIPS) {
    assert.deepEqual([...missing], []);
    const need = new Set<string>();
    for (const e of all()) for (const w of [e.w, ...e.options]) if (!man[w]) need.add(w);
    for (const w of Object.values(T.AIR_EAR_PARTNERS) as string[]) if (!man[w]) need.add(w);
    for (const w of ['chair', 'cheer', 'share', 'sheer', 'dear', 'dare']) if (!man[w]) need.add(w);
    assert.deepEqual([...need], []);
    for (const id of ['rule.air.v1', 'rule.are.v1', 'rule.ear.v1', 'rule.eer.v1']) {
      const ui = JSON.parse(fs.readFileSync('public/assets/audio/ui/manifest.json', 'utf8')).en;
      assert.ok(ui[id], id);
    }
  }
});
ok('inferWordPatterns: the four patterns get no vowel team or short-vowel key; no earlier word changes', () => {
  for (const [w, p] of [['chair', 'air'], ['care', 'are'], ['near', 'ear'], ['deer', 'eer'], ['beard', 'ear'], ['clear', 'ear']]) {
    const k = S.inferWordPatterns(w, p);
    assert.ok(k.includes(p), w);
    for (const bad of ['ai', 'ea', 'ee', 'a', 'e', 'a_e', 'e_e']) assert.ok(!k.includes(bad), `${w} ${bad}`);
  }
  for (const id of L.LEVEL_ORDER.filter((x: string) => x !== 'w5-l4')) {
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
  const e = get(w) || { pattern: 'air', vowelSound: 'air' };
  return S.scoreAzureWord(res, w, rune, { pattern: e.pattern, grace: false, profile: null, spanishL1, vowelSound: e.vowelSound });
};
ok('speech: air and are want the air sound; the ear sound is a miss that names ear', () => {
  for (const w of ['chair', 'care', 'stair', 'square']) {
    const on = w === 'chair' ? ['ch'] : ['c'];
    for (const v of ['ɛ', 'ɛɹ', 'e', 'eɪ', 'æ']) assert.equal(sc(az(w, on, v, [[v, 93]]), w).outcome, 'match', w + ' ' + v);
    const ear = sc(az('x', on, 'ɛ', [['ɪɹ', 96], ['ɛ', 8]]), w);
    assert.equal(ear.outcome, 'miss', w); assert.equal(ear.diagnostic.expected, get(w).pattern); assert.equal(ear.diagnostic.heard, 'ear');
    const ar = sc(az('x', on, 'ɛ', [['ɑɹ', 96], ['ɛ', 8]]), w);
    assert.equal(ar.outcome, 'miss', w + ' ar');
    const er = sc(az('x', on, 'ɛ', [['ɝ', 96], ['ɛ', 8]]), w);
    assert.equal(er.outcome, 'miss', w + ' er');
  }
});
ok('speech: ear and eer want the ear sound; the air sound is a miss that names air', () => {
  for (const w of ['near', 'dear', 'deer', 'cheer', 'beard']) {
    const on = ['n'];
    for (const v of ['ɪ', 'ɪɹ', 'i', 'iɹ']) assert.equal(sc(az(w, on, v, [[v, 93]]), w).outcome, 'match', w + ' ' + v);
    const air = sc(az('x', on, 'ɪ', [['ɛɹ', 96], ['ɪ', 8]]), w);
    assert.equal(air.outcome, 'miss', w); assert.equal(air.diagnostic.heard, 'air');
    const short = sc(az('x', on, 'ɪ', [['ɛ', 90], ['ɪ', 40]]), w);
    assert.equal(short.outcome, 'miss', w + ' short e even with ɪ a close second');
  }
});
ok('speech: runes follow the same two sounds, and a close second never rescues the wrong family', () => {
  for (const w of ['pairf', 'slare', 'glairl']) assert.equal(sc(az(w, ['p'], 'ɛ', [['ɛ', 92]], ['f']), w, false, true).outcome, 'match', w);
  for (const w of ['cheerf', 'steern']) assert.equal(sc(az(w, ['ch'], 'ɪ', [['ɪ', 92]], ['f']), w, false, true).outcome, 'match', w);
  // Azure's dictionary may guess another vowel for a made-up word (eɪ here); then the sound heard decides.
  assert.equal(sc(az('x', ['p'], 'eɪ', [['ɛɹ', 90], ['eɪ', 30]], ['f']), 'pairf', false, true).outcome, 'match', 'pairf said pairf');
  assert.equal(sc(az('x', ['p'], 'eɪ', [['ɪɹ', 96], ['ɛ', 60]], ['f']), 'pairf', false, true).outcome, 'miss', 'pairf said peerf');
  assert.equal(sc(az('x', ['ch'], 'eɪ', [['ɛɹ', 96], ['ɪ', 60]], ['f']), 'cheerf', false, true).outcome, 'miss', 'cheerf said chairf');
  assert.equal(sc(az('x', ['ch'], 'eɪ', [['ɪɹ', 90], ['eɪ', 30]], ['f']), 'cheerf', false, true).outcome, 'match', 'cheerf said cheerf');
});
ok('Spanish voice fit: a clear vowel of the other sound goes to the tap check; fit off is a plain miss that names the sound', () => {
  for (const [w, v, ref] of [['chair', 'ɪ', 'ɛ'], ['share', 'ɪ', 'ɛ'], ['dear', 'ɛ', 'ɪ'], ['cheer', 'ɛ', 'ɪ']]) {
    const e = get(w);
    const fit = sc(az('x', ['ch'], ref, [[v, 96], [ref, 8]]), w, true);
    const off = sc(az('x', ['ch'], ref, [[v, 96], [ref, 8]]), w, false);
    assert.equal(off.outcome, 'miss', w);
    assert.notEqual(off.diagnostic?.heard, 'clear vowel', w);
    assert.equal(fit.outcome, 'miss', w); assert.equal(fit.diagnostic.heard, 'clear vowel', w);
    const tc = T.decideTapCheck({ target: w, pattern: e.pattern, partner: T.AIR_EAR_PARTNERS[w], spanishL1: true, fitScore: fit, taughtPatterns: KEYS });
    assert.deepEqual(tc && [tc.reason, tc.partner], ['r_vowel', T.AIR_EAR_PARTNERS[w]], w);
  }
  const partners = new Set(Object.values(T.AIR_EAR_PARTNERS) as string[]);
  for (const w of partners) assert.ok(T.TAP_CHECK_PARTNERS.includes(w), w);
  for (const e of lv.realWords.filter((x: any) => NEW_PAT.has(x.pattern))) {
    const p = T.AIR_EAR_PARTNERS[e.w];
    assert.ok(p && p !== e.w, e.w);
    const key = (w: string) => w.replace(/air|are/g, 'AIR').replace(/ear|eer/g, 'EAR');
    assert.notEqual(key(p), key(e.w), `${e.w} partner ${p} sounds the same`);
  }
});
ok('earlier levels score the same: ar, or, er, ore and w words still decide as before', () => {
  const sc2 = (res: any, w: string, pattern: string, vowelSound: string) => S.scoreAzureWord(res, w, false, { pattern, grace: false, profile: null, spanishL1: false, vowelSound });
  assert.equal(sc2(az('farm', ['f'], 'ɑɹ', [['ɑɹ', 93]], ['m']), 'farm', 'ar', 'ar').outcome, 'match');
  assert.equal(sc2(az('x', ['f'], 'ɑɹ', [['ɔɹ', 96], ['ɑɹ', 8]], ['m']), 'farm', 'ar', 'ar').outcome, 'miss');
  assert.equal(sc2(az('bird', ['b'], 'ɝ', [['ɝ', 93]], ['d']), 'bird', 'ir', 'er').outcome, 'match');
  assert.equal(sc2(az('more', ['m'], 'ɔɹ', [['ɔɹ', 93]]), 'more', 'ore', 'or').outcome, 'match');
  assert.equal(sc2(az('x', ['m'], 'ɔɹ', [['ɑɹ', 96], ['ɔɹ', 8]]), 'more', 'ore', 'or').outcome, 'miss');
});
ok('glosses, captions and World 5 reading extras', () => {
  for (const e of lv.realWords) assert.ok(E.WORD_GLOSSES[e.w]?.enDef && E.WORD_GLOSSES[e.w].es === e.es, e.w);
  for (const id of ['w5-l04-open-v1-1', 'w5-l04-vic-v1-1', 'w5-l04-def-v1-1']) assert.ok(E.SPANISH_CUTSCENE_CAPTIONS[id], id);
  const r = X.getReadingExtrasRule(lv);
  assert.deepEqual([r.orders, r.scouts, r.cards], [true, true, 5]);
});
console.log(`${pass} of ${n} passed`);
process.exit(pass === n ? 0 : 1);
