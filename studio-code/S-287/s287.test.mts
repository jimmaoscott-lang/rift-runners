// S-287 test (Claude's, not copied into the Studio). Run from the Studio root (copy into <studio>/tools/ first):
//   BASE=<pristine Studio fe5bebc root> node_modules/.bin/tsx tools/s287.test.mts
// WORDS_TS=<studio-code/S-287/w6l1-words.ts> checks the rows equal that file. CLIPS=1 (after S-288) also requires a
// clip for every word, choice, rune, syllable and the two rule lines.
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
import * as path from 'node:path';
(globalThis as any).localStorage = { getItem: () => null, setItem: () => {}, removeItem: () => {} };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const here = process.cwd();
const L: any = await import(path.join(here, 'src/data/level1.ts'));
const S: any = await import(path.join(here, 'src/lib/speech.ts'));
const A: any = await import(path.join(here, 'src/lib/audio.ts'));
const T: any = await import(path.join(here, 'src/lib/tapCheck.ts'));
const E: any = await import(path.join(here, 'src/data/ellSpanish.ts'));
const BASE = process.env.BASE;
const LB: any = BASE ? await import(path.join(BASE, 'src/data/level1.ts')) : null;
const AB: any = BASE ? await import(path.join(BASE, 'src/lib/audio.ts')) : null;
const SB: any = BASE ? await import(path.join(BASE, 'src/lib/speech.ts')) : null;
const EB: any = BASE ? await import(path.join(BASE, 'src/data/ellSpanish.ts')) : null;
let n = 0, pass = 0;
function ok(name: string, fn: () => void) { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message); } }
const lv = L.LEVELS['w6-l1'];
const all = () => [...lv.realWords, ...lv.runes];
const get = (w: string) => all().find((e: any) => e.w === w);
const keys = (e: any) => e.tiles.map((_: string, i: number) => A.tileSoundKey(e.tiles, i, { pattern: e.pattern, vowelSound: e.vowelSound, targetTileIdx: e.targetTileIdx }));

