// S-478 to S-480 test (Claude's, not copied into the Studio): Hydra Pools words, mixed locks, orders and sentence cards.
// Run from a Studio copy root: BASE=<the Studio before S-478> IPA=<w8l3_list.py --mic OUT.json> node_modules/.bin/tsx <this file>
// WORLD=1 after S-484 (the level then has its own map and waves). CLIPS=1 after S-482 also needs a clip for everything.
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
const PH = await imp(here, 'src/data/phrases.ts'), PC = await imp(here, 'src/lib/phraseCard.ts');
const LB = await imp(BASE, 'src/data/level1.ts'), AB = await imp(BASE, 'src/lib/audio.ts'), SB = await imp(BASE, 'src/lib/speech.ts'), BB = await imp(BASE, 'src/data/battleOrders.ts'), PB = await imp(BASE, 'src/data/phrases.ts'), EB = await imp(BASE, 'src/data/ellSpanish.ts');
let n = 0, pass = 0;
function ok(name: string, fn: () => void) { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message.slice(0, 1500)); } }
const js = (a: any) => JSON.stringify(a, (_k, v) => (typeof v === 'function' ? String(v) : v));
const IPA = JSON.parse(fs.readFileSync(process.env.IPA!, 'utf8')) as Record<string, string[]>;
const lv = L.LEVELS['w8-l3'], all = [...lv.realWords, ...lv.runes], REAL: string[] = lv.realWords.map((e: any) => e.w);
const entry = (w: string) => all.find((e: any) => e.w === w);
const keys = (e: any) => e.tiles.map((_: string, i: number) => A.tileSoundKey(e.tiles, i, { pattern: e.pattern, vowelSound: e.vowelSound, targetTileIdx: e.targetTileIdx }));
const LOCKS = ['con_com', 'ex_sub', 'tele_auto', 'bio_geo'], OLD = new Set([...LB.LEVELS['w8-l1'].realWords, ...LB.LEVELS['w8-l2'].realWords].map((e: any) => e.w)), NEW = REAL.filter((w) => !OLD.has(w));
const info = (w: string): any => Y.latinOf(w) && Y.isLatinPattern(entry(w).pattern) ? Y.latinOf(w) : X.greekOf(w), lockOf = (e: any) => LR.lockKeyFor(e.pattern, lv.lockGroups);
type Ph = [string, number, string?];
const reply = (w: string, acc: number, ph: Ph[]) => ({ status: 'Success', heard: w, word: { word: w, accuracy: acc, error: 'None', phonemes: ph.map(([p, score, top]) => ({ p, score, best: [{ p: top || p, score: top ? 100 : score }] })) } });
const sc = (w: string, r: any, o: any = {}) => S.scoreAzureWord(r, w, false, { pattern: entry(w).pattern, grace: false, spanishL1: false, profile: null, ...o });
const MODES = [{}, { grace: true }, { spanishL1: true }, { grace: true, spanishL1: true }];

