// S-166 test (Claude's, not copied into the Studio). Run from the Studio root:
//   node_modules/.bin/tsx tools/s166.test.ts        (copy this file into <studio>/tools/ first)
// Optional: WORDS_TS=<path to studio-code/S-166/w4l2-words.ts> checks the level's rows equal that file.
// CLIPS=1 also requires the new snd:ow_cow clip (it is recorded in S-167).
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
const lv = L.LEVELS['w4-l2'];
const COW = ['how', 'now', 'down', 'town', 'brown', 'crown', 'crowd'];
const all = () => [...lv.realWords, ...lv.runes];

ok('The Mirror Shoals exists and comes after Saltglass Shore', () => {
  assert.ok(lv);
  assert.equal(lv.worldId, 'w4');
  assert.equal(lv.num, 2);
  assert.equal(lv.name, 'The Mirror Shoals');
  assert.deepEqual(lv.vowels, ['igh', 'oa', 'ow', 'ou']);
  assert.equal(lv.runeRate, 0.28);
  assert.deepEqual(L.LEVEL_ORDER.slice(-2), ['w4-l1', 'w4-l2']);
  assert.deepEqual(L.WORLDS.w4.levelIds, ['w4-l1', 'w4-l2']);
  assert.equal(L.LEVELS['w4-l1'].nextLevelId, 'w4-l2');
  assert.equal(lv.nextLevelId, undefined);
  assert.equal(lv.realWords.length, 59);
  assert.equal(lv.runes.length, 22);
  assert.ok(!lv.runes.some((e: any) => e.pattern === 'ow'), 'no ow runes');
  // Stand-in battle: Saltglass Shore's map, towers, waves and health (until S-170 gives it its own waves).
  assert.equal(lv.backdropImage, L.LEVELS['w4-l1'].backdropImage);
  if (lv.balance.normal !== 0.33) {
    assert.deepEqual(lv.waves, L.LEVELS['w4-l1'].waves);
    assert.deepEqual(lv.balance, L.LEVELS['w4-l1'].balance);
  }
  assert.equal(lv.startCrystals, 580);
});
ok('every word: team tile is the target, vowelSound matches the team, choices differ from the word', () => {
  for (const e of all()) {
    assert.equal(e.tiles.join(''), e.w, e.w);
    assert.equal(e.tiles[e.targetTileIdx], e.pattern, e.w);
    const want = e.pattern === 'igh' ? 'i_e' : e.pattern === 'oa' ? 'o_e' : e.pattern === 'ou' ? 'ow_cow'
      : COW.includes(e.w) ? 'ow_cow' : 'o_e';
    assert.equal(e.vowelSound, want, e.w);
    assert.equal(e.options.length, 2);
    assert.ok(!e.options.includes(e.w));
  }
  if (process.env.WORDS_TS) {
    const src = fs.readFileSync(process.env.WORDS_TS, 'utf8');
    for (const e of all()) assert.ok(src.includes(`{ w: '${e.w}', kind: '${e.kind}'`), e.w);
  }
});
ok('rule cards for igh, oa, ow, ou', () => {
  for (const [k, s, w] of [['igh', 'i_e', 'night'], ['oa', 'o_e', 'boat'], ['ow', 'o_e', 'snow'], ['ou', 'ow_cow', 'out']]) {
    const r = L.getPatternRule(k);
    assert.equal(r.shortLabel, k);
    assert.equal(r.sound, s);
    assert.equal(r.word, w);
    assert.equal(r.ruleAudioId, `rule.${k}.v1`);
  }
  assert.match(L.getPatternRule('ow').ruleLine, /If it is not a word you know, try the other\./);
});
ok('tile sounds: the team tile plays its sound; house ends in s; other tiles their own sound', () => {
  const key = (w: string, i: number) => {
    const e = all().find((x: any) => x.w === w);
    return A.tileSoundKey(e.tiles, i, { pattern: e.pattern, vowelSound: e.vowelSound, targetTileIdx: e.targetTileIdx });
  };
  assert.equal(key('night', 0), 'n');
  assert.equal(key('night', 1), 'i_e');
  assert.equal(key('night', 2), 't');
  assert.equal(key('oak', 0), 'o_e');
  assert.equal(key('boat', 1), 'o_e');
  assert.equal(key('snow', 1), 'o_e');
  assert.equal(key('own', 0), 'o_e');
  assert.equal(key('down', 1), 'ow_cow');
  assert.equal(key('crowd', 2), 'd');
  assert.equal(key('out', 0), 'ow_cow');
  assert.equal(key('house', 1), 'ow_cow');
  assert.equal(key('house', 2), 's');
  assert.equal(key('mouse', 2), 's');
  assert.equal(key('ground', 2), 'nd');
  assert.equal(key('clouch', 1), 'ow_cow');
  assert.equal(A.isSilentETile(['h', 'ou', 'se'], 2, 'ou'), false);
  const man = JSON.parse(fs.readFileSync('public/assets/audio/words/manifest.json', 'utf8')).en;
  for (const e of all()) e.tiles.forEach((_t: string, i: number) => {
    const k = A.tileSoundKey(e.tiles, i, { pattern: e.pattern, vowelSound: e.vowelSound, targetTileIdx: e.targetTileIdx });
    if (k === 'ow_cow' && !process.env.CLIPS) return;
    assert.ok(man['snd:' + k], `${e.w} tile ${i} snd:${k} has no clip`);
  });
});
ok('inferWordPatterns: teams found; no earlier word gains a new pattern', () => {
  assert.ok(S.inferWordPatterns('night').includes('igh'));
  assert.ok(S.inferWordPatterns('boat').includes('oa'));
  assert.ok(S.inferWordPatterns('snow').includes('ow'));
  assert.ok(S.inferWordPatterns('cloud').includes('ou'));
  for (const id of L.LEVEL_ORDER.filter((x: string) => x !== 'w4-l2')) {
    for (const e of [...L.LEVELS[id].realWords, ...L.LEVELS[id].runes]) {
      const got = S.inferWordPatterns(e.w, e.pattern);
      assert.ok(!got.some((k: string) => ['igh', 'oa', 'ow', 'ou'].includes(k)), `${id} ${e.w}`);
    }
  }
});
function az(word: string, cons1: string, vRef: string, best: Array<[string, number]>, cons2?: string) {
  const ph: any[] = [{ p: cons1, score: 95, best: [{ p: cons1, score: 95 }] }, { p: vRef, score: best.find((b) => b[0] === vRef)?.[1] ?? 5, best: best.map(([p, score]) => ({ p, score })) }];
  if (cons2) ph.push({ p: cons2, score: 95, best: [{ p: cons2, score: 95 }] });
  return { status: 'Success', heard: word, word: { accuracy: 88, phonemes: ph } };
}
ok('speech: each team wants its own sound; ow follows the word (snow long o, down ow); runes use the team', () => {
  const sc = (res: any, w: string, pat: string, vs?: string, rune = false) =>
    S.scoreAzureWord(res, w, rune, { pattern: pat, grace: false, profile: null, spanishL1: false, vowelSound: vs }).outcome;
  assert.equal(sc(az('night', 'n', 'aɪ', [['aɪ', 92]], 't'), 'night', 'igh', 'i_e'), 'match');
  assert.equal(sc(az('nit', 'n', 'aɪ', [['ɪ', 97], ['aɪ', 12]], 't'), 'night', 'igh', 'i_e'), 'miss');
  assert.equal(sc(az('coat', 'k', 'oʊ', [['oʊ', 90]], 't'), 'coat', 'oa', 'o_e'), 'match');
  assert.equal(sc(az('cot', 'k', 'oʊ', [['ɑ', 96], ['oʊ', 14]], 't'), 'coat', 'oa', 'o_e'), 'miss');
  assert.equal(sc(az('snow', 's', 'oʊ', [['oʊ', 91]]), 'snow', 'ow', 'o_e'), 'match');
  assert.equal(sc(az('snow', 's', 'oʊ', [['aʊ', 96], ['oʊ', 10]]), 'snow', 'ow', 'o_e'), 'miss');
  assert.equal(sc(az('down', 'd', 'aʊ', [['aʊ', 90]], 'n'), 'down', 'ow', 'ow_cow'), 'match');
  assert.equal(sc(az('down', 'd', 'aʊ', [['oʊ', 96], ['aʊ', 11]], 'n'), 'down', 'ow', 'ow_cow'), 'miss');
  assert.equal(sc(az('loud', 'l', 'aʊ', [['aʊ', 93]], 'd'), 'loud', 'ou', 'ow_cow'), 'match');
  assert.equal(sc(az('load', 'l', 'aʊ', [['oʊ', 95], ['aʊ', 9]], 'd'), 'loud', 'ou', 'ow_cow'), 'miss');
  // Rune where Azure's dictionary guessed the wrong vowel: the team's sound passes, Azure's guess misses.
  assert.equal(sc(az('houn', 'h', 'u', [['aʊ', 90], ['u', 20]], 'n'), 'houn', 'ou', 'ow_cow', true), 'match');
  assert.equal(sc(az('hoon', 'h', 'u', [['u', 95], ['aʊ', 8]], 'n'), 'houn', 'ou', 'ow_cow', true), 'miss');
  assert.equal(sc(az('smoan', 's', 'ɑ', [['oʊ', 88], ['ɑ', 20]], 'n'), 'smoan', 'oa', 'o_e', true), 'match');
});
ok('voice checks, lock colors and Spanish tips exist for the four teams; every word has a gloss', () => {
  for (const k of ['igh', 'oa', 'ow', 'ou']) {
    const t = E.getSpanishRuleTip(k);
    assert.ok(t && t.tipEs && t.bridgeEs, k);
  }
  const g = E.getWordGloss('goal');
  assert.equal(g.es, 'meta u objetivo');
  assert.equal(g.cognate, true);
  for (const e of lv.realWords) assert.ok(E.WORD_GLOSSES[e.w]?.enDef, e.w);
  for (const id of ['w4-l02-open-v1-1', 'w4-l02-vic-v1-1', 'w4-l02-def-v1-1']) assert.ok(E.SPANISH_CUTSCENE_CAPTIONS[id], id);
});
console.log(`${n} of ${n} passed`);
