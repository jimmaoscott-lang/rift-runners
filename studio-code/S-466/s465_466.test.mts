// S-465 and S-466 test (Claude's, not copied into the Studio): Null Field words, reading code, orders and phrases.
// Run from a Studio copy root: BASE=<the Studio before S-465> IPA=<w8l2_list.py --mic OUT.json> node_modules/.bin/tsx <this file>
// WORLD=1 after S-470, CLIPS=1 (after S-468) also needs a clip for everything. WORLD=1 (after the World batch) lets the map, towers and waves differ.
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
import * as path from 'node:path';
const store: Record<string, string> = {};
(globalThis as any).localStorage = { getItem: (k: string) => store[k] ?? null, setItem: (k: string, v: string) => { store[k] = String(v); }, removeItem: (k: string) => { delete store[k]; } };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const here = process.cwd(), BASE = process.env.BASE!;
const imp = (r: string, f: string) => import(path.join(r, f)) as Promise<any>;
const L = await imp(here, 'src/data/level1.ts'), S = await imp(here, 'src/lib/speech.ts'), A = await imp(here, 'src/lib/audio.ts'), T = await imp(here, 'src/lib/tapCheck.ts'), E = await imp(here, 'src/data/ellSpanish.ts');
const X = await imp(here, 'src/data/greekWords.ts'), B = await imp(here, 'src/data/battleOrders.ts'), BG = await imp(here, 'src/data/buildGround.ts');
const PH = await imp(here, 'src/data/phrases.ts'), PC = await imp(here, 'src/lib/phraseCard.ts');
const LB = await imp(BASE, 'src/data/level1.ts'), AB = await imp(BASE, 'src/lib/audio.ts'), SB = await imp(BASE, 'src/lib/speech.ts'), BB = await imp(BASE, 'src/data/battleOrders.ts');
let n = 0, pass = 0;
function ok(name: string, fn: () => void) { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message.slice(0, 1500)); } }
const js = (a: any) => JSON.stringify(a, (_k, v) => (typeof v === 'function' ? String(v) : v));
const IPA = JSON.parse(fs.readFileSync(process.env.IPA!, 'utf8')) as Record<string, string[]>;
const lv = L.LEVELS['w8-l2'], all = [...lv.realWords, ...lv.runes], REAL: string[] = lv.realWords.map((e: any) => e.w);
const entry = (w: string) => all.find((e: any) => e.w === w);
const keys = (e: any) => e.tiles.map((_: string, i: number) => A.tileSoundKey(e.tiles, i, { pattern: e.pattern, vowelSound: e.vowelSound, targetTileIdx: e.targetTileIdx }));
const LOCKS = ['tele_auto', 'photo_micro', 'bio_geo', 'graph_meter'], CARDS = [...LOCKS, 'ology', 'ph_f', 'strong_beat', 'ch_k'];
type Ph = [string, number, string?];
const reply = (w: string, acc: number, ph: Ph[]) => ({ status: 'Success', heard: w, word: { word: w, accuracy: acc, error: 'None', phonemes: ph.map(([p, score, top]) => ({ p, score, best: [{ p: top || p, score: top ? 100 : score }] })) } });
const sc = (w: string, r: any, o: any = {}) => S.scoreAzureWord(r, w, false, { pattern: entry(w).pattern, grace: false, spanishL1: false, profile: null, ...o });
const MODES = [{}, { grace: true }, { spanishL1: true }, { grace: true, spanishL1: true }];