ok('Hydra Pools follows Null Field: four mixed locks of 16, 64 words, 12 made-up words', () => {
  assert.equal(lv.worldId, 'w8'); assert.equal(lv.num, 3); assert.equal(lv.name, 'Hydra Pools'); assert.deepEqual(lv.vowels, LOCKS); assert.equal(L.LEVELS['w8-l2'].nextLevelId, 'w8-l3'); assert.equal(lv.nextLevelId, undefined);
  assert.deepEqual(L.WORLDS.w8.levelIds, ['w8-l1', 'w8-l2', 'w8-l3']); assert.equal(L.LEVEL_ORDER.at(-1), 'w8-l3'); assert.ok(BG.BUILD_GROUND['w8-l3']?.length);
  const c: any = {}, r: any = {}; for (const e of lv.realWords) c[lockOf(e)] = (c[lockOf(e)] || 0) + 1; for (const e of lv.runes) r[lockOf(e)] = (r[lockOf(e)] || 0) + 1;
  assert.deepEqual(c, { con_com: 16, ex_sub: 16, tele_auto: 16, bio_geo: 16 }); assert.deepEqual(r, { con_com: 3, ex_sub: 3, tele_auto: 3, bio_geo: 3 }); assert.equal(NEW.length, 32); assert.equal(new Set(all.map((e: any) => e.w)).size, 76);
});
ok('the 32 words that come back are the built rows; the words that share a part spelling use the right table', () => {
  for (const w of REAL.filter((x) => OLD.has(x))) { const o = [...LB.LEVELS['w8-l1'].realWords, ...LB.LEVELS['w8-l2'].realWords].find((e: any) => e.w === w); assert.equal(js(entry(w)), js(o), w); }
});
ok('every word: tiles spell it, each tile has its own sound, choices differ and are never made up, two meanings', () => {
  const runeSet = new Set(L.LEVEL_ORDER.flatMap((id: string) => L.LEVELS[id].runes.map((e: any) => e.w)));
  for (const e of all) { const i = info(e.w); assert.ok(i, e.w); assert.equal(e.tiles.join(''), e.w); assert.deepEqual(keys(e), i.sounds, e.w); assert.equal(new Set([e.w, ...e.options]).size, 3, e.w); assert.ok(!e.tiles.includes('meth'), e.w);
    if (e.kind === 'rune') { assert.ok(e.noSpeak && e.azureRef === e.w, e.w); assert.ok(e.options.every((o: string) => runeSet.has(o) || /^(un|mis|re|dis)/.test(o)), e.w); } else { assert.ok(E.WORD_GLOSSES[e.w]?.es && E.WORD_GLOSSES[e.w]?.enDef, e.w); assert.ok(e.options.every((o: string) => !runeSet.has(o)), e.w); } }
  for (const s of ['w8-l03-open-v1-1', 'w8-l03-vic-v1-1', 'w8-l03-def-v1-1']) assert.ok(E.SPANISH_CUTSCENE_CAPTIONS[s]?.length, s);
});
ok('a lock shows its own name; every other level keeps the names it had; a word shows the card of its own older lock', () => {
  const pr = M.loadProgress ? M.loadProgress() : { patterns: {}, levelPatterns: {} }; const names = M.getPatternLocks(pr, lv.vowels, 10, 9, 'w8-l3').map((x: any) => x.label); assert.deepEqual(names, LOCKS.map((k) => lv.lockNames[k].label)); assert.equal(new Set(LOCKS.map((k) => lv.lockNames[k].shortLabel)).size, 4);
  for (const id of L.LEVEL_ORDER) if (id !== 'w8-l3') { assert.equal(L.LEVELS[id].lockNames, undefined, id); assert.deepEqual(M.getPatternLocks(pr, L.LEVELS[id].vowels, 10, 9, id).map((x: any) => x.label), L.LEVELS[id].vowels.map((k: string) => L.getPatternRule(k).label), id); }
  for (const e of all) assert.ok(L.PATTERN_RULES[e.pattern]?.ruleAudioId, e.w); assert.equal(Object.keys(L.PATTERN_RULES).length, Object.keys(LB.PATTERN_RULES).length);
  assert.equal(Y.latinCardOf('incomplete'), 'im_not'); assert.equal(Y.latinCardOf('imbalance'), 'im_not'); assert.equal(Y.latinCardOf('compose'), 'n_to_m'); assert.equal(X.greekCardOf('zoology'), 'ology'); assert.equal(X.greekCardOf('geographer'), 'strong_beat'); assert.equal(X.greekCardOf('biotech'), 'ch_k'); assert.equal(X.greekCardOf('graphical'), 'ph_f');
});
ok('a read counts toward the mixed lock', () => {
  let p: any = { settings: {}, totalForged: 0, patterns: {}, levelPatterns: {} }; for (const w of ['convince', 'inspect', 'impact', 'comment']) p = M.recordPatternRead(p, entry(w).pattern, true, 'w8-l3', lv.mastery, lv.lockGroups); assert.equal(p.levelPatterns['w8-l3'].con_com.reads.length, 4); assert.deepEqual(Object.keys(p.levelPatterns['w8-l3']), ['con_com']); assert.equal(p.patterns.in_im.reads.length, 2);
});
ok('older levels: levels, words, tile sounds, speech keys, orders, phrases and meanings unchanged (Null Field only gains its next level)', () => {
  for (const id of LB.LEVEL_ORDER) { const a = { ...L.LEVELS[id] }, b = { ...LB.LEVELS[id] }; if (id === 'w8-l2') { delete a.nextLevelId; delete b.nextLevelId; } assert.equal(js(a), js(b), id); assert.equal(js(B.BATTLE_ORDER_BANKS[id]), js(BB.BATTLE_ORDER_BANKS[id]), id); assert.equal(js(PH.PHRASE_BANKS[id]), js(PB.PHRASE_BANKS[id]), id);
    for (const e of [...a.realWords, ...a.runes]) { const o = { pattern: e.pattern || a.vowels[0], vowelSound: e.vowelSound, targetTileIdx: e.targetTileIdx }, t = e.tiles || e.w.split(''); assert.deepEqual(t.map((_: string, i: number) => A.tileSoundKey(t, i, o)), t.map((_: string, i: number) => AB.tileSoundKey(t, i, o)), e.w); assert.deepEqual(S.inferWordPatterns(e.w, e.pattern), SB.inferWordPatterns(e.w, e.pattern), e.w); } }
  for (const w in EB.WORD_GLOSSES) assert.equal(js(E.WORD_GLOSSES[w]), js(EB.WORD_GLOSSES[w]), w);
  for (const id of ['w8-l1', 'w8-l2']) for (const p of PH.PHRASE_BANKS[id]) for (const t of [p.text, ...p.others]) { assert.equal(PC.phraseClip(t), t); assert.deepEqual(PC.phraseTokens(t), PC.phraseWords(t)); }
});
ok('48 battle orders, 12 for each lock: the key is in the order, the choices are not', () => {
  const o = B.BATTLE_ORDER_BANKS['w8-l3']; assert.equal(o.length, 48); assert.equal(new Set(o.map((x: any) => x.id)).size, 48); const c: any = {};
  for (const x of o) { const w = x.text.toLowerCase().match(/[a-z']+/g); assert.ok(w.includes(x.key) && !x.others.some((y: string) => w.includes(y)), x.id); const e = entry(x.key); assert.ok(e, x.id); c[lockOf(e)] = (c[lockOf(e)] || 0) + 1; const hid = B.battleOrderTokens(x).filter((t: any) => t.hidden); assert.equal(hid.length, 1, x.id); assert.equal(hid[0].word, x.key, x.id); assert.equal(B.battleOrderTokens(x).map((t: any) => t.text).join(''), x.text, x.id); }
  assert.deepEqual(c, { con_com: 12, ex_sub: 12, tele_auto: 12, bio_geo: 12 });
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
ok('mic: the strong beat not moved yet (foe-toe-GRAF-er) is a Sound check, never a miss; zoology is not biology', () => {
  const bad: string[] = [];
  for (const w of NEW.filter((x) => info(x).shift)) { const [at, n] = X.GREEK_LOUD_VOWEL[w]; assert.equal(IPA[w][at], 'ɑ', w); assert.equal(IPA[w].length, n);
    for (const m of MODES) { const r = sc(w, reply('x', 62, IPA[w].map((q, i) => (i === at ? [q, 5, 'oʊ'] : [q, 90]) as Ph)), m); if (!(r.outcome === 'miss' && r.diagnostic.kind === 'ending' && !r.diagnostic.heard)) bad.push(`${w} ${r.outcome} ${r.diagnostic.kind} ${r.note}`); } }
  assert.equal(T.decideGreekCheck('zoology', X.greekOf('zoology'), '', ['biology']), null); assert.equal(T.decideGreekCheck('odometer', X.greekOf('odometer'), '', ['speedometer']), null); assert.equal(T.decideGreekCheck('odometer', X.greekOf('odometer'), '', ['odo meter']).partner, '');
  assert.deepEqual(bad, []);
});
const bank = PH.PHRASE_BANKS['w8-l3'];
ok('16 sentence cards, one of each mark in every lock, 4 or 5 words, every wrong choice one word away with the same marks', () => {
  assert.equal(bank.length, 16); const c: any = {}, clips = new Set<string>(); const bare = (t: string) => t.replace(/[A-Za-z]+/g, 'w');
  for (const p of bank) { const e = entry(p.word), w = PC.phraseWords(p.text), k = PC.phraseTokens(p.text); assert.ok(e && w.includes(p.word), p.id); const key = lockOf(e) + ' ' + p.mark; c[key] = (c[key] || 0) + 1; assert.ok(w.length === 4 || w.length === 5, p.text); assert.equal(k.length, w.length); k.forEach((x: string, i: number) => assert.equal(x.toLowerCase().replace(/[^a-z]/g, ''), w[i])); assert.equal(k.join(' '), p.text); assert.match(p.text, /^"?[A-Z].*[.?!]$/);
    for (const o of [p.text, ...p.others]) { const v = PC.phraseWords(o); assert.equal(v.length, w.length, o); if (o !== p.text) assert.equal(v.filter((x: string, i: number) => x !== w[i]).length, 1, o); assert.equal(bare(o), bare(p.text), o); assert.match(PC.phraseClip(o), /^[a-z]+( [a-z]+)+$/); clips.add(PC.phraseClip(o)); } }
  assert.equal(Object.keys(c).length, 16); assert.equal(clips.size, 48);
});
ok('mark lines: a comma card shows the comma and the period, every other card its own mark, all with Spanish', () => {
  assert.deepEqual(Object.fromEntries(Object.entries(PH.MARK_LINES).map(([k, v]: any) => [k, v.map((x: any) => x.id)])), { comma: ['rule.mark_comma.v1', 'rule.mark_period.v1'], question: ['rule.mark_question.v1'], exclamation: ['rule.mark_exclamation.v1'], quote: ['rule.mark_quote.v1'] });
  for (const v of Object.values(PH.MARK_LINES) as any[]) for (const x of v) assert.ok(x.line.length > 20 && x.es.length > 20);
});
if (!process.env.WORLD) ok('stand-in: Null Field map, towers, waves and health until the World batch', () => { for (const k of ['pathUv', 'waves', 'balance', 'defenders', 'campUv']) assert.equal(js(lv[k]), js(L.LEVELS['w8-l2'][k]), k); });
if (process.env.CLIPS) ok('clips: every word, choice, base, tile, order word, sentence and mark line is recorded', () => {
  const man = Object.assign({}, ...['words', 'words2'].map((d) => JSON.parse(fs.readFileSync(`public/assets/audio/${d}/manifest.json`, 'utf8')).en)), ui = JSON.parse(fs.readFileSync('public/assets/audio/ui/manifest.json', 'utf8')).en, miss = new Set<string>(), need = (k: string) => { if (!man[k]) miss.add(k); };
  for (const e of all) { [e.w, ...e.options].forEach(need); for (const k of keys(e)) if (k !== 'a') need(k.startsWith('base:') ? k.slice(5) : k); if (info(e.w).base) need(info(e.w).base); }
  for (const o of B.BATTLE_ORDER_BANKS['w8-l3']) [...o.text.toLowerCase().match(/[a-z']+/g), o.key, ...o.others].forEach(need); for (const p of bank) { [p.text, ...p.others].map(PC.phraseClip).forEach(need); [p.text, ...p.others].flatMap(PC.phraseWords).forEach(need as any); }
  for (const v of Object.values(PH.MARK_LINES) as any[]) for (const x of v) if (!ui[x.id]) miss.add(x.id); assert.deepEqual([...miss], []);
});
console.log(`${pass} of ${n} passed`); process.exit(pass === n ? 0 : 1);
