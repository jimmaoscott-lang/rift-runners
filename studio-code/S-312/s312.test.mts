// S-312 test (Claude's, not copied into the Studio). Run from a Studio copy root:
//   BASE=<pristine Studio db307c4 root> node_modules/.bin/tsx <this file>
// Checks the Cloud Deck reading code: consonant-le and three-middle-consonant tiles, two rule cards, speech.
// Every built level's words, tile sounds and speech keys must not change.
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
import * as path from 'node:path';
const store: Record<string, string> = {};
(globalThis as any).localStorage = { getItem: (k: string) => store[k] ?? null, setItem: (k: string, v: string) => { store[k] = String(v); }, removeItem: (k: string) => { delete store[k]; } };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const here = process.cwd();
const L: any = await import(path.join(here, 'src/data/level1.ts'));
const S: any = await import(path.join(here, 'src/lib/speech.ts'));
const A: any = await import(path.join(here, 'src/lib/audio.ts'));
const E: any = await import(path.join(here, 'src/data/ellSpanish.ts'));
const BASE = process.env.BASE;
const LB: any = BASE ? await import(path.join(BASE, 'src/data/level1.ts')) : null;
const AB: any = BASE ? await import(path.join(BASE, 'src/lib/audio.ts')) : null;
const SB: any = BASE ? await import(path.join(BASE, 'src/lib/speech.ts')) : null;
let n = 0, pass = 0;
function ok(name: string, fn: () => void) { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message); } }
const keys = (tiles: string[], pattern: string, t = 1) => tiles.map((_, i) => A.tileSoundKey(tiles, i, { pattern, targetTileIdx: t }));