ok('Null Field follows Rift Edge: four locks, 64 words, 12 made-up words', () => {
  assert.equal(lv.worldId, 'w8'); assert.equal(lv.num, 2); assert.equal(lv.name, 'Null Field'); assert.deepEqual(lv.vowels, LOCKS); assert.equal(L.LEVELS['w8-l1'].nextLevelId, 'w8-l2'); assert.equal(lv.nextLevelId, undefined);
  assert.deepEqual(L.WORLDS.w8.levelIds, ['w8-l1', 'w8-l2']); assert.equal(L.LEVEL_ORDER.at(-1), 'w8-l2'); assert.ok(BG.BUILD_GROUND['w8-l2']?.length);
  const c: any = {}; for (const e of lv.realWords) c[e.pattern] = (c[e.pattern] || 0) + 1; assert.deepEqual(c, { tele_auto: 16, photo_micro: 16, bio_geo: 16, graph_meter: 16 }); assert.equal(lv.runes.length, 12);
});
ok('every word: tiles spell it, the target tile is its Greek part, each tile has its own sound, choices differ, two meanings', () => {
  const own: any = { photon: 'pho', microbe: 'mi', ecology: 'ology', technology: 'tech' };
  for (const e of all) { const i = X.greekOf(e.w); assert.ok(i, e.w); assert.equal(e.tiles.join(''), e.w); assert.equal(e.tiles[e.targetTileIdx], own[e.w] || i.part, e.w); assert.deepEqual(keys(e), i.sounds, e.w); assert.equal(new Set([e.w, ...e.options]).size, 3, e.w);
    if (e.kind === 'rune') assert.ok(e.noSpeak && e.azureRef === e.w, e.w); else assert.ok(E.WORD_GLOSSES[e.w]?.es && E.WORD_GLOSSES[e.w]?.enDef, e.w); }
  assert.equal(all.length, Object.keys(X.GREEK_WORDS).length); for (const s of ['w8-l02-open-v1-1', 'w8-l02-vic-v1-1', 'w8-l02-def-v1-1']) assert.ok(E.SPANISH_CUTSCENE_CAPTIONS[s]?.length, s);
});
ok('eight rule cards with Spanish tips, four lock colours, and the second card of each kind of word', () => {
  const hud = fs.readFileSync('src/components/BattleHUD.tsx', 'utf8');
  for (const k of CARDS) { assert.equal(L.getPatternRule(k).ruleAudioId, `rule.${k}.v1`); assert.ok(E.getSpanishRuleTip(k)?.tipEs && E.getSpanishRuleTip(k)?.bridgeEs, k); const r = L.getPatternRule(k); assert.equal(r.show.replace(/ \| /g, ''), r.word, k); assert.ok(A.SYLLABLE_PATTERNS.includes(k)); }
  assert.equal(new Set(LOCKS.map((k) => hud.match(new RegExp(`  ${k}: LOCK_STYLE_PALETTE\\[(\\d)`))![1])).size, 4);
  const c: any = {}; for (const w of REAL) { const k = X.greekCardOf(w) || 'none'; c[k] = (c[k] || 0) + 1; } console.log('     second cards', js(c)); assert.equal(X.greekCardOf('technology'), 'ch_k'); assert.equal(X.greekCardOf('biology'), 'ology'); assert.equal(X.greekCardOf('photography'), 'strong_beat'); assert.equal(X.greekCardOf('graph'), 'ph_f'); assert.equal(X.greekCardOf('telescope'), undefined);
  assert.deepEqual(Object.keys(L.PATTERN_RULES).filter((k) => !(k in LB.PATTERN_RULES)).sort(), [...CARDS].sort()); for (const k in LB.PATTERN_RULES) assert.equal(js(L.PATTERN_RULES[k]), js(LB.PATTERN_RULES[k]), k);
});
ok('older levels: levels, words, tile sounds, speech keys and orders unchanged (Rift Edge only gains its next level)', () => {
  for (const id of LB.LEVEL_ORDER) { const a = { ...L.LEVELS[id] }, b = { ...LB.LEVELS[id] }; delete a.nextLevelId; delete b.nextLevelId; assert.equal(js(a), js(b), id); assert.equal(js(B.BATTLE_ORDER_BANKS[id]), js(BB.BATTLE_ORDER_BANKS[id]), id); assert.equal(PH.PHRASE_BANKS[id]?.length, id === 'w8-l1' ? 16 : undefined, id);
    for (const e of [...a.realWords, ...a.runes]) { const o = { pattern: e.pattern || a.vowels[0], vowelSound: e.vowelSound, targetTileIdx: e.targetTileIdx }, t = e.tiles || e.w.split(''); assert.deepEqual(t.map((_: string, i: number) => A.tileSoundKey(t, i, o)), t.map((_: string, i: number) => AB.tileSoundKey(t, i, o)), e.w); assert.deepEqual(S.inferWordPatterns(e.w, e.pattern), SB.inferWordPatterns(e.w, e.pattern), e.w); } }
});
ok('48 battle orders, 12 for each lock: the key is in the order, the choices are not', () => {
  const o = B.BATTLE_ORDER_BANKS['w8-l2']; assert.equal(o.length, 48); assert.equal(new Set(o.map((x: any) => x.id)).size, 48); const c: any = {};
  for (const x of o) { const w = x.text.toLowerCase().match(/[a-z']+/g); assert.ok(w.includes(x.key) && !x.others.some((y: string) => w.includes(y)), x.id); const e = lv.realWords.find((r: any) => w.includes(r.w)); assert.ok(e, x.id); c[e.pattern] = (c[e.pattern] || 0) + 1; } console.log('     by lock', js(c));
});
ok('mic: all 64 words read clearly pass, in every mode', () => {
  const bad: string[] = []; for (const w of REAL) for (const m of MODES) { const r = sc(w, reply(w, 88, IPA[w].map((p) => [p, 88] as Ph)), m); if (r.outcome !== 'match' || r.diagnostic.doubt) bad.push(w + ' ' + r.note); } assert.deepEqual(bad, []);
});
ok('mic: the first part left off is a Sound check in every mode; another word is a miss', () => {
  const bad: string[] = [];
  for (const w of REAL) { const p = X.greekOf(w); if (!p.first) continue; const k = p.first;
    for (const m of MODES) { const r = sc(w, reply('x', 65, IPA[w].map((q, i) => (i < k ? [q, 2, IPA[w][k]] : [q, 92]) as Ph)), m); if (!(r.outcome === 'miss' && r.diagnostic.kind === 'ending' && r.diagnostic.heard === p.base)) bad.push(`${w} no first part ${r.outcome} ${r.diagnostic.kind} ${r.note}`); }
    const r = sc(w, reply('x', 40, IPA[w].map((q, i) => (i >= k ? [q, 3, 'g'] : [q, 95]) as Ph))); if (r.outcome !== 'miss' || r.diagnostic.kind === 'ending') bad.push(`${w} other rest ${r.outcome} ${r.note}`); }
  assert.deepEqual(bad, []);
});
ok('mic: the strong beat not moved yet (by-oh-LOH-jee) is a Sound check, never a miss; geology for biology is a miss', () => {
  const bad: string[] = [];
  for (const w of REAL.filter((x) => X.greekOf(x).shift)) { const [at, n] = X.GREEK_LOUD_VOWEL[w]; if (IPA[w][at] !== 'ɑ') continue; assert.equal(IPA[w].length, n);
    for (const m of MODES) { const r = sc(w, reply('x', 62, IPA[w].map((q, i) => (i === at ? [q, 5, 'oʊ'] : [q, 90]) as Ph)), m); if (!(r.outcome === 'miss' && r.diagnostic.kind === 'ending' && !r.diagnostic.heard)) bad.push(`${w} ${r.outcome} ${r.diagnostic.kind} ${r.note}`); } }
  const g = sc('biology', reply('geology', 60, IPA.biology.map((q, i) => (i === 0 ? [q, 0, 'dʒ'] : i === 1 ? [q, 5, 'i'] : [q, 95]) as Ph))); if (g.outcome !== 'miss' || g.diagnostic.kind === 'ending') bad.push('geology ' + g.note);
  assert.deepEqual(bad, []);
});
ok('Sound check partner: the rest of the word when it is a word, else the three choices; a browser "microscope" for telescope is a plain miss', () => {
  const d = (w: string, as: string, h: string[]) => T.decideGreekCheck(w, X.greekOf(w), as, h); assert.equal(d('telephone', 'phone', ['phone']).partner, 'phone'); assert.equal(d('telescope', 'scope', ['microscope']), null); assert.equal(d('biology', '', ['geology']), null); assert.equal(d('biology', '', ['bio logy']).partner, ''); assert.equal(d('kilometer', '', ['centimeter']), null);
  assert.deepEqual(T.tapCheckChoices(d('telephone', 'phone', []), ['microphone', 'telescope'], () => true), ['telephone', 'phone']); assert.deepEqual(T.tapCheckChoices(d('biology', '', []), ['geology', 'biography'], () => false), ['biology', 'geology', 'biography']);
});
const bank = PH.PHRASE_BANKS['w8-l2'];
ok('16 phrases, four for each lock, 3 to 5 words, every wrong phrase one word away', () => {
  assert.equal(bank.length, 16); const c: any = {};
  for (const p of bank) { const e = lv.realWords.find((r: any) => r.w === p.word), w = PC.phraseWords(p.text); assert.ok(e && w.includes(p.word), p.id); c[e.pattern] = (c[e.pattern] || 0) + 1; assert.ok(w.length >= 3 && w.length <= 5, p.text); assert.equal(w.join(' '), p.text);
    for (const o of p.others) { const v = PC.phraseWords(o); assert.equal(v.length, w.length, o); assert.equal(v.filter((x: string, i: number) => x !== w[i]).length, 1, o); } }
  assert.deepEqual(c, { tele_auto: 4, photo_micro: 4, bio_geo: 4, graph_meter: 4 });
});
ok('the deck: 1 card in 4 is a phrase, never two in a row, no repeat within six, open locks first', () => {
  let s = 7; const rng = () => ((s = (s * 48271) % 2147483647) / 2147483647); const d = new PC.PhraseDeck(rng); let words = 0, ph = 0, run = 0; const seen: string[] = [];
  while (words + ph < 8000) { if (d.due()) { assert.ok(run >= 2 && run <= 4); run = 0; const p = d.take(bank); assert.ok(!seen.slice(-6).includes(p.id)); seen.push(p.id); ph++; } else { d.noteWord(); words++; run++; } }
  assert.ok(Math.abs(ph / (ph + words) - 0.25) < 0.01, String(ph / (ph + words))); assert.equal(new Set(seen).size, 16);
  const d2 = new PC.PhraseDeck(rng), open = (l: any[]) => l.filter((p) => entry(p.word).pattern === 'bio_geo'); let hit = 0; for (let i = 0; i < 400; i++) if (entry(d2.take(bank, open).word).pattern === 'bio_geo') hit++; assert.ok(hit > 200); assert.equal(new PC.PhraseDeck(rng).take([]), null);
});
ok('phrase marks: a missed word turns amber, a light little word does not, a skipped one does; quiet for 4 seconds sends it', () => {
  const m = (w: string, k: boolean, skipped = false) => ({ w, ok: k, skipped });
  assert.deepEqual(PC.phraseMisses([m('the', false), m('impact', true), m('of', false), m('a', true), m('blast', false)]), [4]); assert.deepEqual(PC.phraseMisses([m('a', false, true), m('concrete', true), m('wall', true)]), [0]);
  const q = new PC.PhraseQuiet(); let t = 0; const run = (rms: number, ms: number) => { let hit = -1; for (let e = t + ms; t < e; t += 64) if (q.hear(rms, t) && hit < 0) hit = t; return hit; };
  assert.equal(run(0.002, 9000), -1); assert.equal(run(0.1, 900), -1); assert.equal(run(0.002, 2500), -1); assert.equal(run(0.1, 900), -1); const end = t, h = run(0.002, 9000); assert.ok(h - end >= 3900 && h - end <= 4200, String(h - end));
});
if (!process.env.WORLD) ok('stand-in: Rift Edge map, towers, waves and health until the World batch', () => { for (const k of ['pathUv', 'waves', 'balance', 'defenders', 'campUv']) assert.equal(js(lv[k]), js(L.LEVELS['w8-l1'][k]), k); });
if (process.env.CLIPS) ok('clips: every word, choice, base, tile, order word, phrase and rule line is recorded', () => {
  const man = Object.assign({}, ...['words', 'words2'].map((d) => JSON.parse(fs.readFileSync(`public/assets/audio/${d}/manifest.json`, 'utf8')).en)), ui = JSON.parse(fs.readFileSync('public/assets/audio/ui/manifest.json', 'utf8')).en, miss = new Set<string>(), need = (k: string) => { if (!man[k]) miss.add(k); };
  for (const e of all) { [e.w, ...e.options].forEach(need); for (const k of keys(e)) if (k !== 'a') need(k.startsWith('base:') ? k.slice(5) : k); if (X.greekOf(e.w).base) need(X.greekOf(e.w).base); }
  for (const o of B.BATTLE_ORDER_BANKS['w8-l2']) [...o.text.toLowerCase().match(/[a-z']+/g), o.key, ...o.others].forEach(need); for (const p of bank) { [p.text, ...p.others].forEach(need); PC.phraseWords(p.text).forEach(need); }
  for (const r of [...CARDS, 'phrase']) if (!ui[`rule.${r}.v1`]) miss.add(`rule.${r}.v1`); assert.deepEqual([...miss], []);
});
console.log(`${pass} of ${n} passed`); process.exit(pass === n ? 0 : 1);
