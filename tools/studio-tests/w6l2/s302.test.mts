// S-302 test (Claude's, not copied into the Studio). Run from a Studio copy root:
//   BASE=<pristine Studio a0a78ae root> node_modules/.bin/tsx <this file>
// Checks the Hangar Nine code: open, flex and y tiles, rule cards, speech, the scout report bonus (game and Lab) and
// the level record counts. Older levels' words, tile sounds and scout pay must not change.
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
const SR: any = await import(path.join(here, 'src/lib/scoutReport.ts'));
const RX: any = await import(path.join(here, 'src/balance/readingExtras.ts'));
const TR: any = await import(path.join(here, 'src/lib/teacherReport.ts'));
const BASE = process.env.BASE;
const LB: any = BASE ? await import(path.join(BASE, 'src/data/level1.ts')) : null;
const AB: any = BASE ? await import(path.join(BASE, 'src/lib/audio.ts')) : null;
const SB: any = BASE ? await import(path.join(BASE, 'src/lib/speech.ts')) : null;
const SRB: any = BASE ? await import(path.join(BASE, 'src/lib/scoutReport.ts')) : null;
let n = 0, pass = 0;
function ok(name: string, fn: () => void) { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message); } }
const keys = (tiles: string[], pattern: string, t = 1, vs?: string) => tiles.map((_, i) => A.tileSoundKey(tiles, i, { pattern, vowelSound: vs, targetTileIdx: t }));