ok('Skyport Docks follows Titan Forge in a new World 6 and borrows Charger Ridge\'s battle until the World sitting', () => {
  assert.equal(lv.worldId, 'w6'); assert.equal(lv.num, 1); assert.equal(lv.name, 'Skyport Docks');
  assert.equal(lv.worldName, 'World 6: Skyport Zero');
  assert.deepEqual(lv.vowels, ['compound', 'vccv']); assert.equal(lv.runeRate, 0.15);
  assert.equal(L.LEVELS['w5-l5'].nextLevelId, 'w6-l1'); assert.equal(lv.nextLevelId, undefined);
  assert.deepEqual(L.LEVEL_ORDER.slice(-2), ['w5-l5', 'w6-l1']);
  assert.deepEqual(L.WORLD_ORDER, ['w1', 'w2', 'w3', 'w4', 'w5', 'w6']);
  assert.deepEqual(L.WORLDS.w6.levelIds, ['w6-l1']);
  assert.equal(lv.trapPower, undefined, 'road traps at full power on Skyport Docks');
  assert.equal(lv.realWords.length, 64); assert.equal(lv.runes.length, 12);
  assert.equal(lv.realWords.filter((e: any) => e.pattern === 'compound').length, 29);
  assert.equal(lv.realWords.filter((e: any) => e.pattern === 'vccv').length, 35);
  const g = L.LEVELS['w5-l4'];
  if (lv.backdropImage === g.backdropImage) {
    for (const k of ['waves', 'balance', 'pathUv', 'defenders', 'startCrystals', 'lockedSpecs']) assert.deepEqual(lv[k], g[k], k);
  }
});
ok('every word: two syllable tiles that spell it, split before tile 1, two different choices; runes tap only', () => {
  const pool = new Set(all().map((e: any) => e.w));
  for (const e of all()) {
    assert.equal(e.tiles.length, 2, e.w); assert.equal(e.tiles.join(''), e.w, e.w);
    assert.equal(e.targetTileIdx, 1, e.w);
    assert.equal(new Set(e.options).size, 2, e.w);
    for (const o of e.options) { assert.notEqual(o, e.w); assert.ok(!pool.has(o), `${e.w}: ${o}`); }
    if (e.kind === 'rune') { assert.equal(e.noSpeak, true, e.w); assert.equal(e.azureRef, e.w); assert.equal(e.pattern, 'vccv'); }
    else { assert.ok(e.es, e.w); assert.ok(E.getWordGloss ? E.getWordGloss(e.w, e.es, e.cognate) : true, e.w); assert.equal(e.noSpeak, undefined, e.w); }
  }
  if (process.env.WORDS_TS) {
    const rows = fs.readFileSync(process.env.WORDS_TS, 'utf8').split('\n').filter((l) => l.startsWith('  { w:'));
    assert.equal(rows.length, 76);
    const src = fs.readFileSync('src/data/level1.ts', 'utf8');
    for (const r of rows) assert.ok(src.includes(r + '\n'), r.slice(0, 40));
  }
});
ok('two rule cards (compound, vccv) with their lines, Spanish tips, lock colours', () => {
  const c = L.getPatternRule('compound'), v = L.getPatternRule('vccv');
  assert.equal(c.ruleAudioId, 'rule.compound.v1'); assert.equal(v.ruleAudioId, 'rule.vccv.v1');
  assert.equal(c.ruleLine, 'Two small words can join to make one big word. Find the two words. Read each one, then put them together: sun, set, sunset.');
  assert.equal(v.ruleLine, 'Two consonants in the middle? Split the word between them. Read each part, then put them together: bas, ket, basket. If it does not sound quite right, say it the way you know it.');
  assert.equal(c.word, 'sunset'); assert.equal(v.word, 'basket'); assert.ok(get('sunset') && get('basket'));
  for (const k of ['compound', 'vccv']) {
    assert.ok(E.getSpanishRuleTip(k)?.tipEs && E.getSpanishRuleTip(k)?.bridgeEs, k);
    assert.ok(fs.readFileSync('src/components/BattleHUD.tsx', 'utf8').includes(`  ${k}: LOCK_STYLE_PALETTE[`), k);
  }
  if (LB) assert.deepEqual(Object.keys(L.PATTERN_RULES).filter((k) => !(k in LB.PATTERN_RULES)), ['compound', 'vccv']);
});
ok('tile sounds: a compound part is part:<tile>, a VC/CV or rune syllable is syl:<tile>', () => {
  assert.deepEqual(keys(get('sunset')), ['part:sun', 'part:set']);
  assert.deepEqual(keys(get('windmill')), ['part:wind', 'part:mill']);
  assert.deepEqual(keys(get('midnight')), ['part:mid', 'part:night']);
  assert.deepEqual(keys(get('basket')), ['syl:bas', 'syl:ket']);
  assert.deepEqual(keys(get('button')), ['syl:but', 'syl:ton']);
  assert.deepEqual(keys(get('dopshob')), ['syl:dop', 'syl:shob']);
  assert.ok(A.isSyllableSoundKey('syl:ton') && A.isSyllableSoundKey('part:sun') && !A.isSyllableSoundKey('sh'));
  assert.ok(A.isSyllablePattern('compound') && A.isSyllablePattern('vccv') && !A.isSyllablePattern('ar'));
});
ok('every older level: words, rows and tile sounds unchanged', () => {
  if (!LB) return;
  let words = 0;
  for (const id of LB.LEVEL_ORDER) {
    const a = L.LEVELS[id], b = LB.LEVELS[id];
    assert.deepEqual(a.realWords, b.realWords, id); assert.deepEqual(a.runes, b.runes, id); assert.deepEqual(a.vowels, b.vowels, id);
    for (const e of [...a.realWords, ...a.runes]) {
      words++;
      const o = { pattern: e.pattern || a.vowels[0], vowelSound: e.vowelSound, targetTileIdx: e.targetTileIdx };
      const t = e.tiles || e.w.split('');
      assert.deepEqual(t.map((_: string, i: number) => A.tileSoundKey(t, i, o)), t.map((_: string, i: number) => AB.tileSoundKey(t, i, o)), e.w);
      assert.deepEqual(S.inferWordPatterns(e.w, e.pattern), SB.inferWordPatterns(e.w, e.pattern), e.w);
    }
  }
  const strip = (x: any) => { const c = { ...x }; delete c.nextLevelId; return JSON.stringify(c, (k, v) => (typeof v === 'function' ? String(v) : v)); };
  for (const id of LB.LEVEL_ORDER) if (id !== 'w5-l5') assert.equal(strip(L.LEVELS[id]), strip(LB.LEVELS[id]), id);
  assert.equal(strip(L.LEVELS['w5-l5']), strip(LB.LEVELS['w5-l5']), 'w5-l5 only its next level changed');
  for (const k of Object.keys(EB.WORD_GLOSSES)) assert.deepEqual(E.WORD_GLOSSES[k], EB.WORD_GLOSSES[k], k);
  assert.equal(words, 1469, 'older level words checked');
});
// Made-up Azure replies, shaped like the speech worker's (phonemes in order with scores).
const reply = (heard: string, acc: number, ph: Array<[string, number]>) => ({ status: 'Success', heard, word: { word: heard, accuracy: acc, error: 'None', phonemes: ph.map(([p, score]) => ({ p, score })) } });
const score = (w: string, r: any) => S.scoreAzureWord(r, w, false, { pattern: get(w).pattern, grace: false, profile: null, spanishL1: false });
ok('speech: a two-part word read whole passes; a relaxed second vowel passes', () => {
  assert.equal(score('basket', reply('basket', 88, [['b', 90], ['æ', 85], ['s', 88], ['k', 86], ['ə', 80], ['t', 90]])).outcome, 'match');
  // button said "butn" (the schwa scored low), common said "comun"
  assert.equal(score('button', reply('button', 64, [['b', 85], ['ʌ', 80], ['t', 70], ['ə', 12], ['n', 75]])).outcome, 'match');
  assert.equal(score('common', reply('common', 70, [['k', 85], ['ɑ', 82], ['m', 80], ['ə', 25], ['n', 78]])).outcome, 'match');
  // a full vowel in the second part ("bas-ket" with a clear e) also passes
  assert.equal(score('basket', reply('basket', 75, [['b', 90], ['æ', 85], ['s', 88], ['k', 86], ['ə', 30], ['t', 88]])).outcome, 'match');
  assert.equal(score('sunset', reply('sunset', 90, [['s', 92], ['ʌ', 90], ['n', 88], ['s', 90], ['ɛ', 88], ['t', 90]])).outcome, 'match');
});
ok('speech: the first part only is a miss; a mumble is a miss', () => {
  const r = score('basket', reply('bass', 38, [['b', 90], ['æ', 85], ['s', 80], ['k', 4], ['ə', 0], ['t', 3]]));
  assert.equal(r.outcome, 'miss'); assert.ok(r.note.includes('second part missing'), r.note);
  assert.equal(score('sunset', reply('sun', 45, [['s', 92], ['ʌ', 90], ['n', 88], ['s', 10], ['ɛ', 5], ['t', 0]])).outcome, 'miss');
  assert.equal(score('helmet', reply('helmet', 30, [['h', 30], ['ɛ', 40], ['l', 20], ['m', 25], ['ə', 20], ['t', 30]])).outcome, 'miss');
});
ok('speech: no tap check and no single sound key on a two-part word', () => {
  assert.deepEqual(S.inferWordPatterns('spaceship', 'compound'), ['compound']);
  assert.deepEqual(S.inferWordPatterns('chapter', 'vccv'), ['vccv']);
  const fit = score('chapter', reply('chapter', 30, [['tʃ', 20], ['æ', 40], ['p', 20], ['t', 30], ['ɚ', 20]]));
  assert.equal(T.decideTapCheck({ target: 'chapter', isRune: false, pattern: 'vccv', taughtPatterns: ['compound', 'vccv'], spanishL1: true, fitScore: fit, plainScore: null }), null);
});
ok('the Forge hint names the split; the rule card and Forge draw a split mark', () => {
  const f = fs.readFileSync('src/components/RuneForgePanel.tsx', 'utf8');
  assert.ok(f.includes("if (isSyllablePattern(pat)) return 'split between the parts';"));
  assert.ok(f.includes('data-split-mark="true"'));
  assert.ok(fs.readFileSync('src/components/SoundRuleModal.tsx', 'utf8').includes('data-split-mark="true"'));
});
ok('Spanish: 64 meanings, three caption lines', () => {
  for (const e of lv.realWords) assert.ok(E.WORD_GLOSSES[e.w]?.es && E.WORD_GLOSSES[e.w]?.enDef, e.w);
  for (const id of ['w6-l01-open-v1-1', 'w6-l01-vic-v1-1', 'w6-l01-def-v1-1']) assert.ok(E.SPANISH_CUTSCENE_CAPTIONS[id]?.length, id);
});
if (process.env.CLIPS) ok('clips: every word, choice, rune, syllable and both rule lines are recorded', () => {
  const man = JSON.parse(fs.readFileSync('public/assets/audio/words/manifest.json', 'utf8')).en;
  const ui = JSON.parse(fs.readFileSync('public/assets/audio/ui/manifest.json', 'utf8')).en;
  const missing: string[] = [];
  for (const e of all()) {
    for (const w of [e.w, ...e.options]) if (!man[w]) missing.push(w);
    for (const k of keys(e)) {
      const [kind, t] = k.split(':');
      if (!man['syl:' + t] && !(kind === 'part' && man[t])) missing.push(k);
    }
  }
  for (const id of ['rule.compound.v1', 'rule.vccv.v1']) if (!ui[id]) missing.push(id);
  assert.deepEqual([...new Set(missing)], []);
});
console.log(`${pass} of ${n} passed`);
process.exit(pass === n ? 0 : 1);