ok('tile sounds: consonant-le and three-consonant parts are syl: clips (can | dle, ta | ble, hun | dred)', () => {
  assert.deepEqual(keys(['can', 'dle'], 'cle'), ['syl:can', 'syl:dle']);
  assert.deepEqual(keys(['ta', 'ble'], 'cle'), ['syl:ta', 'syl:ble']);
  assert.deepEqual(keys(['a', 'ble'], 'cle'), ['syl:a', 'syl:ble']);
  assert.deepEqual(keys(['hun', 'dred'], 'vcccv'), ['syl:hun', 'syl:dred']);
  for (const p of ['compound', 'vccv', 'open', 'flex', 'y_e', 'cle', 'vcccv']) assert.ok(A.isSyllablePattern(p), p);
});
ok('two rule cards with their lines, Spanish tips and lock colours', () => {
  const want: Record<string, [string, string]> = {
    cle: ['rule.cle.v1', 'A consonant and le at the end? Count back three letters and split there. If the first part ends in a vowel, the vowel is long: ta, ble, table. If it ends in a consonant, the vowel is short: can, dle, candle.'],
    vcccv: ['rule.vcccv.v1', 'Three consonants in the middle? Two of them stay together. Split so they stay in one part: hun, dred, hundred.'],
  };
  const hud = fs.readFileSync('src/components/BattleHUD.tsx', 'utf8');
  for (const [k, [id, line]] of Object.entries(want)) {
    const r = L.getPatternRule(k);
    assert.equal(r.ruleAudioId, id); assert.equal(r.ruleLine, line);
    assert.ok(E.getSpanishRuleTip(k)?.tipEs && E.getSpanishRuleTip(k)?.bridgeEs, k);
    assert.ok(hud.includes(`  ${k}: LOCK_STYLE_PALETTE[`), k);
  }
  if (LB) assert.deepEqual(Object.keys(L.PATTERN_RULES).filter((k) => !(k in LB.PATTERN_RULES)), ['cle', 'vcccv']);
});
ok('every built level: words, tile sounds and speech keys unchanged', () => {
  if (!LB) return;
  let words = 0;
  for (const id of LB.LEVEL_ORDER) {
    const a = L.LEVELS[id], b = LB.LEVELS[id];
    assert.equal(JSON.stringify(a, (k, v) => (typeof v === 'function' ? String(v) : v)), JSON.stringify(b, (k, v) => (typeof v === 'function' ? String(v) : v)), id);
    for (const e of [...a.realWords, ...a.runes]) {
      words++;
      const o = { pattern: e.pattern || a.vowels[0], vowelSound: e.vowelSound, targetTileIdx: e.targetTileIdx };
      const t = e.tiles || e.w.split('');
      assert.deepEqual(t.map((_: string, i: number) => A.tileSoundKey(t, i, o)), t.map((_: string, i: number) => AB.tileSoundKey(t, i, o)), e.w);
      assert.deepEqual(S.inferWordPatterns(e.w, e.pattern), SB.inferWordPatterns(e.w, e.pattern), e.w);
    }
  }
  assert.ok(words > 1600, String(words));
});
const reply = (heard: string, acc: number, ph: Array<[string, number]>) => ({ status: 'Success', heard, word: { word: heard, accuracy: acc, error: 'None', phonemes: ph.map(([p, score]) => ({ p, score })) } });
const sc = (w: string, pattern: string, r: any) => S.scoreAzureWord(r, w, false, { pattern, grace: false, profile: null, spanishL1: false });
ok('speech, consonant-le read whole: candle, table, able, little, circle pass; "candl" with no vowel heard passes', () => {
  assert.equal(sc('candle', 'cle', reply('candle', 86, [['k', 88], ['æ', 86], ['n', 84], ['d', 86], ['ə', 70], ['l', 88]])).outcome, 'match');
  assert.equal(sc('candle', 'cle', reply('candle', 80, [['k', 88], ['æ', 86], ['n', 84], ['d', 82], ['ə', 12], ['l', 80]])).outcome, 'match');
  assert.equal(sc('candle', 'cle', reply('candle', 82, [['k', 88], ['æ', 86], ['n', 84], ['d', 82], ['l', 80]])).outcome, 'match');
  assert.equal(sc('table', 'cle', reply('table', 84, [['t', 86], ['eɪ', 84], ['b', 82], ['ə', 60], ['l', 84]])).outcome, 'match');
  assert.equal(sc('able', 'cle', reply('able', 80, [['eɪ', 84], ['b', 82], ['ə', 50], ['l', 80]])).outcome, 'match');
  assert.equal(sc('little', 'cle', reply('little', 80, [['l', 86], ['ɪ', 80], ['t', 70], ['ə', 40], ['l', 84]])).outcome, 'match');
  assert.equal(sc('circle', 'cle', reply('circle', 82, [['s', 86], ['ɝ', 80], ['k', 82], ['ə', 50], ['l', 84]])).outcome, 'match');
});
ok('speech, consonant-le: the first part only is a miss ("can" for candle, "ta" for table, "lit" for little)', () => {
  const r = sc('candle', 'cle', reply('can', 45, [['k', 88], ['æ', 86], ['n', 84], ['d', 4], ['ə', 0], ['l', 3]]));
  assert.equal(r.outcome, 'miss'); assert.ok(r.note.includes('second part missing'), r.note);
  assert.equal(sc('table', 'cle', reply('ta', 40, [['t', 86], ['eɪ', 84], ['b', 3], ['ə', 0], ['l', 2]])).outcome, 'miss');
  assert.equal(sc('little', 'cle', reply('lit', 50, [['l', 86], ['ɪ', 80], ['t', 70], ['ə', 0], ['l', 4]])).outcome, 'miss');
  assert.equal(sc('candle', 'cle', reply('candle', 30, [['k', 30], ['æ', 20], ['n', 30], ['d', 25], ['ə', 10], ['l', 30]])).outcome, 'miss');
  assert.deepEqual(S.inferWordPatterns('candle', 'cle'), ['cle']);
});
ok('speech, three middle consonants: hundred, monster, extra, hungry pass; "hun" for hundred and "hung" for hungry miss', () => {
  assert.equal(sc('hundred', 'vcccv', reply('hundred', 84, [['h', 86], ['ʌ', 84], ['n', 84], ['d', 82], ['ɹ', 80], ['ə', 60], ['d', 82]])).outcome, 'match');
  assert.equal(sc('monster', 'vcccv', reply('monster', 82, [['m', 86], ['ɑ', 84], ['n', 84], ['s', 82], ['t', 80], ['ɚ', 70]])).outcome, 'match');
  assert.equal(sc('extra', 'vcccv', reply('extra', 80, [['ɛ', 84], ['k', 82], ['s', 84], ['t', 82], ['ɹ', 80], ['ə', 20]])).outcome, 'match');
  assert.equal(sc('hungry', 'vcccv', reply('hungry', 84, [['h', 86], ['ʌ', 84], ['ŋ', 84], ['ɡ', 82], ['ɹ', 80], ['i', 84]])).outcome, 'match');
  const r = sc('hundred', 'vcccv', reply('hun', 44, [['h', 86], ['ʌ', 84], ['n', 84], ['d', 5], ['ɹ', 2], ['ə', 0], ['d', 3]]));
  assert.equal(r.outcome, 'miss'); assert.ok(r.note.includes('second part missing'), r.note);
  assert.equal(sc('hungry', 'vcccv', reply('hungr', 66, [['h', 86], ['ʌ', 84], ['ŋ', 84], ['ɡ', 80], ['ɹ', 76], ['i', 4]])).outcome, 'miss');
  assert.deepEqual(S.inferWordPatterns('hundred', 'vcccv'), ['vcccv']);
});
ok('older two-part words score as before (robot, happy, basket, hero, open)', () => {
  if (!SB) return;
  const tries: Array<[string, string, any]> = [
    ['robot', 'open', reply('row', 40, [['r', 88], ['oʊ', 85], ['b', 5], ['ɑ', 0], ['t', 2]])],
    ['happy', 'y_e', reply('hap', 42, [['h', 86], ['æ', 88], ['p', 70], ['i', 3]])],
    ['basket', 'vccv', reply('basket', 80, [['b', 86], ['æ', 84], ['s', 82], ['k', 80], ['ə', 30], ['t', 84]])],
    ['hero', 'open', reply('hero', 82, [['h', 84], ['ɪ', 80], ['r', 82], ['oʊ', 84]])],
    ['open', 'open', reply('open', 84, [['oʊ', 86], ['p', 84], ['ə', 40], ['n', 82]])],
    ['level', 'flex', reply('level', 80, [['l', 84], ['ɛ', 80], ['v', 82], ['ə', 30], ['l', 84]])],
  ];
  for (const [w, p, r] of tries) {
    const a = S.scoreAzureWord(r, w, false, { pattern: p, grace: false, profile: null, spanishL1: false });
    const b = SB.scoreAzureWord(r, w, false, { pattern: p, grace: false, profile: null, spanishL1: false });
    assert.equal(a.outcome + a.note, b.outcome + b.note, w);
  }
});
console.log(`${pass} of ${n} passed`);
if (pass !== n) process.exit(1);