ok('tile sounds: open, flex and y_e parts are syl: clips; the y in fly plays long i', () => {
  assert.deepEqual(keys(['ro', 'bot'], 'open'), ['syl:ro', 'syl:bot']);
  assert.deepEqual(keys(['o', 'pen'], 'open'), ['syl:o', 'syl:pen']);
  assert.deepEqual(keys(['cab', 'in'], 'flex'), ['syl:cab', 'syl:in']);
  assert.deepEqual(keys(['hap', 'py'], 'y_e'), ['syl:hap', 'syl:py']);
  assert.deepEqual(keys(['hea', 'vy'], 'y_e', 1, 'ea_short'), ['syl:hea', 'syl:vy']);
  assert.deepEqual(keys(['fl', 'y'], 'y_i'), ['fl', 'i_e']);
  assert.deepEqual(keys(['wh', 'y'], 'y_i'), ['wh', 'i_e']);
  assert.deepEqual(keys(['sh', 'y'], 'y_i'), ['sh', 'i_e']);
  for (const p of ['compound', 'vccv', 'open', 'flex', 'y_e']) assert.ok(A.isSyllablePattern(p), p);
  assert.ok(!A.isSyllablePattern('y_i'));
});
ok('four rule cards with their lines, Spanish tips and lock colours', () => {
  const want: Record<string, [string, string]> = {
    open: ['rule.open.v1', 'One consonant in the middle? Split the word in front of it. The first part ends in a vowel, so the vowel is long: ro, bot, robot.'],
    flex: ['rule.flex.v1', 'If the long sound does not make a word you know, flex it. Split after the consonant and try the short sound: cab, in, cabin.'],
    y_i: ['rule.y_i.v1', 'At the end of a short word, y says long i, like in fly.'],
    y_e: ['rule.y_e.v1', 'At the end of a longer word, y says long e, like in happy.'],
  };
  const hud = fs.readFileSync('src/components/BattleHUD.tsx', 'utf8');
  for (const [k, [id, line]] of Object.entries(want)) {
    const r = L.getPatternRule(k);
    assert.equal(r.ruleAudioId, id); assert.equal(r.ruleLine, line);
    assert.ok(E.getSpanishRuleTip(k)?.tipEs && E.getSpanishRuleTip(k)?.bridgeEs, k);
    assert.ok(hud.includes(`  ${k}: LOCK_STYLE_PALETTE[`), k);
  }
  assert.equal(L.getPatternRule('y_i').sound, 'i_e'); assert.equal(L.getPatternRule('y_i').word, 'fly');
  if (LB) assert.deepEqual(Object.keys(L.PATTERN_RULES).filter((k) => !(k in LB.PATTERN_RULES)), ['open', 'flex', 'y_i', 'y_e']);
});
ok('every older level: words, tile sounds and speech keys unchanged', () => {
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
  assert.ok(words > 1500, String(words));
});
const reply = (heard: string, acc: number, ph: Array<[string, number]>) => ({ status: 'Success', heard, word: { word: heard, accuracy: acc, error: 'None', phonemes: ph.map(([p, score]) => ({ p, score })) } });
const sc = (w: string, pattern: string, r: any) => S.scoreAzureWord(r, w, false, { pattern, grace: false, profile: null, spanishL1: false });
ok('speech: open, flex and y_e words read whole pass; a vowel-only first part (open) and a vowel ending (hero) pass', () => {
  assert.equal(sc('robot', 'open', reply('robot', 86, [['r', 88], ['oʊ', 85], ['b', 86], ['ɑ', 70], ['t', 88]])).outcome, 'match');
  assert.equal(sc('open', 'open', reply('open', 84, [['oʊ', 86], ['p', 84], ['ə', 40], ['n', 82]])).outcome, 'match');
  assert.equal(sc('hero', 'open', reply('hero', 82, [['h', 84], ['ɪ', 80], ['r', 82], ['oʊ', 84]])).outcome, 'match');
  assert.equal(sc('zero', 'open', reply('zero', 80, [['z', 80], ['ɪ', 78], ['r', 82], ['oʊ', 80]])).outcome, 'match');
  assert.equal(sc('cabin', 'flex', reply('cabin', 78, [['k', 86], ['æ', 82], ['b', 84], ['ə', 30], ['n', 80]])).outcome, 'match');
  assert.equal(sc('happy', 'y_e', reply('happy', 88, [['h', 86], ['æ', 88], ['p', 86], ['i', 88]])).outcome, 'match');
  assert.equal(sc('heavy', 'y_e', reply('heavy', 80, [['h', 82], ['ɛ', 80], ['v', 78], ['i', 84]])).outcome, 'match');
});
ok('speech: the first part only is a miss (ro for robot, hap for happy); a mumble is a miss', () => {
  const r = sc('robot', 'open', reply('row', 40, [['r', 88], ['oʊ', 85], ['b', 5], ['ɑ', 0], ['t', 2]]));
  assert.equal(r.outcome, 'miss'); assert.ok(r.note.includes('second part missing'), r.note);
  assert.equal(sc('happy', 'y_e', reply('hap', 42, [['h', 86], ['æ', 88], ['p', 70], ['i', 3]])).outcome, 'miss');
  assert.equal(sc('pilot', 'open', reply('pilot', 30, [['p', 30], ['aɪ', 35], ['l', 20], ['ə', 25], ['t', 28]])).outcome, 'miss');
  assert.deepEqual(S.inferWordPatterns('robot', 'open'), ['open']);
  assert.deepEqual(S.inferWordPatterns('happy', 'y_e'), ['y_e']);
});
ok('speech: fly wants long i; "flee" or "flih" is a miss', () => {
  assert.equal(sc('fly', 'y_i', reply('fly', 88, [['f', 88], ['l', 86], ['aɪ', 90]])).outcome, 'match');
  assert.equal(sc('sky', 'y_i', reply('sky', 86, [['s', 88], ['k', 86], ['aɪ', 86]])).outcome, 'match');
  const r = sc('fly', 'y_i', reply('flee', 40, [['f', 88], ['l', 86], ['i', 20, ] as any]));
  assert.equal(r.outcome, 'miss', r.note);
  const best = { status: 'Success', heard: 'flee', word: { word: 'flee', accuracy: 45, error: 'None', phonemes: [{ p: 'f', score: 88 }, { p: 'l', score: 86 }, { p: 'aɪ', score: 15, best: [{ p: 'i', score: 90 }, { p: 'aɪ', score: 15 }] }] } };
  assert.equal(S.scoreAzureWord(best, 'fly', false, { pattern: 'y_i', grace: false, profile: null, spanishL1: false }).outcome, 'miss');
});
const lvl6 = (num: number) => ({ ...L.LEVELS['w6-l1'], id: num === 1 ? 'w6-l1' : `w6-l${num}`, num });
ok('the bonus is on from W6-L2: World 5 and Skyport Docks keep their pay', () => {
  assert.equal(RX.scoutBonusOn(L.LEVELS['w6-l1']), false);
  assert.equal(RX.scoutBonusOn(L.LEVELS['w5-l2']), false);
  assert.equal(RX.scoutBonusOn(lvl6(2)), true);
  assert.equal(RX.scoutBonusOn({ worldId: 'w7', num: 1 }), true);
  assert.equal(RX.getReadingExtrasRule(L.LEVELS['w6-l1']).scoutBonus, false);
  assert.equal(RX.getReadingExtrasRule(lvl6(2)).scoutBonus, true);
  if (SRB) for (const id of ['w5-l2', 'w5-l4', 'w6-l1']) for (const sp of [true, false]) {
    assert.equal(SR.scoutReadPay(L.LEVELS[id], sp), SRB.scoutReadPay(LB.LEVELS[id], sp), id);
    for (const r of ['first', 'second', 'miss']) assert.equal(SR.scoutQuestionPay(L.LEVELS[id], sp, r), SRB.scoutQuestionPay(LB.LEVELS[id], sp, r), id + r);
  }
});
ok('bonus pay in World 6: Ready 21 / 14, shown 62 / 41, hidden 89 / 59, second chance 41 / 27, miss 5, Expert second 9; button +27 / +18', () => {
  const lv = lvl6(2);
  const p = (sp: boolean, s: string) => SR.scoutBonusPay(lv, sp, s);
  assert.deepEqual(['ready', 'show', 'hide', 'second', 'miss', 'expertSecond'].map((s) => p(true, s)), [21, 62, 89, 41, 5, 9]);
  assert.deepEqual(['ready', 'show', 'hide', 'second', 'miss', 'expertSecond'].map((s) => p(false, s)), [14, 41, 59, 27, 5, 9]);
  assert.equal(SR.scoutHideBonus(lv, true), 27); assert.equal(SR.scoutHideBonus(lv, false), 18);
  assert.equal(SR.SCOUT_BONUS_TEXT.hide(27), 'Hide the report: +27 bonus');
});
const run = (diff: string, acts: any[], sp = true) => {
  const lv = lvl6(2); let st = SR.scoutBonusStart(); let paid = 0; const pays: number[] = [];
  for (const a of acts) { const r = SR.scoutBonusAct(lv, sp, diff, 'jet', st, a); st = r.state; paid += r.pay; pays.push(r.pay); }
  return { st, paid, pays };
};
const R = { type: 'ready' }, K = { type: 'keep' }, H = { type: 'hide' }, P = (c: string) => ({ type: 'pick', choice: c });
ok('card steps: keep and right 83; hide and right 110; hide, miss, right 62; hide, two misses 26; keep and miss 26', () => {
  let r = run('normal', [R, K, P('jet')]); assert.equal(r.paid, 83); assert.equal(r.st.result, 'show'); assert.equal(r.st.phase, 'done');
  r = run('normal', [R, H, P('jet')]); assert.equal(r.paid, 110); assert.equal(r.st.result, 'hide');
  r = run('normal', [R, H, P('bot')]); assert.equal(r.st.phase, 'question'); assert.equal(r.st.lookBack, true); assert.deepEqual(r.st.missed, ['bot']); assert.equal(r.paid, 21);
  assert.equal(SR.scoutReportVisible(r.st), true);
  r = run('normal', [R, H, P('bot'), P('jet')]); assert.equal(r.paid, 62); assert.equal(r.st.result, 'second');
  r = run('normal', [R, H, P('bot'), P('bot'), P('wing')]); assert.equal(r.paid, 26); assert.equal(r.st.result, 'miss'); assert.deepEqual(r.st.missed, ['bot', 'wing']);
  r = run('normal', [R, K, P('bot')]); assert.equal(r.paid, 26); assert.equal(r.st.result, 'miss');
  r = run('expert', [R, K, P('bot'), P('jet')]); assert.equal(r.paid, 30); assert.equal(r.st.result, 'expertSecond');
  r = run('expert', [R, H, P('bot'), P('wing')]); assert.equal(r.st.result, 'miss'); assert.equal(r.paid, 26);
  r = run('easy', [R, H, P('jet')], false); assert.equal(r.paid, 73);
});
ok('card steps: the report is hidden after Hide until a miss; out-of-order taps do nothing; no double pay', () => {
  let r = run('normal', [R, H]); assert.equal(SR.scoutReportVisible(r.st), false);
  r = run('normal', [R]); assert.equal(SR.scoutReportVisible(r.st), true);
  r = run('normal', [P('jet'), K, R, R, K, H, P('jet'), P('jet'), R]); assert.equal(r.paid, 83); assert.equal(r.st.hidden, false);
  r = run('normal', [R, H, P('jet')]); assert.deepEqual(SR.scoutBonusRecord(r.st), { hidden: true, firstRight: true });
  r = run('normal', [R, H, P('bot'), P('jet')]); assert.deepEqual(SR.scoutBonusRecord(r.st), { hidden: true, firstRight: false });
  r = run('normal', [R, K, P('jet')]); assert.deepEqual(SR.scoutBonusRecord(r.st), { hidden: false, firstRight: true });
  assert.equal(SR.scoutBonusRecord(run('normal', [R, H]).st), null);
});
ok('the dare shows once per device; its words are all in the card text', () => {
  assert.equal(SR.scoutDareSeen(), false); SR.markScoutDareSeen(); assert.equal(SR.scoutDareSeen(), true);
  assert.equal(SR.SCOUT_BONUS_TEXT.dare, 'You made it this far, so you get a new dare. Hide the report, then answer, and win a bonus. If you miss, the report will come back and you get one more chance.');
  assert.equal(SR.SCOUT_BONUS_TEXT.dareAudioId, 'scout.dare.v1');
});
ok('level record: two scout counts (cards, hidden, hidden right first pick); none on a level without the bonus', () => {
  TR.setStudentCode && TR.setStudentCode(TR.makeStudentCode('RR', () => 0.3));
  const end = { win: true, stars: 3, waves: 7, anchor: 20, words: 30, firstTry: 25, runes: 4, runeFirst: 3, supports: { ellSupports: [], readingSupports: [], voiceAdaptations: [] }, use: {} };
  TR.startBattleLog('w6-l2', 'normal');
  TR.logScoutCard({ hidden: true, firstRight: true }); TR.logScoutCard({ hidden: true, firstRight: false }); TR.logScoutCard({ hidden: false, firstRight: true });
  const rec = TR.finishBattleLog(end);
  assert.ok(rec, 'record made (student code set)');
  assert.deepEqual(rec.scout, { cards: 3, hidden: 2, hiddenRight: 1 });
  TR.startBattleLog('w6-l1', 'normal');
  assert.equal(TR.finishBattleLog(end).scout, null);
});
ok('the card wires the bonus (Keep, Hide, Look back, one more chance, directions) and logs the record', () => {
  const f = fs.readFileSync('src/components/ScoutReportCard.tsx', 'utf8');
  for (const id of ['scout-report-keep', 'scout-report-hide', 'scout-report-look-back', 'scout-report-one-more', 'scout-report-directions', 'scout-report-dare', 'scout-report-text'])
    assert.ok(f.includes(`data-testid="${id}"`), id);
  assert.ok(f.includes('logScoutCard(rec)'));
});
console.log(`${pass} of ${n} passed`);
process.exit(pass === n ? 0 : 1);
