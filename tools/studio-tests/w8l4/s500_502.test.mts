// S-500 to S-502 test (Claude's, not copied into the Studio): Blackout Hollow words, mixed locks, orders and passage cards.
// Run from a Studio copy root: BASE=<the Studio before S-500> IPA=<w8l4_list.py --mic OUT.json> node_modules/.bin/tsx <this file>
// WORLD=1 after S-506 (the level then has its own map and waves). CLIPS=1 after S-504 also needs a clip for everything.
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
import * as path from 'node:path';
const store: Record<string, string> = {};
(globalThis as any).localStorage = { getItem: (k: string) => store[k] ?? null, setItem: (k: string, v: string) => { store[k] = String(v); }, removeItem: (k: string) => { delete store[k]; } };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const here = process.cwd(), BASE = process.env.BASE!;
const imp = (r: string, f: string) => import(path.join(r, f)) as Promise<any>;
const L = await imp(here, 'src/data/level1.ts'), S = await imp(here, 'src/lib/speech.ts'), A = await imp(here, 'src/lib/audio.ts'), T = await imp(here, 'src/lib/tapCheck.ts'), E = await imp(here, 'src/data/ellSpanish.ts');
const X = await imp(here, 'src/data/greekWords.ts'), Y = await imp(here, 'src/data/latinWords.ts'), LR = await imp(here, 'src/lib/lockRule.ts'), M = await imp(here, 'src/lib/metrics.ts'), B = await imp(here, 'src/data/battleOrders.ts'), BG = await imp(here, 'src/data/buildGround.ts');
const PH = await imp(here, 'src/data/phrases.ts'), PC = await imp(here, 'src/lib/phraseCard.ts'), PS = await imp(here, 'src/data/passages.ts'), PL = await imp(here, 'src/lib/passageCard.ts');
const LB = await imp(BASE, 'src/data/level1.ts'), AB = await imp(BASE, 'src/lib/audio.ts'), SB = await imp(BASE, 'src/lib/speech.ts'), BB = await imp(BASE, 'src/data/battleOrders.ts'), PB = await imp(BASE, 'src/data/phrases.ts'), EB = await imp(BASE, 'src/data/ellSpanish.ts');
let n = 0, pass = 0;
function ok(name: string, fn: () => void) { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message.slice(0, 1500)); } }
const js = (a: any) => JSON.stringify(a, (_k, v) => (typeof v === 'function' ? String(v) : v));
const IPA = JSON.parse(fs.readFileSync(process.env.IPA!, 'utf8')) as Record<string, string[]>;
const lv = L.LEVELS['w8-l4'], all = [...lv.realWords, ...lv.runes], REAL: string[] = lv.realWords.map((e: any) => e.w);
const entry = (w: string) => all.find((e: any) => e.w === w);
const keys = (e: any) => e.tiles.map((_: string, i: number) => A.tileSoundKey(e.tiles, i, { pattern: e.pattern, vowelSound: e.vowelSound, targetTileIdx: e.targetTileIdx }));
const LOCKS = ['con_com', 'in_im', 'ex_sub', 'inter_trans'], OLD = new Set([...LB.LEVELS['w8-l1'].realWords, ...LB.LEVELS['w8-l2'].realWords, ...LB.LEVELS['w8-l3'].realWords].map((e: any) => e.w)), NEW = REAL.filter((w) => !OLD.has(w));
const info = (w: string): any => Y.latinOf(w) && Y.isLatinPattern(entry(w).pattern) ? Y.latinOf(w) : X.greekOf(w), lockOf = (e: any) => LR.lockKeyFor(e.pattern, lv.lockGroups);
type Ph = [string, number, string?];
const reply = (w: string, acc: number, ph: Ph[]) => ({ status: 'Success', heard: w, word: { word: w, accuracy: acc, error: 'None', phonemes: ph.map(([p, score, top]) => ({ p, score, best: [{ p: top || p, score: top ? 100 : score }] })) } });
const sc = (w: string, r: any, o: any = {}) => S.scoreAzureWord(r, w, false, { pattern: entry(w).pattern, grace: false, spanishL1: false, profile: null, ...o });
const MODES = [{}, { grace: true }, { spanishL1: true }, { grace: true, spanishL1: true }];

