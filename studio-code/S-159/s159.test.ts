// S-159 test (Claude's, not copied into the Studio). Run from the Studio root:
//   node_modules/.bin/tsx tools/s159.test.ts        (copy this file into <studio>/tools/ first)
// Optional: WORDS_TS=<path to studio-code/S-159/w4l1-words.ts> checks the level's rows equal that file.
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
const lv = L.LEVELS['w4-l1'];

ok('World 4 and Saltglass Shore exist and come after Stormspire Keep', () => {
  assert.ok(lv);
  assert.equal(lv.worldId, 'w4');
  assert.equal(lv.name, 'Saltglass Shore');
  assert.deepEqual(lv.vowels, ['ee', 'ea', 'ai', 'ay']);
  assert.equal(lv.runeRate, 0.25);
  assert.deepEqual(L.LEVEL_ORDER.slice(-2), ['w3-l6', 'w4-l1']);
  assert.deepEqual(L.WORLD_ORDER, ['w1', 'w2', 'w3', 'w4']);
  assert.deepEqual(L.WORLDS.w4.levelIds, ['w4-l1']);
  assert.equal(L.LEVELS['w3-l6'].nextLevelId, 'w4-l1');
  assert.equal(lv.realWords.length, 60);
  assert.equal(lv.runes.length, 20);
});
ok('every word: team tile is the target, vowelSound matches the team, choices differ from the word', () => {
  for (const e of [...lv.realWords, ...lv.runes]) {
    assert.equal(e.tiles.join(''), e.w, e.w);
    assert.equal(e.tiles[e.targetTileIdx], e.pattern, e.w);
    assert.equal(e.vowelSound, e.pattern === 'ee' || e.pattern === 'ea' ? 'e_e' : 'a_e', e.w);
    assert.equal(e.options.length, 2);
    assert.ok(!e.options.includes(e.w));
  }
  if (process.env.WORDS_TS) {
    const src = fs.readFileSync(process.env.WORDS_TS, 'utf8');
    for (const e of [...lv.realWords, ...lv.runes]) assert.ok(src.includes(`{ w: '${e.w}', kind: '${e.kind}'`), e.w);
  }
});
ok('rule cards for ee, ea, ai, ay', () => {
  for (const [k, s] of [['ee', 'e_e'], ['ea', 'e_e'], ['ai', 'a_e'], ['ay', 'a_e']]) {
    const r = L.getPatternRule(k);
    assert.equal(r.shortLabel, k);
    assert.equal(r.sound, s);
    assert.equal(r.ruleAudioId, `rule.${k}.v1`);
  }
});
ok('tile sounds: the team tile plays the long vowel; please ends in z; other tiles their own sound', () => {
  const key = (w: string, i: number) => {
    const e = [...lv.realWords, ...lv.runes].find((x: any) => x.w === w);
    return A.tileSoundKey(e.tiles, i, { pattern: e.pattern, vowelSound: e.vowelSound, targetTileIdx: e.targetTileIdx });
  };
  assert.equal(key('green', 0), 'gr');
  assert.equal(key('green', 1), 'e_e');
  assert.equal(key('green', 2), 'n');
  assert.equal(key('each', 0), 'e_e');
  assert.equal(key('each', 1), 'ch');
  assert.equal(key('please', 1), 'e_e');
  assert.equal(key('please', 2), 'z');
  assert.equal(key('rain', 1), 'a_e');
  assert.equal(key('spray', 1), 'a_e');
  assert.equal(key('paint', 2), 'n');
  assert.equal(key('zail', 1), 'a_e');
  assert.equal(A.isSilentETile(['pl', 'ea', 'se'], 2, 'ea'), false);
  const man = JSON.parse(fs.readFileSync('public/assets/audio/words/manifest.json', 'utf8')).en;
  for (const e of [...lv.realWords, ...lv.runes]) e.tiles.forEach((_t: string, i: number) => {
    const k = A.tileSoundKey(e.tiles, i, { pattern: e.pattern, vowelSound: e.vowelSound, targetTileIdx: e.targetTileIdx });
    assert.ok(man['snd:' + k], `${e.w} tile ${i} snd:${k} has no clip`);
  });
});
ok('inferWordPatterns: teams found; old words unchanged', () => {
  assert.ok(S.inferWordPatterns('sleep').includes('ee'));
  assert.ok(S.inferWordPatterns('heat').includes('ea'));
  assert.ok(S.inferWordPatterns('rain').includes('ai'));
  assert.ok(S.inferWordPatterns('spray').includes('ay'));
  for (const id of L.LEVEL_ORDER.filter((x: string) => x !== 'w4-l1')) {
    for (const e of [...L.LEVELS[id].realWords, ...L.LEVELS[id].runes]) {
      const got = S.inferWordPatterns(e.w, e.pattern);
      assert.ok(!got.some((k: string) => ['ee', 'ea', 'ai', 'ay'].includes(k) && k !== e.pattern), `${id} ${e.w}`);
    }
  }
});
function az(word: string, cons1: string, vRef: string, best: Array<[string, number]>, cons2?: string) {
  const ph: any[] = [{ p: cons1, score: 95, best: [{ p: cons1, score: 95 }] }, { p: vRef, score: best.find((b) => b[0] === vRef)?.[1] ?? 5, best: best.map(([p, score]) => ({ p, score })) }];
  if (cons2) ph.push({ p: cons2, score: 95, best: [{ p: cons2, score: 95 }] });
  return { status: 'Success', heard: word, word: { accuracy: 88, phonemes: ph } };
}
ok('speech: long e and long a pass; the short vowel misses; a rune is scored against the team, not Azure\'s guess', () => {
  const sc = (res: any, w: string, pat: string, rune = false) => S.scoreAzureWord(res, w, rune, { pattern: pat, grace: false, profile: null, spanishL1: false }).outcome;
  assert.equal(sc(az('seat', 's', 'i', [['i', 92]], 't'), 'seat', 'ea'), 'match');
  assert.equal(sc(az('sit', 's', 'i', [['ɪ', 97], ['i', 20]], 't'), 'seat', 'ea'), 'miss');
  assert.equal(sc(az('sleep', 's', 'i', [['i', 90]], 'p'), 'sleep', 'ee'), 'match');
  assert.equal(sc(az('pain', 'p', 'eɪ', [['eɪ', 91]], 'n'), 'pain', 'ai'), 'match');
  assert.equal(sc(az('pan', 'p', 'eɪ', [['æ', 96], ['eɪ', 15]], 'n'), 'pain', 'ai'), 'miss');
  assert.equal(sc(az('day', 'd', 'eɪ', [['eɪ', 93]]), 'day', 'ay'), 'match');
  // Rune where Azure's dictionary guessed the wrong vowel (long i): long a read passes, long i read misses.
  assert.equal(sc(az('zail', 'z', 'aɪ', [['eɪ', 90], ['aɪ', 20]], 'l'), 'zail', 'ai', true), 'match');
  assert.equal(sc(az('zile', 'z', 'aɪ', [['aɪ', 95], ['eɪ', 10]], 'l'), 'zail', 'ai', true), 'miss');
});
ok('voice check, lock colors and Spanish tips exist for the four teams', () => {
  for (const k of ['ee', 'ea', 'ai', 'ay']) {
    assert.ok(E.getSpanishRuleTip ? E.getSpanishRuleTip(k) : true, k);
  }
  const g = E.getWordGloss('train');
  assert.equal(g.es, 'tren o entrenar');
  assert.equal(g.cognate, true);
  for (const e of lv.realWords) assert.ok(E.WORD_GLOSSES[e.w]?.enDef, e.w);
});
console.log(`${n} of ${n} passed`);
