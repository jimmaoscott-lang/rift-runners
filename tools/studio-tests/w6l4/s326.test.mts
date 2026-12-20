// S-326 test (Claude's, not copied into the Studio). Run from a Studio copy root:
//   BASE=<pristine Studio 8e2a4af root> node_modules/.bin/tsx <this file>
// Checks the Storm Gantry reading code: long-word and two-vowel tiles, split marks, parts said as in the word,
// two rule cards, speech. Every built level's words, tile sounds and speech keys must not change.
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

ok('tile sounds: long-word and two-vowel parts are syl: clips; soft and "ee" parts play their own clip', () => {
  assert.deepEqual(keys(['fan', 'tas', 'tic'], 'multi3'), ['syl:fan', 'syl:tas', 'syl:tic']);
  assert.deepEqual(keys(['hel', 'i', 'cop', 'ter'], 'multi3'), ['syl:hel', 'syl:i_soft', 'syl:cop', 'syl:ter']);
  assert.deepEqual(keys(['an', 'i', 'mal'], 'multi3'), ['syl:an', 'syl:i_soft', 'syl:mal']);
  assert.deepEqual(keys(['ra', 'di', 'o'], 'multi3'), ['syl:ra', 'syl:di_ee', 'syl:o']);
  assert.deepEqual(keys(['i', 'de', 'a'], 'multi3'), ['syl:i', 'syl:de', 'syl:a_soft']);
  assert.deepEqual(keys(['doc', 'u', 'ment'], 'multi3'), ['syl:doc', 'syl:u_soft', 'syl:ment']);
  assert.deepEqual(keys(['li', 'on'], 'v_v'), ['syl:li', 'syl:on']);
  assert.deepEqual(keys(['di', 'et'], 'v_v'), ['syl:di', 'syl:et']);
  // The soft list touches only long words: an older two-part word with the same letters keeps syl: as spelled.
  assert.deepEqual(keys(['i', 'dle'], 'cle'), ['syl:i', 'syl:dle']);
  for (const p of ['multi3', 'v_v']) { assert.ok(A.isSyllablePattern(p), p); assert.ok(A.isMultiPartPattern(p), p); }
  for (const p of ['compound', 'vccv', 'open', 'flex', 'y_e', 'cle', 'vcccv']) assert.ok(!A.isMultiPartPattern(p), p);
});
ok('split marks: Forge and rule card draw one before every part after the first of a long word', () => {
  for (const f of ['src/components/RuneForgePanel.tsx', 'src/components/SoundRuleModal.tsx']) {
    const s = fs.readFileSync(f, 'utf8');
    assert.ok(s.includes('isMultiPartPattern'), f);
  }
});
ok('two rule cards with their lines, Spanish tips and lock colours', () => {
  const want: Record<string, [string, string]> = {
    multi3: ['rule.multi3.v1', 'A long word? Find the vowels. Split the word into parts with the rules you know. Read each part, then put them together: fan, tas, tic, fantastic. A vowel alone in the middle can be soft and quick: an, i, mal, animal.'],
    v_v: ['rule.v_v.v1', 'Two vowels side by side that are not a team? Split between them. The first vowel is long: li, on, lion. In a long word, i before a vowel can say ee: ra, di, o, radio.'],
  };
  const hud = fs.readFileSync('src/components/BattleHUD.tsx', 'utf8');
  for (const [k, [id, line]] of Object.entries(want)) {
    const r = L.getPatternRule(k);
    assert.equal(r.ruleAudioId, id); assert.equal(r.ruleLine, line);
    assert.ok(E.getSpanishRuleTip(k)?.tipEs && E.getSpanishRuleTip(k)?.bridgeEs, k);
    assert.ok(hud.includes(`  ${k}: LOCK_STYLE_PALETTE[`), k);
  }
  if (LB) assert.deepEqual(Object.keys(L.PATTERN_RULES).filter((k) => !(k in LB.PATTERN_RULES)), ['multi3', 'v_v']);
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
const sc = (w: string, pattern: string, r: any, grace = false) => S.scoreAzureWord(r, w, false, { pattern, grace, profile: null, spanishL1: false });
ok('speech, long words read whole pass: fantastic, a natural animal (soft middle), helicopter, family, radio, video', () => {
  assert.equal(sc('fantastic', 'multi3', reply('fantastic', 86, [['f', 88], ['æ', 86], ['n', 84], ['t', 82], ['æ', 84], ['s', 86], ['t', 80], ['ɪ', 70], ['k', 84]])).outcome, 'match');
  assert.equal(sc('animal', 'multi3', reply('animal', 82, [['æ', 86], ['n', 84], ['ə', 20], ['m', 84], ['ə', 40], ['l', 82]])).outcome, 'match');
  assert.equal(sc('helicopter', 'multi3', reply('helicopter', 84, [['h', 86], ['ɛ', 84], ['l', 84], ['ɪ', 50], ['k', 84], ['ɑ', 84], ['p', 82], ['t', 82], ['ɚ', 70]])).outcome, 'match');
  assert.equal(sc('family', 'multi3', reply('family', 82, [['f', 86], ['æ', 84], ['m', 84], ['ə', 30], ['l', 82], ['i', 84]])).outcome, 'match');
  assert.equal(sc('radio', 'multi3', reply('radio', 84, [['r', 86], ['eɪ', 84], ['d', 84], ['i', 80], ['oʊ', 84]])).outcome, 'match');
  assert.equal(sc('video', 'multi3', reply('video', 84, [['v', 86], ['ɪ', 84], ['d', 84], ['i', 80], ['oʊ', 84]])).outcome, 'match');
  assert.deepEqual(S.inferWordPatterns('fantastic', 'multi3'), ['multi3']);
});
ok('speech, long words: a part left off is a miss ("fantas", "heli", "famil", "radi")', () => {
  const r = sc('fantastic', 'multi3', reply('fantas', 52, [['f', 88], ['æ', 86], ['n', 84], ['t', 82], ['æ', 84], ['s', 86], ['t', 6], ['ɪ', 0], ['k', 3]]));
  assert.equal(r.outcome, 'miss'); assert.ok(r.note.includes('part 3 missing'), r.note);
  assert.equal(sc('helicopter', 'multi3', reply('heli', 40, [['h', 86], ['ɛ', 84], ['l', 84], ['ɪ', 70], ['k', 4], ['ɑ', 0], ['p', 2], ['t', 0], ['ɚ', 0]])).outcome, 'miss');
  assert.equal(sc('family', 'multi3', reply('famil', 66, [['f', 86], ['æ', 84], ['m', 84], ['ə', 30], ['l', 82], ['i', 5]])).outcome, 'miss');
  assert.equal(sc('radio', 'multi3', reply('radi', 62, [['r', 86], ['eɪ', 84], ['d', 84], ['i', 80], ['oʊ', 4]])).outcome, 'miss');
  assert.equal(sc('fantastic', 'multi3', reply('fantastic', 28, [['f', 30], ['æ', 20], ['n', 30], ['t', 25], ['æ', 30], ['s', 30], ['t', 20], ['ɪ', 20], ['k', 30]])).outcome, 'miss');
});
ok('speech, two vowels that split: lion, quiet, giant pass; "line" for lion, "quite" for quiet, "rot" for riot miss', () => {
  assert.equal(sc('lion', 'v_v', reply('lion', 84, [['l', 86], ['aɪ', 84], ['ə', 70], ['n', 84]])).outcome, 'match');
  assert.equal(sc('quiet', 'v_v', reply('quiet', 84, [['k', 86], ['w', 84], ['aɪ', 84], ['ə', 66], ['t', 84]])).outcome, 'match');
  assert.equal(sc('giant', 'v_v', reply('giant', 82, [['dʒ', 86], ['aɪ', 84], ['ə', 60], ['n', 84], ['t', 80]])).outcome, 'match');
  const r = sc('lion', 'v_v', reply('line', 58, [['l', 86], ['aɪ', 84], ['ə', 6], ['n', 84]]));
  assert.equal(r.outcome, 'miss'); assert.ok(r.note.includes('part 2 missing'), r.note);
  assert.equal(sc('quiet', 'v_v', reply('quite', 60, [['k', 86], ['w', 84], ['aɪ', 84], ['ə', 4], ['t', 84]])).outcome, 'miss');
  assert.equal(sc('riot', 'v_v', reply('rot', 50, [['r', 86], ['aɪ', 30], ['ə', 3], ['t', 84]])).outcome, 'miss');
  assert.deepEqual(S.inferWordPatterns('lion', 'v_v'), ['v_v']);
});
ok('speech, one beat is a correct reading for fuel, cruel, duel and poem; still a miss when a part is gone', () => {
  assert.equal(sc('fuel', 'v_v', reply('fuel', 80, [['f', 86], ['j', 80], ['u', 84], ['ə', 5], ['l', 84]])).outcome, 'match');
  assert.equal(sc('cruel', 'v_v', reply('cruel', 78, [['k', 86], ['ɹ', 82], ['u', 84], ['ə', 8], ['l', 80]])).outcome, 'match');
  assert.equal(sc('duel', 'v_v', reply('duel', 80, [['d', 86], ['u', 84], ['ə', 10], ['l', 84]])).outcome, 'match');
  assert.equal(sc('poem', 'v_v', reply('poem', 80, [['p', 86], ['oʊ', 84], ['ə', 6], ['m', 82]])).outcome, 'match');
  assert.equal(sc('fuel', 'v_v', reply('few', 44, [['f', 86], ['j', 80], ['u', 84], ['ə', 0], ['l', 3]])).outcome, 'miss');
  assert.equal(sc('poem', 'v_v', reply('poe', 46, [['p', 86], ['oʊ', 84], ['ə', 0], ['m', 4]])).outcome, 'miss');
  assert.equal(sc('poet', 'v_v', reply('pote', 60, [['p', 86], ['oʊ', 84], ['ə', 6], ['t', 84]])).outcome, 'miss');
});
ok('grace mode: a long word still needs every part', () => {
  assert.equal(sc('animal', 'multi3', reply('animal', 70, [['æ', 80], ['n', 70], ['ə', 20], ['m', 70], ['ə', 30], ['l', 66]]), true).outcome, 'match');
  assert.equal(sc('animal', 'multi3', reply('ani', 40, [['æ', 80], ['n', 70], ['ə', 50], ['m', 4], ['ə', 0], ['l', 2]]), true).outcome, 'miss');
});
console.log(`${pass} of ${n} passed`);
if (pass !== n) process.exit(1);