ok('Blackout Hollow follows Hydra Pools: four mixed locks of 16, 64 words, 12 made-up words', () => {
  assert.equal(lv.worldId, 'w8'); assert.equal(lv.num, 4); assert.equal(lv.name, 'Blackout Hollow'); assert.deepEqual(lv.vowels, LOCKS); assert.equal(L.LEVELS['w8-l3'].nextLevelId, 'w8-l4'); assert.equal(lv.nextLevelId, undefined);
  assert.deepEqual(L.WORLDS.w8.levelIds, ['w8-l1', 'w8-l2', 'w8-l3', 'w8-l4']); assert.equal(L.LEVEL_ORDER.at(-1), 'w8-l4'); assert.ok(BG.BUILD_GROUND['w8-l4']?.length); assert.ok(!lv.defenders.includes('net') && !lv.waterPolys.length);
  const c: any = {}, r: any = {}; for (const e of lv.realWords) c[lockOf(e)] = (c[lockOf(e)] || 0) + 1; for (const e of lv.runes) r[lockOf(e)] = (r[lockOf(e)] || 0) + 1;
  assert.deepEqual(c, Object.fromEntries(LOCKS.map((k) => [k, 16]))); assert.deepEqual(r, Object.fromEntries(LOCKS.map((k) => [k, 3]))); assert.equal(NEW.length, 24); assert.equal(new Set(all.map((e: any) => e.w)).size, 76);
});
ok('the 40 words that come back are the built rows', () => {
  for (const w of REAL.filter((x) => OLD.has(x))) { const o = [...LB.LEVELS['w8-l1'].realWords, ...LB.LEVELS['w8-l2'].realWords, ...LB.LEVELS['w8-l3'].realWords].find((e: any) => e.w === w); assert.equal(js(entry(w)), js(o), w); }
});
ok('every word: tiles spell it, each tile has its own sound, choices differ and are never made up, two meanings', () => {
  const runeSet = new Set(L.LEVEL_ORDER.flatMap((id: string) => L.LEVELS[id].runes.map((e: any) => e.w)));
  for (const e of all) { const i = info(e.w); assert.ok(i, e.w); assert.equal(e.tiles.join(''), e.w); assert.deepEqual(keys(e), i.sounds, e.w); assert.equal(new Set([e.w, ...e.options]).size, 3, e.w); assert.ok(!e.tiles.includes('meth'), e.w);
    if (e.kind === 'rune') { assert.ok(e.noSpeak && e.azureRef === e.w, e.w); assert.ok(e.options.every((o: string) => runeSet.has(o) || /^(un|mis|re|dis)/.test(o)), e.w); } else { assert.ok(E.WORD_GLOSSES[e.w]?.es && E.WORD_GLOSSES[e.w]?.enDef, e.w); assert.ok(e.options.every((o: string) => !runeSet.has(o)), e.w); } }
  for (const s of ['w8-l04-open-v1-1', 'w8-l04-vic-v1-1', 'w8-l04-def-v1-1']) assert.ok(E.SPANISH_CUTSCENE_CAPTIONS[s]?.length, s);
});
ok('a lock shows its own name; every other level keeps the names it had; a word shows the card of its own older lock', () => {
  const pr = M.loadProgress ? M.loadProgress() : { patterns: {}, levelPatterns: {} }; const names = M.getPatternLocks(pr, lv.vowels, 10, 9, 'w8-l4').map((x: any) => x.label); assert.deepEqual(names, LOCKS.map((k) => lv.lockNames[k].label)); assert.equal(new Set(LOCKS.map((k) => lv.lockNames[k].shortLabel)).size, 4);
  for (const id of L.LEVEL_ORDER) if (!['w8-l3', 'w8-l4'].includes(id)) { assert.equal(L.LEVELS[id].lockNames, undefined, id); assert.deepEqual(M.getPatternLocks(pr, L.LEVELS[id].vowels, 10, 9, id).map((x: any) => x.label), L.LEVELS[id].vowels.map((k: string) => L.getPatternRule(k).label), id); }
  for (const e of all) assert.ok(L.PATTERN_RULES[e.pattern]?.ruleAudioId, e.w); assert.equal(Object.keys(L.PATTERN_RULES).length, Object.keys(LB.PATTERN_RULES).length);
  assert.equal(Y.latinCardOf('inhabit'), undefined); assert.equal(Y.latinCardOf('immigrate'), 'n_to_m'); assert.equal(Y.latinCardOf('communicate'), 'n_to_m'); assert.equal(X.greekCardOf('telepathy'), 'strong_beat'); assert.equal(X.greekCardOf('altimeter'), 'strong_beat'); assert.equal(X.greekCardOf('graphed'), 'ph_f'); assert.equal(X.greekCardOf('biofuel'), undefined);
});
ok('a read counts toward the mixed lock', () => {
  let p: any = { settings: {}, totalForged: 0, patterns: {}, levelPatterns: {} }; for (const w of ['construct', 'telepathy', 'autofocus', 'connect']) p = M.recordPatternRead(p, entry(w).pattern, true, 'w8-l4', lv.mastery, lv.lockGroups); assert.equal(p.levelPatterns['w8-l4'].con_com.reads.length, 4); assert.deepEqual(Object.keys(p.levelPatterns['w8-l4']), ['con_com']); assert.equal(p.patterns.tele_auto.reads.length, 2);
});
ok('older levels: levels, words, tile sounds, speech keys, orders, phrases and meanings unchanged (Hydra Pools only gains its next level)', () => {
  for (const id of LB.LEVEL_ORDER) { const a = { ...L.LEVELS[id] }, b = { ...LB.LEVELS[id] }; if (id === 'w8-l3') { delete a.nextLevelId; delete b.nextLevelId; } assert.equal(js(a), js(b), id); assert.equal(js(B.BATTLE_ORDER_BANKS[id]), js(BB.BATTLE_ORDER_BANKS[id]), id); assert.equal(js(PH.PHRASE_BANKS[id]), js(PB.PHRASE_BANKS[id]), id);
    for (const e of [...a.realWords, ...a.runes]) { const o = { pattern: e.pattern || a.vowels[0], vowelSound: e.vowelSound, targetTileIdx: e.targetTileIdx }, t = e.tiles || e.w.split(''); assert.deepEqual(t.map((_: string, i: number) => A.tileSoundKey(t, i, o)), t.map((_: string, i: number) => AB.tileSoundKey(t, i, o)), e.w); assert.deepEqual(S.inferWordPatterns(e.w, e.pattern), SB.inferWordPatterns(e.w, e.pattern), e.w); } }
  for (const w in EB.WORD_GLOSSES) assert.equal(js(E.WORD_GLOSSES[w]), js(EB.WORD_GLOSSES[w]), w);
  for (const id of ['w8-l1', 'w8-l2']) for (const p of PH.PHRASE_BANKS[id]) for (const t of [p.text, ...p.others]) { assert.equal(PC.phraseClip(t), t); assert.deepEqual(PC.phraseTokens(t), PC.phraseWords(t)); }
});
ok('48 battle orders, 12 for each lock: the key is in the order, the choices are not', () => {
  const o = B.BATTLE_ORDER_BANKS['w8-l4']; assert.equal(o.length, 48); assert.equal(new Set(o.map((x: any) => x.id)).size, 48); const c: any = {};
  for (const x of o) { const w = x.text.toLowerCase().match(/[a-z']+/g); assert.ok(w.includes(x.key) && !x.others.some((y: string) => w.includes(y)), x.id); const e = entry(x.key); assert.ok(e, x.id); c[lockOf(e)] = (c[lockOf(e)] || 0) + 1; const hid = B.battleOrderTokens(x).filter((t: any) => t.hidden); assert.equal(hid.length, 1, x.id); assert.equal(hid[0].word, x.key, x.id); assert.equal(B.battleOrderTokens(x).map((t: any) => t.text).join(''), x.text, x.id); }
  assert.deepEqual(c, { con_com: 12, in_im: 12, ex_sub: 12, inter_trans: 12 });
});
ok('mic: all 64 words read clearly pass, in every mode', () => {
  const bad: string[] = []; for (const w of REAL) for (const m of MODES) { const r = sc(w, reply(w, 88, IPA[w].map((p) => [p, 88] as Ph)), m); if (r.outcome !== 'match' || r.diagnostic.doubt) bad.push(w + ' ' + r.note); } assert.deepEqual(bad, []);
});
ok('mic: a new word with its first part left off is a Sound check in every mode, with the rest of the word as the partner', () => {
  const bad: string[] = []; const n: any = { con: 3, com: 3, in: 2, im: 2, ex: 3, sub: 3, inter: 4, trans: 5 };
  for (const w of NEW) { const p = info(w), k = p.first || (p.base && n[p.prefix]); if (!k) continue;
    for (const m of MODES) { const r = sc(w, reply('x', 65, IPA[w].map((q, i) => (i < k ? [q, 2, IPA[w][k]] : [q, 92]) as Ph)), m); if (!(r.outcome === 'miss' && r.diagnostic.kind === 'ending' && r.diagnostic.heard === p.base)) bad.push(`${w} ${r.outcome} ${r.diagnostic.kind} ${r.note}`); }
    const r = sc(w, reply('x', 40, IPA[w].map((q, i) => (i >= k ? [q, 3, 'g'] : [q, 95]) as Ph))); if (r.outcome !== 'miss' || r.diagnostic.kind === 'ending') bad.push(`${w} other rest ${r.outcome} ${r.note}`); }
  assert.deepEqual(bad, []);
});
ok('mic: telepathy and altimeter with the beat in the old place are never a clean pass by another word', () => {
  assert.equal(T.decideGreekCheck('altimeter', X.greekOf('altimeter'), '', ['speedometer']), null); assert.equal(T.decideGreekCheck('altimeter', X.greekOf('altimeter'), '', ['alti meter']).partner, ''); assert.equal(T.decideGreekCheck('topographic', X.greekOf('topographic'), '', ['photographic']), null);
  assert.equal(IPA.telepathy[X.GREEK_LOUD_VOWEL.telepathy[0]], 'ɛ'); assert.equal(IPA.altimeter[X.GREEK_LOUD_VOWEL.altimeter[0]], 'ɪ');
});
const bank = PS.PASSAGE_BANKS['w8-l4'], doc = fs.readFileSync(process.env.DOC!, 'utf8');
ok('8 passages, two a lock, word for word from the doc; every question blanks another sentence and the choices are not in the passage', () => {
  assert.equal(bank.length, 8); assert.deepEqual(Object.keys(PS.PASSAGE_BANKS), ['w8-l4']); const c: any = {}, marks: any = {}; const ids = new Set([...Object.values(PH.PHRASE_BANKS).flat(), ...Object.values(B.BATTLE_ORDER_BANKS).flat()].map((x: any) => x.id));
  for (const p of bank) { const e = entry(p.word), text = p.sentences.join(' '), w = PC.phraseWords(text); assert.ok(e && w.includes(p.word), p.id); assert.ok(!ids.has(p.id)); c[lockOf(e)] = (c[lockOf(e)] || 0) + 1; assert.ok(doc.includes('> ' + text + '\n'), text); assert.ok(w.length >= 18 && w.length <= 26); assert.deepEqual(p.sentences.flatMap(PL.passageTokens).map((t: any) => t.word), w); assert.equal(p.sentences.flatMap(PL.passageTokens).map((t: any) => t.shown).join(' '), text);
    for (const m of PL.passageMarks(p.sentences)) marks[m] = (marks[m] || 0) + 1; assert.deepEqual(p.questions.map((q: any) => q.sentence).sort(), [1, 2, 3]);
    for (const q of p.questions) { assert.equal(PC.phraseWords(p.sentences[q.sentence - 1]).filter((x: string) => x === q.answer).length, 1); assert.ok(!q.others.some((o: string) => w.includes(o))); assert.equal(new Set([q.answer, ...q.others]).size, 3); } }
  assert.deepEqual(c, Object.fromEntries(LOCKS.map((k) => [k, 2]))); assert.deepEqual(marks, { comma: 4, question: 4, exclamation: 4, quote: 4 });
  for (const l of PS.PASSAGE_READ_LINES) assert.ok(doc.includes('> ' + l.line + '\n') && l.es); assert.ok(doc.includes('> ' + PS.READ_AGAIN.line) && doc.includes(PS.READ_AGAIN.es));
});
ok('the deck: 2 to 4 words between reads, three reads of one passage in a row, then another; 3000 battles', () => {
  for (let g = 0; g < 3000; g++) { const d = new PL.PassageDeck(); const seen: string[] = []; for (let r = 0; r < 12; r++) { let k = 0; while (!d.due(9)) { d.noteWord(); k++; } assert.ok(k >= 2 && k <= 4, String(k)); assert.ok(!d.due(2) && !d.due(3) && d.due(1) && d.due(4)); const t = d.take(bank); assert.equal(t.read, (r % 3) + 1); assert.equal(t.before.length, r % 3); if (t.read === 1) { assert.ok(!seen.includes(t.passage.id)); seen.push(t.passage.id); } else assert.equal(t.passage.id, seen.at(-1)); d.done(null); } }
  const d = new PL.PassageDeck(); d.take(bank, () => [bank[5]]); assert.equal(d.take(bank).passage.id, bank[5].id);
});
ok('a read is right at 9 words in 10; a light little word is no miss, a left out one is; a sentence nobody read is named', () => {
  const mk = (bad: Record<string, any> = {}) => bank[0].sentences.map((t: string, s: number) => PC.phraseWords(t).map((w: string, i: number) => ({ w, ok: true, skipped: false, ...(bad[`${s}:${i}`] || {}) }))), x = { ok: false }, y = { ok: false, skipped: true };
  const p = (b: any) => PL.checkPassage(mk(b)); assert.deepEqual([p({}).right, p({}).total, p({}).pass], [25, 25, true]); assert.ok(p({ '0:1': x, '1:2': x }).pass); assert.ok(!p({ '0:1': x, '1:2': x, '2:3': x }).pass); assert.equal(p({ '0:0': x, '0:3': x, '1:1': x, '2:2': x }).right, 25); assert.equal(p({ '0:0': y }).right, 24); assert.deepEqual(p({ '0:1': x, '1:2': x }).missedWords, ['scout', 'captain']);
  const gone = PL.checkPassage([mk()[0], mk()[1].map((m: any) => ({ ...m, ...y })), mk()[2]]); assert.deepEqual(gone.unheard, [1]); assert.ok(!gone.pass);
});
ok('the gain line and the pace: only with reads aloud, never a number for a tap read', () => {
  const s = (right: number, wcpm: number) => ({ right, total: 22, wcpm }), r = (a: any, b = a) => ({ first: a, last: b });
  assert.equal(PL.passageGainLine([r(s(19, 50), s(22, 60))], r(s(22, 70))).line, 'First read: 19 of 22 words. This read: 22 of 22.'); assert.equal(PL.passageGainLine([], r(s(22, 70))), null); assert.equal(PL.passageGainLine([null], r(s(22, 70))), null); assert.equal(PL.passageGainLine([r(s(19, 50))], null), null);
  assert.deepEqual(PL.passagePace([r(s(19, 50)), null, r(s(22, 70))]), [{ read: 1, wcpm: 50 }, { read: 3, wcpm: 70 }]); assert.deepEqual(PL.passagePace([null, null, r(s(22, 70))]), []);
});
ok('the quiet rule: a phrase card still waits 4 seconds; a passage waits 6 and starts again at each sentence', () => {
  const run = (q: any, plan: Array<[number, number]>) => { let t = 0; for (const [ms, rms] of plan) for (let k = 0; k < ms / 20; k++) { t += 20; if (q.hear(rms, t)) return t; } return 0; };
  const a = run(new PC.PhraseQuiet(), [[600, 0.002], [2000, 0.1], [8000, 0.002]]); assert.ok(a >= 6500 && a <= 6700, String(a)); const b = run(new PC.PhraseQuiet(PL.PASSAGE_QUIET_MS), [[600, 0.002], [2000, 0.1], [8000, 0.002]]); assert.ok(b >= 8500 && b <= 8700, String(b));
  const q = new PC.PhraseQuiet(PL.PASSAGE_QUIET_MS); run(q, [[600, 0.002], [2000, 0.1], [3000, 0.002]]); q.nextSentence(); let hit = false, t = 5600; for (let k = 0; k < 500; k++) { t += 20; hit = hit || q.hear(0.002, t); } assert.ok(!hit, 'no voice yet in the new sentence, so it never ends by itself');
});
ok('mark lines: a comma card shows the comma and the period, every other card its own mark, all with Spanish', () => {
  assert.deepEqual(Object.fromEntries(Object.entries(PH.MARK_LINES).map(([k, v]: any) => [k, v.map((x: any) => x.id)])), { comma: ['rule.mark_comma.v1', 'rule.mark_period.v1'], question: ['rule.mark_question.v1'], exclamation: ['rule.mark_exclamation.v1'], quote: ['rule.mark_quote.v1'] });
  for (const v of Object.values(PH.MARK_LINES) as any[]) for (const x of v) assert.ok(x.line.length > 20 && x.es.length > 20);
});
if (!process.env.WORLD) ok('stand-in: Hydra Pools map, waves and health until the World batch', () => { for (const k of ['pathUv', 'waves', 'balance', 'campUv']) assert.equal(js(lv[k]), js(L.LEVELS['w8-l3'][k]), k); });
if (process.env.CLIPS) ok('clips: every word, choice, base, tile, order word, passage word and passage line is recorded', () => {
  const man = Object.assign({}, ...['words', 'words2'].map((d) => JSON.parse(fs.readFileSync(`public/assets/audio/${d}/manifest.json`, 'utf8')).en)), ui = JSON.parse(fs.readFileSync('public/assets/audio/ui/manifest.json', 'utf8')).en, miss = new Set<string>(), need = (k: string) => { if (!man[k]) miss.add(k); };
  for (const e of all) { [e.w, ...e.options].forEach(need); for (const k of keys(e)) if (k !== 't') need(k.startsWith('base:') ? k.slice(5) : k); if (info(e.w).base) need(info(e.w).base); }
  for (const o of B.BATTLE_ORDER_BANKS['w8-l4']) [...o.text.toLowerCase().match(/[a-z']+/g), o.key, ...o.others].forEach(need); for (const p of bank) { p.sentences.flatMap(PC.phraseWords).forEach(need as any); for (const q of p.questions) [q.answer, ...q.others].forEach(need); if (!ui[PL.passageClip(p.id)]) miss.add(p.id); }
  for (const x of [...PS.PASSAGE_READ_LINES, PS.READ_AGAIN]) if (!ui[x.id]) miss.add(x.id); assert.deepEqual([...miss], []);
});
console.log(`${pass} of ${n} passed`); process.exit(pass === n ? 0 : 1);
