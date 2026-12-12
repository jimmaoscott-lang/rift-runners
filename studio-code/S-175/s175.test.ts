// S-175 test (Claude's, not copied into the Studio). Run from the Studio root:
//   node_modules/.bin/tsx tools/s175.test.ts        (copy this file into <studio>/tools/ first)
// Optional: WORDS_TS=<path to studio-code/S-175/w4l3-words.ts> checks the level's rows equal that file.
// CLIPS=1 also requires the new snd:oi and snd:aw clips (they are recorded in S-176).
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
const lv = L.LEVELS['w4-l3'];
const all = () => [...lv.realWords, ...lv.runes];
const TEAMS = ['oi', 'oy', 'aw', 'au'];

ok('Siren Reef exists and comes after The Mirror Shoals', () => {
  assert.ok(lv);
  assert.equal(lv.worldId, 'w4');
  assert.equal(lv.num, 3);
  assert.equal(lv.name, 'Siren Reef');
  assert.deepEqual(lv.vowels, TEAMS);
  assert.equal(lv.runeRate, 0.3);
  assert.deepEqual(L.LEVEL_ORDER.slice(-3), ['w4-l1', 'w4-l2', 'w4-l3']);
  assert.deepEqual(L.WORLDS.w4.levelIds, ['w4-l1', 'w4-l2', 'w4-l3']);
  assert.equal(L.LEVELS['w4-l2'].nextLevelId, 'w4-l3');
  assert.equal(lv.nextLevelId, undefined);
  assert.equal(lv.realWords.length, 59);
  assert.equal(lv.runes.length, 23);
  assert.ok(!lv.runes.some((e: any) => e.pattern === 'kn_wr'), 'no kn or wr runes');
  // Stand-in battle: The Mirror Shoals' map, towers, waves and health (until the World sitting).
  if (lv.backdropImage === L.LEVELS['w4-l2'].backdropImage) {
    assert.deepEqual(lv.waves, L.LEVELS['w4-l2'].waves);
    assert.deepEqual(lv.balance, L.LEVELS['w4-l2'].balance);
    assert.deepEqual(lv.pathUv, L.LEVELS['w4-l2'].pathUv);
  }
  assert.equal(lv.startCrystals, 580);
});
ok('every word: target tile, vowelSound, choices; no aw or au choice says short o', () => {
  const KN: Record<string, string> = { know: 'o_e', knee: 'e_e', kneel: 'e_e', knight: 'i_e', write: 'i_e' };
  for (const e of all()) {
    assert.equal(e.tiles.join(''), e.w, e.w);
    if (e.pattern === 'kn_wr') {
      assert.ok(['kn', 'wr'].includes(e.tiles[0]) && e.targetTileIdx === 0, e.w);
      assert.equal(e.vowelSound, KN[e.w], e.w);
    } else {
      assert.equal(e.tiles[e.targetTileIdx], e.pattern, e.w);
      assert.equal(e.vowelSound, e.pattern === 'oi' || e.pattern === 'oy' ? 'oi' : 'aw', e.w);
    }
    assert.equal(e.options.length, 2);
    assert.ok(!e.options.includes(e.w));
    if (e.pattern === 'aw' || e.pattern === 'au') {
      for (const o of e.options) assert.ok(!/^[^aeiou]*o[^aeiouwy]*$/.test(o), `${e.w}: ${o} is a short o choice`);
    }
  }
  if (process.env.WORDS_TS) {
    const src = fs.readFileSync(process.env.WORDS_TS, 'utf8');
    for (const e of all()) assert.ok(src.includes(`{ w: '${e.w}', kind: '${e.kind}'`), e.w);
  }
});
ok('rule cards for oi, oy, aw, au and silent k and w', () => {
  for (const [k, s, w] of [['oi', 'oi', 'coin'], ['oy', 'oi', 'boy'], ['aw', 'aw', 'saw'], ['au', 'aw', 'haul']]) {
    const r = L.getPatternRule(k);
    assert.equal(r.shortLabel, k);
    assert.equal(r.sound, s);
    assert.equal(r.word, w);
    assert.equal(r.ruleAudioId, `rule.${k}.v1`);
  }
  assert.match(L.getPatternRule('oy').ruleLine, /end of a word/);
  assert.match(L.getPatternRule('au').ruleLine, /middle of a word/);
  const k = L.getPatternRule('kn_wr');
  assert.equal(k.ruleAudioId, 'rule.kn_wr.v1');
  assert.match(k.ruleLine, /the k is silent/);
});
ok('tile sounds: oi and aw for the teams; kn says n, wr says r; vowel tiles of kn and wr words', () => {
  const key = (w: string, i: number) => {
    const e = all().find((x: any) => x.w === w);
    return A.tileSoundKey(e.tiles, i, { pattern: e.pattern, vowelSound: e.vowelSound, targetTileIdx: e.targetTileIdx });
  };
  assert.equal(key('coin', 1), 'oi');
  assert.equal(key('boy', 1), 'oi');
  assert.equal(key('oil', 0), 'oi');
  assert.equal(key('saw', 1), 'aw');
  assert.equal(key('haul', 1), 'aw');
  assert.equal(key('noise', 2), 'z');
  assert.equal(key('cause', 2), 'z');
  assert.equal(key('voice', 2), 's');
  assert.equal(key('sauce', 2), 's');
  assert.equal(key('know', 0), 'n');
  assert.equal(key('know', 1), 'o_e');
  assert.equal(key('knee', 1), 'e_e');
  assert.equal(key('knight', 1), 'i_e');
  assert.equal(key('knight', 2), 't');
  assert.equal(key('write', 0), 'r');
  assert.equal(key('write', 1), 'i_e');
  assert.equal(key('knot', 1), 'o');
  assert.equal(key('wreck', 2), 'ck');
  assert.equal(A.isSilentETile(['wr', 'i', 't', 'e'], 3, 'kn_wr'), true);
  assert.equal(A.isSilentETile(['n', 'oi', 'se'], 2, 'oi'), false);
  const man = JSON.parse(fs.readFileSync('public/assets/audio/words/manifest.json', 'utf8')).en;
  const missing = new Set<string>();
  for (const e of all()) e.tiles.forEach((_t: string, i: number) => {
    const k = A.tileSoundKey(e.tiles, i, { pattern: e.pattern, vowelSound: e.vowelSound, targetTileIdx: e.targetTileIdx });
    if ((k === 'oi' || k === 'aw') && !process.env.CLIPS) return;
    if (!man['snd:' + k]) missing.add(k);
  });
  // nt and nch have no clip (Test 88: no earlier word used them as tiles); S-177 splits them, and s177.test.ts checks every tile.
  assert.deepEqual([...missing].sort().filter((k) => !['lt', 'nch', 'nt'].includes(k)), []);
});
ok('inferWordPatterns: teams found; no earlier word gains a new pattern', () => {
  assert.ok(S.inferWordPatterns('coin').includes('oi'));
  assert.ok(S.inferWordPatterns('boy').includes('oy'));
  assert.ok(S.inferWordPatterns('saw').includes('aw'));
  assert.ok(S.inferWordPatterns('haul').includes('au'));
  assert.ok(S.inferWordPatterns('knot').includes('kn_wr'));
  for (const id of L.LEVEL_ORDER.filter((x: string) => x !== 'w4-l3')) {
    for (const e of [...L.LEVELS[id].realWords, ...L.LEVELS[id].runes]) {
      const got = S.inferWordPatterns(e.w, e.pattern);
      assert.ok(!got.some((k: string) => ['oi', 'oy', 'aw', 'au', 'kn_wr'].includes(k)), `${id} ${e.w}`);
    }
  }
});
function az(word: string, cons1: string, vRef: string, best: Array<[string, number]>, cons2?: string) {
  const ph: any[] = [{ p: cons1, score: 95, best: [{ p: cons1, score: 95 }] }, { p: vRef, score: best.find((b) => b[0] === vRef)?.[1] ?? 5, best: best.map(([p, score]) => ({ p, score })) }];
  if (cons2) ph.push({ p: cons2, score: 95, best: [{ p: cons2, score: 95 }] });
  return { status: 'Success', heard: word, word: { accuracy: 88, phonemes: ph } };
}
ok('speech: oi wants oi; aw and au want aw and take the cot vowel, never long o; kn and wr want the right vowel', () => {
  const sc = (res: any, w: string, pat: string, vs?: string, rune = false) =>
    S.scoreAzureWord(res, w, rune, { pattern: pat, grace: false, profile: null, spanishL1: false, vowelSound: vs }).outcome;
  assert.equal(sc(az('coin', 'k', 'ɔɪ', [['ɔɪ', 92]], 'n'), 'coin', 'oi', 'oi'), 'match');
  assert.equal(sc(az('cone', 'k', 'ɔɪ', [['oʊ', 96], ['ɔɪ', 10]], 'n'), 'coin', 'oi', 'oi'), 'miss');
  assert.equal(sc(az('toy', 't', 'ɔɪ', [['ɔɪ', 90]]), 'toy', 'oy', 'oi'), 'match');
  assert.equal(sc(az('toe', 't', 'ɔɪ', [['oʊ', 95], ['ɔɪ', 9]]), 'toy', 'oy', 'oi'), 'miss');
  assert.equal(sc(az('law', 'l', 'ɔ', [['ɔ', 91]]), 'law', 'aw', 'aw'), 'match');
  assert.equal(sc(az('law', 'l', 'ɔ', [['ɑ', 94], ['ɔ', 40]]), 'law', 'aw', 'aw'), 'match'); // caught and cot alike
  assert.equal(sc(az('low', 'l', 'ɔ', [['oʊ', 96], ['ɔ', 8]]), 'law', 'aw', 'aw'), 'miss');
  assert.equal(sc(az('haul', 'h', 'ɔ', [['ɔ', 88]], 'l'), 'haul', 'au', 'aw'), 'match');
  assert.equal(sc(az('howl', 'h', 'ɔ', [['aʊ', 95], ['ɔ', 10]], 'l'), 'haul', 'au', 'aw'), 'miss');
  // Rune where Azure's dictionary guessed another vowel: the team's sound passes.
  assert.equal(sc(az('vaul', 'v', 'aʊ', [['ɔ', 90], ['aʊ', 20]], 'l'), 'vaul', 'au', 'aw', true), 'match');
  assert.equal(sc(az('foit', 'f', 'oʊ', [['ɔɪ', 88], ['oʊ', 15]], 't'), 'foit', 'oi', 'oi', true), 'match');
  // kn and wr: know wants long o (not the short o of knot), knight long i, wrap short a.
  assert.equal(sc(az('know', 'n', 'oʊ', [['oʊ', 92]]), 'know', 'kn_wr', 'o_e'), 'match');
  assert.equal(sc(az('knaw', 'n', 'oʊ', [['ɑ', 96], ['oʊ', 9]]), 'know', 'kn_wr', 'o_e'), 'miss');
  assert.equal(sc(az('knight', 'n', 'aɪ', [['aɪ', 90]], 't'), 'knight', 'kn_wr', 'i_e'), 'match');
  assert.equal(sc(az('knit', 'n', 'aɪ', [['ɪ', 96], ['aɪ', 10]], 't'), 'knight', 'kn_wr', 'i_e'), 'miss');
  assert.equal(sc(az('wrap', 'ɹ', 'æ', [['æ', 90]], 'p'), 'wrap', 'kn_wr'), 'match');
  assert.equal(sc(az('knot', 'n', 'ɑ', [['ɑ', 90]], 't'), 'knot', 'kn_wr'), 'match');
});
ok('voice checks, lock colors and Spanish tips exist; every word has a gloss; captions', () => {
  for (const k of [...TEAMS, 'kn_wr']) {
    const t = E.getSpanishRuleTip(k);
    assert.ok(t && t.tipEs && t.bridgeEs, k);
  }
  const g = E.getWordGloss('cause');
  assert.equal(g.es, 'causa');
  assert.equal(g.cognate, true);
  for (const e of lv.realWords) assert.ok(E.WORD_GLOSSES[e.w]?.enDef, e.w);
  for (const id of ['w4-l03-open-v1-1', 'w4-l03-vic-v1-1', 'w4-l03-def-v1-1']) assert.ok(E.SPANISH_CUTSCENE_CAPTIONS[id], id);
});
console.log(`${n} of ${n} passed`);
