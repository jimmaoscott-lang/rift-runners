// S-233 test (Claude's, not copied into the Studio). Run from the Studio root:
//   node_modules/.bin/tsx tools/s233.test.mts        (copy this file into <studio>/tools/ first)
// Optional: WORDS_TS=<path to studio-code/S-233/w5l1-words.ts> checks the level's rows equal that file.
// CLIPS=1 also requires the new snd:ar and snd:or clips and a clip for every word, choice and rune (recorded in S-234).
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const L: any = await import('../src/data/level1');
const S: any = await import('../src/lib/speech');
const A: any = await import('../src/lib/audio');
const E: any = await import('../src/data/ellSpanish');
const X: any = await import('../src/balance/readingExtras');
const I: any = await import('../src/data/intel');
let n = 0, pass = 0;
function ok(name: string, fn: () => void) { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message); } }
const lv = L.LEVELS['w5-l1'];
const all = () => [...lv.realWords, ...lv.runes];
const get = (w: string) => all().find((e: any) => e.w === w);

ok('World 5 and Cinder Gate exist after The Leviathan Deep; the battle is the Barnacle Wreck stand-in', () => {
  assert.ok(lv);
  assert.equal(lv.worldId, 'w5');
  assert.equal(lv.num, 1);
  assert.equal(lv.name, 'Cinder Gate');
  assert.equal(lv.worldName, 'World 5: The Ashfall Caldera');
  assert.deepEqual(lv.vowels, ['ar', 'or']);
  assert.equal(lv.runeRate, 0.25);
  assert.deepEqual(L.LEVEL_ORDER.slice(-2), ['w4-l5', 'w5-l1']);
  assert.deepEqual(L.WORLD_ORDER, ['w1', 'w2', 'w3', 'w4', 'w5']);
  assert.deepEqual(L.WORLDS.w5.levelIds, ['w5-l1']);
  assert.equal(L.WORLDS.w5.name, 'World 5: The Ashfall Caldera');
  assert.equal(L.LEVELS['w4-l5'].nextLevelId, 'w5-l1');
  assert.equal(lv.nextLevelId, undefined);
  assert.equal(lv.realWords.length, 60);
  assert.equal(lv.runes.length, 20);
  assert.equal(lv.realWords.filter((e: any) => e.pattern === 'ar').length, 30);
  assert.equal(lv.realWords.filter((e: any) => e.pattern === 'or').length, 30);
  assert.equal(lv.runes.filter((e: any) => e.pattern === 'ar').length, 10);
  const bw = L.LEVELS['w4-l4'];
  if (lv.backdropImage === bw.backdropImage) {
    assert.deepEqual(lv.waves, bw.waves);
    assert.deepEqual(lv.balance, bw.balance);
    assert.deepEqual(lv.pathUv, bw.pathUv);
    assert.deepEqual(lv.defenders, bw.defenders);
    assert.equal(lv.startCrystals, bw.startCrystals);
    assert.ok(!lv.defenders.includes('net'));
    assert.ok(!lv.separateRoads);
  }
  // every other level is as it was
  assert.equal(L.LEVELS['w4-l5'].name, 'The Leviathan Deep');
  assert.equal(L.LEVELS['w4-l4'].startCrystals, 580);
});
ok('every word: tiles spell it, the ar or or tile is the target, vowelSound, two choices, sound-alike rules', () => {
  const pool = new Set(all().map((e: any) => e.w));
  const runes = new Set(lv.runes.map((e: any) => e.w));
  const SAME: Record<string, string[]> = { for: ['four', 'fore'], or: ['oar', 'ore'], born: ['borne'], horse: ['hoarse'], forth: ['fourth'], cord: ['chord'] };
  for (const e of all()) {
    assert.equal(e.tiles.join(''), e.w, e.w);
    assert.equal(e.tiles[e.targetTileIdx], e.pattern, e.w);
    assert.ok(['ar', 'or'].includes(e.pattern), e.w);
    assert.equal(e.vowelSound, e.pattern, e.w);
    assert.equal(e.options.length, 2);
    assert.equal(new Set(e.options).size, 2, e.w);
    assert.ok(!e.options.includes(e.w), e.w);
    for (const o of e.options) {
      assert.ok(!(SAME[e.w] || []).includes(o), `${e.w}: ${o} sounds the same`);
      assert.ok(!runes.has(o), `${e.w}: choice ${o} is a rune of this level`);
      if (e.kind === 'rune') assert.ok(!pool.has(o), `${e.w}: ${o}`);
    }
    if (e.kind === 'rune') assert.equal(e.azureRef, e.w);
  }
  assert.ok(get('farm') && get('form'));
  assert.deepEqual(get('farm').options, ['form', 'furm']);
  assert.deepEqual(get('form').options, ['farm', 'furm']);
  assert.deepEqual(get('for').options, ['far', 'fur']);
  assert.deepEqual(get('or').options, ['ar', 'ur']);
  // the six Spanish swap sets taken from the word plan
  assert.deepEqual(get('march').options, ['marsh', 'murch']);
  assert.deepEqual(get('charge').options, ['sharge', 'churge']);
  assert.deepEqual(get('sharp').options, ['charp', 'shurp']);
  assert.deepEqual(get('charm').options, ['sharm', 'churm']);
  assert.deepEqual(get('bar').options, ['var', 'bur']);
  assert.deepEqual(get('born').options, ['vorn', 'burn']);
  const cog = lv.realWords.filter((e: any) => e.cognate).map((e: any) => e.w).sort();
  assert.deepEqual(cog, ['art', 'force', 'form', 'fort', 'march', 'norm', 'north', 'port', 'sport']);
  if (process.env.WORDS_TS) {
    const src = fs.readFileSync(process.env.WORDS_TS, 'utf8');
    const rows = src.split('\n').filter((l) => l.startsWith('  { w:'));
    assert.equal(rows.length, 80);
    const lvl = fs.readFileSync('src/data/level1.ts', 'utf8');
    for (const r of rows) assert.ok(lvl.includes(r + '\n'), r.slice(0, 40));
  }
});
ok('rule cards for ar and or', () => {
  const ar = L.getPatternRule('ar'), or = L.getPatternRule('or');
  assert.equal(ar.ruleAudioId, 'rule.ar.v1');
  assert.equal(or.ruleAudioId, 'rule.or.v1');
  assert.equal(ar.sound, 'ar'); assert.equal(or.sound, 'or');
  assert.equal(ar.word, 'car'); assert.equal(or.word, 'corn');
  assert.equal(ar.shortLabel, 'ar'); assert.equal(or.shortLabel, 'or');
  assert.match(ar.ruleLine, /one sound: ar, like in car/);
  assert.match(or.ruleLine, /one sound: or, like in corn/);
  assert.ok(get('car') && get('corn'));
  assert.equal(L.getPatternRule('ea_short').ruleAudioId, 'rule.ea_short.v1');
  const m = fs.readFileSync('src/components/SoundRuleModal.tsx', 'utf8');
  assert.ok(m.includes("pattern === 'ar' ||\n    pattern === 'or';"));
});
ok('tile sounds: ar and or play their own sound; horse ends in s, carve in v, force in ce, large in ge', () => {
  const key = (w: string, i: number) => {
    const e = get(w);
    return A.tileSoundKey(e.tiles, i, { pattern: e.pattern, vowelSound: e.vowelSound, targetTileIdx: e.targetTileIdx });
  };
  assert.deepEqual([0, 1].map((i) => key('car', i)), ['c', 'ar']);
  assert.deepEqual([0, 1].map((i) => key('for', i)), ['f', 'or']);
  assert.equal(key('or', 0), 'or');
  assert.equal(key('arm', 0), 'ar');
  assert.deepEqual([0, 1, 2].map((i) => key('horse', i)), ['h', 'or', 's']);
  assert.deepEqual([0, 1, 2].map((i) => key('carve', i)), ['c', 'ar', 'v']);
  assert.deepEqual([0, 1, 2].map((i) => key('force', i)), ['f', 'or', 'ce']);
  assert.deepEqual([0, 1, 2].map((i) => key('large', i)), ['l', 'ar', 'ge']);
  assert.deepEqual([0, 1, 2].map((i) => key('charge', i)), ['ch', 'ar', 'ge']);
  assert.deepEqual([0, 1, 2].map((i) => key('forge', i)), ['f', 'or', 'ge']);
  assert.deepEqual([0, 1, 2].map((i) => key('north', i)), ['n', 'or', 'th']);
  assert.deepEqual([0, 1, 2].map((i) => key('blorsh', i)), ['bl', 'or', 'sh']);
  // tiles of older levels are untouched
  const hs = L.LEVELS['w4-l2'].realWords.find((e: any) => e.w === 'house');
  if (hs) assert.equal(A.tileSoundKey(hs.tiles, hs.tiles.length - 1, { pattern: hs.pattern, vowelSound: hs.vowelSound, targetTileIdx: hs.targetTileIdx }), 's');
  const man = JSON.parse(fs.readFileSync('public/assets/audio/words/manifest.json', 'utf8')).en;
  const missing = new Set<string>();
  for (const id of L.LEVEL_ORDER) for (const e of [...(L.LEVELS[id].realWords || []), ...(L.LEVELS[id].runes || [])]) (e.tiles || []).forEach((_t: string, i: number) => {
    if (A.isSilentETile(e.tiles, i, String(e.pattern))) return;
    let k = A.tileSoundKey(e.tiles, i, { pattern: e.pattern, vowelSound: e.vowelSound, targetTileIdx: e.targetTileIdx });
    k = k === 'll' ? 'l' : k === 'ss' ? 's' : k === 'ff' ? 'f' : k === 'zz' ? 'z' : k;
    if ((k === 'ar' || k === 'or') && !process.env.CLIPS) return;
    if (!man['snd:' + k]) missing.add(k);
  });
  assert.deepEqual([...missing], []);
  if (process.env.CLIPS) {
    const need = new Set<string>();
    for (const e of all()) for (const w of [e.w, ...e.options]) if (!man[w]) need.add(w);
    assert.deepEqual([...need], []);
  }
});
ok('inferWordPatterns: ar and or words get no short-vowel key; no earlier word changes', () => {
  assert.ok(S.inferWordPatterns('car', 'ar').includes('ar'));
  assert.ok(!S.inferWordPatterns('car', 'ar').includes('a'));
  assert.ok(S.inferWordPatterns('corn', 'or').includes('or'));
  assert.ok(!S.inferWordPatterns('corn', 'or').includes('o'));
  for (const id of L.LEVEL_ORDER.filter((x: string) => x !== 'w5-l1')) {
    for (const e of [...(L.LEVELS[id].realWords || []), ...(L.LEVELS[id].runes || [])]) {
      const got = S.inferWordPatterns(e.w, e.pattern);
      assert.ok(!got.some((k: string) => ['ar', 'or'].includes(k)), `${id} ${e.w}`);
    }
  }
});
type B = Array<[string, number]>;
function ph(p: string, score = 95, best?: B) { return { p, score, best: (best || [[p, score]]).map(([q, s]) => ({ p: q, score: s })) }; }
// One sound for the vowel and its r (how Azure's sound list names ar and or), or the vowel and the r apart.
function az(word: string, onset: string[], vRef: string, best: B, coda: string[] = [], split = false) {
  const vs = best.find((b) => b[0] === vRef)?.[1] ?? 5;
  const v: any[] = split
    ? [ph(vRef.replace('ɹ', ''), vs, best.map(([p, s]) => [p.replace('ɹ', ''), s] as [string, number])), ph('ɹ')]
    : [ph(vRef, vs, best)];
  return { status: 'Success', heard: word, word: { accuracy: 88, phonemes: [...onset.map((c) => ph(c)), ...v, ...coda.map((c) => ph(c))] } };
}
ok('speech: ar wants ar and or wants or; one read as the other is a miss, with either form of the sound', () => {
  const sc = (res: any, w: string, pat: string, rune = false, spanishL1 = false) =>
    S.scoreAzureWord(res, w, rune, { pattern: pat, grace: false, profile: null, spanishL1, vowelSound: pat });
  for (const split of [false, true]) {
    // far read right; far read as for or as fur misses
    assert.equal(sc(az('far', ['f'], 'ɑɹ', [['ɑɹ', 93]], [], split), 'far', 'ar').outcome, 'match', 'far ' + split);
    const m = sc(az('for', ['f'], 'ɑɹ', [['ɔɹ', 96], ['ɑɹ', 8]], [], split), 'far', 'ar');
    assert.equal(m.outcome, 'miss', 'far as for ' + split);
    assert.equal(m.diagnostic.kind, 'vowel_swap');
    assert.equal(m.diagnostic.expected, 'ar');
    assert.equal(m.diagnostic.heard, 'or');
    assert.equal(sc(az('fur', ['f'], 'ɑɹ', [['ɝ', 96], ['ɑɹ', 8]], [], split), 'far', 'ar').outcome, 'miss', 'far as fur');
    // form read right; form read as farm misses; farm read as form misses
    assert.equal(sc(az('form', ['f'], 'ɔɹ', [['ɔɹ', 92]], ['m'], split), 'form', 'or').outcome, 'match');
    const f = sc(az('farm', ['f'], 'ɔɹ', [['ɑɹ', 96], ['ɔɹ', 9]], ['m'], split), 'form', 'or');
    assert.equal(f.outcome, 'miss');
    assert.equal(f.diagnostic.expected, 'or');
    assert.equal(f.diagnostic.heard, 'ar');
    assert.equal(sc(az('form', ['f'], 'ɑɹ', [['ɔɹ', 96], ['ɑɹ', 9]], ['m'], split), 'farm', 'ar').outcome, 'miss');
    assert.equal(sc(az('firm', ['f'], 'ɔɹ', [['ɝ', 96], ['ɔɹ', 9]], ['m'], split), 'form', 'or').outcome, 'miss');
    // the same in Spanish mode: the contrast is the lesson, so it still counts
    assert.equal(sc(az('farm', ['f'], 'ɔɹ', [['ɑɹ', 96], ['ɔɹ', 9]], ['m'], split), 'form', 'or', false, true).outcome, 'miss');
    // short a for ar (cat for cart) misses
    assert.equal(sc(az('pat', ['p'], 'ɑɹ', [['æ', 96], ['ɑɹ', 9]], ['t'], split), 'part', 'ar').outcome, 'miss');
    // a rune where Azure guessed the other sound: the right sound first passes, the wrong one misses
    assert.equal(sc(az('larm', ['l'], 'ɔɹ', [['ɑɹ', 90], ['ɔɹ', 30]], ['m'], split), 'larm', 'ar', true).outcome, 'match');
    assert.equal(sc(az('larm', ['l'], 'ɑɹ', [['ɔɹ', 90], ['ɑɹ', 20]], ['m'], split), 'larm', 'ar', true).outcome, 'miss');
    assert.equal(sc(az('shork', ['ʃ'], 'ɔɹ', [['ɔɹ', 91]], ['k'], split), 'shork', 'or', true).outcome, 'match');
  }
  // port said with a long o before the r (many voices) passes
  assert.equal(sc(az('port', ['p'], 'ɔɹ', [['oʊ', 90], ['ɔɹ', 60]], ['t'], true), 'port', 'or').outcome, 'match');
  // short o words are as before: cot heard with the aw vowel still passes (the two are one sound for many students)
  const cot = { status: 'Success', heard: 'cot', word: { accuracy: 88, phonemes: [ph('k'), ph('ɑ', 80, [['ɔ', 90], ['ɑ', 80]]), ph('t')] } };
  assert.equal(S.scoreAzureWord(cot, 'cot', false, { pattern: 'o', grace: false, profile: null, spanishL1: false }).outcome, 'match');
});
ok('voice checks, lock colors and Spanish tips exist; every word has a gloss; captions; World 5 rules already in the game', () => {
  for (const k of ['ar', 'or']) {
    const t = E.getSpanishRuleTip(k);
    assert.ok(t && t.tipEs && t.bridgeEs, k);
  }
  for (const e of lv.realWords) assert.ok(E.WORD_GLOSSES[e.w]?.enDef && E.WORD_GLOSSES[e.w].es === e.es, e.w);
  for (const e of lv.realWords) assert.ok(!/\b(gun|fire)\b/i.test(E.WORD_GLOSSES[e.w].enDef), e.w);
  for (const id of ['w5-l01-open-v1-1', 'w5-l01-vic-v1-1', 'w5-l01-def-v1-1']) assert.ok(E.SPANISH_CUTSCENE_CAPTIONS[id], id);
  const src = fs.readFileSync('src/components/QuickVoiceCheckModal.tsx', 'utf8');
  for (const k of ['ar', 'or']) assert.ok(src.includes(`  ${k}: {\n    label:`), k);
  const hud = fs.readFileSync('src/components/BattleHUD.tsx', 'utf8');
  for (const k of ['ar', 'or']) assert.ok(hud.includes(`  ${k}: LOCK_STYLE_PALETTE[`), k);
  // Already generic by world number (not built here): 5 order cards and no scout report or Seal on W5-L1; no intel audio.
  const r = X.getReadingExtrasRule(lv);
  assert.deepEqual([r.orders, r.scouts, r.seal, r.cards], [true, false, false, 5]);
  assert.equal(I.getIntelAudioMode(5), 'none');
});
console.log(`${pass} of ${n} passed`);
process.exit(pass === n ? 0 : 1);
