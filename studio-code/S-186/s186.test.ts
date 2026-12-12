// S-186 test (Claude's, not copied into the Studio). Run from the Studio root:
//   node_modules/.bin/tsx tools/s186.test.ts        (copy this file into <studio>/tools/ first)
// Optional: WORDS_TS=<path to studio-code/S-186/w4l4-words.ts> checks the level's rows equal that file.
// CLIPS=1 also requires the new snd:oo_book clip (recorded in S-188).
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const L: any = await import('../src/data/level1');
const S: any = await import('../src/lib/speech');
const A: any = await import('../src/lib/audio');
const E: any = await import('../src/data/ellSpanish');
let n = 0;
function ok(name: string, fn: () => void) { fn(); n++; console.log('PASS ' + name); }
const lv = L.LEVELS['w4-l4'];
const all = () => [...lv.realWords, ...lv.runes];
const get = (w: string) => all().find((e: any) => e.w === w);
const BOOK = ['good', 'look', 'took', 'book', 'foot', 'wood', 'cook', 'stood', 'hood', 'wool', 'shook'];

ok('Barnacle Wreck exists and comes after Siren Reef; stand-in battle is Siren Reef', () => {
  assert.ok(lv);
  assert.equal(lv.worldId, 'w4');
  assert.equal(lv.num, 4);
  assert.equal(lv.name, 'Barnacle Wreck');
  assert.deepEqual(lv.vowels, ['oo', 'ew', 'ue']);
  assert.equal(lv.runeRate, 0.32);
  assert.deepEqual(L.LEVEL_ORDER.slice(-4), ['w4-l1', 'w4-l2', 'w4-l3', 'w4-l4']);
  assert.deepEqual(L.WORLDS.w4.levelIds, ['w4-l1', 'w4-l2', 'w4-l3', 'w4-l4']);
  assert.equal(L.LEVELS['w4-l3'].nextLevelId, 'w4-l4');
  assert.equal(lv.nextLevelId, undefined);
  assert.equal(lv.realWords.length, 60);
  assert.equal(lv.runes.length, 24);
  const sr = L.LEVELS['w4-l3'];
  if (lv.backdropImage === sr.backdropImage) {
    assert.deepEqual(lv.waves, sr.waves);
    assert.deepEqual(lv.balance, sr.balance);
    assert.deepEqual(lv.pathUv, sr.pathUv);
    assert.deepEqual(lv.extraPathsUv, sr.extraPathsUv);
    assert.deepEqual(lv.defenders, sr.defenders);
  }
  assert.equal(lv.startCrystals, 580);
});
ok('every word: tiles spell it, target tile holds the team, vowelSound, two choices', () => {
  for (const e of all()) {
    assert.equal(e.tiles.join(''), e.w, e.w);
    const team = e.pattern === 'ea_short' ? 'ea' : e.pattern;
    assert.equal(e.tiles[e.targetTileIdx], team, e.w);
    const want = e.pattern === 'ea_short' ? 'e' : BOOK.includes(e.w) ? 'oo_book' : ['few', 'cue', 'hue'].includes(e.w) ? 'u_e'
      : ['oo', 'ew', 'ue'].includes(e.pattern) ? 'u_e_oo' : undefined;
    assert.equal(e.vowelSound, want, e.w);
    assert.equal(e.options.length, 2);
    assert.ok(!e.options.includes(e.w));
    // never two oo spellings that differ only in which oo sound (only the b/v swap sets keep oo)
    if (e.pattern === 'oo') for (const o of e.options) assert.ok(!o.includes('oo') || o === 'v' + e.w.slice(1) || o === 'vl' + e.w.slice(2), `${e.w}: ${o}`);
  }
  assert.equal(lv.realWords.filter((e: any) => e.vowelSound === 'oo_book').length, 11);
  assert.ok(!lv.runes.some((e: any) => e.pattern === 'ea_short'), 'no ea runes');
  for (const e of lv.runes.filter((x: any) => x.pattern === 'oo')) assert.equal(e.vowelSound, 'u_e_oo', e.w);
  if (process.env.WORDS_TS) {
    const src = fs.readFileSync(process.env.WORDS_TS, 'utf8');
    for (const e of all()) assert.ok(src.includes(`{ w: '${e.w}', kind: '${e.kind}'`), e.w);
  }
});
ok('rule cards for oo, ew, ue and ea as in head', () => {
  const oo = L.getPatternRule('oo');
  assert.equal(oo.ruleAudioId, 'rule.oo.v1');
  assert.match(oo.ruleLine, /moon.*book.*try the other/);
  for (const [k, w] of [['ew', 'new'], ['ue', 'true']]) {
    const r = L.getPatternRule(k);
    assert.equal(r.shortLabel, k);
    assert.equal(r.sound, 'u_e_oo');
    assert.equal(r.word, w);
    assert.equal(r.ruleAudioId, `rule.${k}.v1`);
    assert.match(r.ruleLine, /yoo/);
  }
  const ea = L.getPatternRule('ea_short');
  assert.equal(ea.ruleAudioId, 'rule.ea_short.v1');
  assert.equal(ea.sound, 'e');
  assert.equal(ea.word, 'head');
  // the long e card is unchanged
  assert.equal(L.getPatternRule('ea').ruleAudioId, 'rule.ea.v1');
});
ok('tile sounds: moon, book and yoo; kn says n; news ends in z; groove ends in v; ea says short e', () => {
  const key = (w: string, i: number) => {
    const e = get(w);
    return A.tileSoundKey(e.tiles, i, { pattern: e.pattern, vowelSound: e.vowelSound, targetTileIdx: e.targetTileIdx });
  };
  assert.equal(key('moon', 1), 'u_e_oo');
  assert.equal(key('book', 1), 'oo_book');
  assert.equal(key('shook', 0), 'sh');
  assert.equal(key('new', 1), 'u_e_oo');
  assert.equal(key('few', 1), 'u_e');
  assert.equal(key('cue', 1), 'u_e');
  assert.equal(key('true', 1), 'u_e_oo');
  assert.equal(key('knew', 0), 'n');
  assert.equal(key('news', 2), 'z');
  assert.equal(key('groove', 2), 'v');
  assert.equal(key('head', 1), 'e');
  assert.deepEqual([0, 1, 2, 3].map((i) => key('health', i)), ['h', 'e', 'l', 'th']);
  assert.deepEqual([0, 1, 2, 3].map((i) => key('meant', i)), ['m', 'e', 'n', 't']);
  assert.equal(key('hoosh', 1), 'u_e_oo');
  assert.equal(key('thoist', 1), 'oi');
  assert.equal(key('glaim', 1), 'a_e');
  const man = JSON.parse(fs.readFileSync('public/assets/audio/words/manifest.json', 'utf8')).en;
  const missing = new Set<string>();
  for (const id of L.LEVEL_ORDER) for (const e of [...(L.LEVELS[id].realWords || []), ...(L.LEVELS[id].runes || [])]) (e.tiles || []).forEach((_t: string, i: number) => {
    if (A.isSilentETile(e.tiles, i, String(e.pattern))) return;
    let k = A.tileSoundKey(e.tiles, i, { pattern: e.pattern, vowelSound: e.vowelSound, targetTileIdx: e.targetTileIdx });
    k = k === 'll' ? 'l' : k === 'ss' ? 's' : k === 'ff' ? 'f' : k === 'zz' ? 'z' : k;
    if (k === 'oo_book' && !process.env.CLIPS) return;
    if (!man['snd:' + k]) missing.add(`${id}:${e.w}:${k}`);
  });
  assert.deepEqual([...missing], []);
});
ok('inferWordPatterns: teams found; ea_short words are not long ea; no earlier word gains a new pattern', () => {
  assert.ok(S.inferWordPatterns('moon', 'oo').includes('oo'));
  assert.ok(S.inferWordPatterns('new', 'ew').includes('ew'));
  assert.ok(!S.inferWordPatterns('new', 'ew').includes('e'));
  assert.ok(S.inferWordPatterns('blue', 'ue').includes('ue'));
  assert.ok(!S.inferWordPatterns('head', 'ea_short').includes('ea'));
  assert.ok(S.inferWordPatterns('heat', 'ea').includes('ea'));
  for (const id of L.LEVEL_ORDER.filter((x: string) => x !== 'w4-l4')) {
    for (const e of [...(L.LEVELS[id].realWords || []), ...(L.LEVELS[id].runes || [])]) {
      const got = S.inferWordPatterns(e.w, e.pattern);
      assert.ok(!got.some((k: string) => ['oo', 'ew', 'ue', 'ea_short'].includes(k)), `${id} ${e.w}`);
    }
  }
});
function az(word: string, cons1: string, vRef: string, best: Array<[string, number]>, cons2?: string) {
  const ph: any[] = [{ p: cons1, score: 95, best: [{ p: cons1, score: 95 }] }, { p: vRef, score: best.find((b) => b[0] === vRef)?.[1] ?? 5, best: best.map(([p, score]) => ({ p, score })) }];
  if (cons2) ph.push({ p: cons2, score: 95, best: [{ p: cons2, score: 95 }] });
  return { status: 'Success', heard: word, word: { accuracy: 88, phonemes: ph } };
}
ok('speech: oo takes either oo sound, never long or short o; ew and ue take oo or yoo; ea in head wants short e', () => {
  const sc = (res: any, w: string, pat: string, vs?: string, rune = false, spanishL1 = false) =>
    S.scoreAzureWord(res, w, rune, { pattern: pat, grace: false, profile: null, spanishL1, vowelSound: vs }).outcome;
  // book: the book sound, or the moon sound (an accent, or a Spanish speaker) passes; boke and bock miss.
  assert.equal(sc(az('book', 'b', 'ʊ', [['ʊ', 92]], 'k'), 'book', 'oo', 'oo_book'), 'match');
  assert.equal(sc(az('book', 'b', 'ʊ', [['u', 95], ['ʊ', 30]], 'k'), 'book', 'oo', 'oo_book'), 'match');
  assert.equal(sc(az('book', 'b', 'ʊ', [['u', 95], ['ʊ', 30]], 'k'), 'book', 'oo', 'oo_book', false, true), 'match');
  assert.equal(sc(az('boke', 'b', 'ʊ', [['oʊ', 96], ['ʊ', 8]], 'k'), 'book', 'oo', 'oo_book'), 'miss');
  assert.equal(sc(az('bock', 'b', 'ʊ', [['ɑ', 96], ['ʊ', 8]], 'k'), 'book', 'oo', 'oo_book'), 'miss');
  // roof and room: the moon sound or the book sound pass; long o misses.
  assert.equal(sc(az('roof', 'ɹ', 'u', [['u', 93]], 'f'), 'roof', 'oo', 'u_e_oo'), 'match');
  assert.equal(sc(az('roof', 'ɹ', 'u', [['ʊ', 95], ['u', 40]], 'f'), 'roof', 'oo', 'u_e_oo'), 'match');
  assert.equal(sc(az('rofe', 'ɹ', 'u', [['oʊ', 96], ['u', 8]], 'f'), 'roof', 'oo', 'u_e_oo'), 'miss');
  // A rune where Azure guessed the book sound: the moon sound passes.
  assert.equal(sc(az('hoosh', 'h', 'ʊ', [['u', 90], ['ʊ', 30]], 'ʃ'), 'hoosh', 'oo', 'u_e_oo', true), 'match');
  // ew and ue: oo or yoo (Azure's yoo comes as ju, scored as u); long o misses.
  assert.equal(sc(az('new', 'n', 'u', [['u', 92]]), 'new', 'ew', 'u_e_oo'), 'match');
  assert.equal(sc(az('new', 'n', 'ju', [['ju', 90]]), 'new', 'ew', 'u_e_oo'), 'match');
  assert.equal(sc(az('few', 'f', 'ju', [['ju', 91]]), 'few', 'ew', 'u_e'), 'match');
  assert.equal(sc(az('grow', 'ɡ', 'u', [['oʊ', 96], ['u', 7]]), 'grew', 'ew', 'u_e_oo'), 'miss');
  assert.equal(sc(az('blue', 'b', 'u', [['u', 92]]), 'blue', 'ue', 'u_e_oo'), 'match');
  assert.equal(sc(az('blow', 'b', 'u', [['oʊ', 96], ['u', 7]]), 'blue', 'ue', 'u_e_oo'), 'miss');
  assert.equal(sc(az('snew', 's', 'ɛ', [['u', 88], ['ɛ', 20]]), 'snew', 'ew', 'u_e_oo', true), 'match');
  // head wants short e; heed (long e) misses. The long ea words still want long e.
  assert.equal(sc(az('head', 'h', 'ɛ', [['ɛ', 92]], 'd'), 'head', 'ea_short', 'e'), 'match');
  assert.equal(sc(az('heed', 'h', 'ɛ', [['i', 96], ['ɛ', 8]], 'd'), 'head', 'ea_short', 'e'), 'miss');
  assert.equal(sc(az('heat', 'h', 'i', [['i', 92]], 't'), 'heat', 'ea', 'e_e'), 'match');
  assert.equal(sc(az('het', 'h', 'i', [['ɛ', 96], ['i', 8]], 't'), 'heat', 'ea', 'e_e'), 'miss');
});
ok('voice checks, lock colors and Spanish tips exist; every word has a gloss; captions', () => {
  for (const k of ['oo', 'ew', 'ue', 'ea_short']) {
    const t = E.getSpanishRuleTip(k);
    assert.ok(t && t.tipEs && t.bridgeEs, k);
  }
  for (const e of lv.realWords) assert.ok(E.WORD_GLOSSES[e.w]?.enDef && E.WORD_GLOSSES[e.w].es === e.es, e.w);
  for (const id of ['w4-l04-open-v1-1', 'w4-l04-vic-v1-1', 'w4-l04-def-v1-1']) assert.ok(E.SPANISH_CUTSCENE_CAPTIONS[id], id);
  const src = fs.readFileSync('src/components/QuickVoiceCheckModal.tsx', 'utf8');
  for (const k of ['oo', 'ew', 'ue', 'ea_short']) assert.ok(src.includes(`  ${k}: {\n    label:`), k);
  const hud = fs.readFileSync('src/components/BattleHUD.tsx', 'utf8');
  for (const k of ['oo', 'ew', 'ue']) assert.ok(hud.includes(`  ${k}: LOCK_STYLE_PALETTE[`), k);
});
console.log(`${n} of ${n} passed`);
