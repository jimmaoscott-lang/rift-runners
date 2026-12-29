// S-522 to S-524 test (Claude's, not copied into the Studio): story cards, Heart of the Rift words, four locks, orders and the last Seal.
// Run from a Studio copy root: BASE=<the Studio before S-522> DOC=<docs/W8-L5-ORDERS.md> node_modules/.bin/tsx <this file>
// WORLD=1 after S-527 (own map). CLIPS=1 after S-525 also needs a clip for everything. IPA = docs/word-ipa.json
import assert from 'node:assert/strict';
import * as fs from 'node:fs';
import * as path from 'node:path';
const store: Record<string, string> = {};
(globalThis as any).localStorage = { getItem: (k: string) => store[k] ?? null, setItem: (k: string, v: string) => { store[k] = String(v); }, removeItem: (k: string) => { delete store[k]; } };
(globalThis as any).window = Object.assign(globalThis, { location: { hostname: 'x.github.io', pathname: '/' } });
const here = process.cwd(), BASE = process.env.BASE!, imp = (r: string, f: string) => import(path.join(r, f)) as Promise<any>;
const L = await imp(here, 'src/data/level1.ts'), S = await imp(here, 'src/lib/speech.ts'), A = await imp(here, 'src/lib/audio.ts'), E = await imp(here, 'src/data/ellSpanish.ts'), LR = await imp(here, 'src/lib/lockRule.ts'), M = await imp(here, 'src/lib/metrics.ts'), B = await imp(here, 'src/data/battleOrders.ts'), BG = await imp(here, 'src/data/buildGround.ts');
const PC = await imp(here, 'src/lib/phraseCard.ts'), PL = await imp(here, 'src/lib/passageCard.ts'), ST = await imp(here, 'src/data/stories.ts'), SC = await imp(here, 'src/lib/storyCard.ts'), RS = await imp(here, 'src/data/riftSeal.ts'), PS = await imp(here, 'src/data/passages.ts'), PH = await imp(here, 'src/data/phrases.ts');
const LB = await imp(BASE, 'src/data/level1.ts'), BB = await imp(BASE, 'src/data/battleOrders.ts'), EB = await imp(BASE, 'src/data/ellSpanish.ts'), RB = await imp(BASE, 'src/data/riftSeal.ts');
let n = 0, pass = 0;
function ok(name: string, fn: () => void) { n++; try { fn(); pass++; console.log('PASS ' + name); } catch (e: any) { console.log('FAIL ' + name + '  ' + e.message.slice(0, 1500)); } }
const js = (a: any) => JSON.stringify(a, (_k, v) => (typeof v === 'function' ? String(v) : v));
const lv = L.LEVELS['w8-l5'], all = [...lv.realWords, ...lv.runes], entry = (w: string) => all.find((e: any) => e.w === w), lockOf = (e: any) => LR.lockKeyFor(e.pattern, lv.lockGroups);
const LOCKS = ['multi3', 're', 'con_com', 'tele_auto'], doc = fs.readFileSync(process.env.DOC!, 'utf8'), story = ST.STORIES['w8-l5'];

ok('the last level: 64 words and 8 made-up words, four locks of 16 and 2, after Blackout Hollow', () => {
  assert.equal(lv.name, 'Heart of the Rift'); assert.equal(lv.num, 5); assert.deepEqual(lv.vowels, LOCKS); assert.equal(L.LEVELS['w8-l4'].nextLevelId, 'w8-l5'); assert.equal(lv.nextLevelId, undefined); assert.equal(lv.runeRate, 0.1);
  assert.deepEqual(L.WORLDS.w8.levelIds, ['w8-l1', 'w8-l2', 'w8-l3', 'w8-l4', 'w8-l5']); assert.equal(L.LEVEL_ORDER.at(-1), 'w8-l5'); assert.equal(L.LEVEL_ORDER.length, LB.LEVEL_ORDER.length + 1); assert.ok(BG.BUILD_GROUND['w8-l5']?.length);
  const c: any = {}, r: any = {}; for (const e of lv.realWords) c[lockOf(e)] = (c[lockOf(e)] || 0) + 1; for (const e of lv.runes) r[lockOf(e)] = (r[lockOf(e)] || 0) + 1;
  assert.deepEqual(c, Object.fromEntries(LOCKS.map((k) => [k, 16]))); assert.deepEqual(r, Object.fromEntries(LOCKS.map((k) => [k, 2]))); assert.equal(new Set(all.map((e: any) => e.w)).size, 72);
});
ok('every word is the very row of the level that taught it (the plan names the level), and every rune is tap only', () => {
  const plan = JSON.parse(fs.readFileSync(path.join(path.dirname(process.env.DOC!), 'word-plan.json'), 'utf8')).levels.find((l: any) => l.id === 'w8-boss');
  for (const [k, o] of [['realWords', plan.realWords], ['runes', plan.runes]] as any) { assert.deepEqual(lv[k].map((e: any) => e.w), o.map((e: any) => e.w)); for (const e of o) assert.equal(js(entry(e.w)), js(LB.LEVELS[e.back][k].find((x: any) => x.w === e.w)), e.w); }
  for (const e of lv.runes) assert.ok(e.noSpeak, e.w); for (const e of lv.realWords) assert.ok(E.WORD_GLOSSES[e.w]?.es && E.WORD_GLOSSES[e.w]?.enDef && L.PATTERN_RULES[e.pattern]?.ruleAudioId, e.w);
  for (const s of ['w8-l05-open-v1-1', 'w8-l05-vic-v1-1', 'w8-l05-def-v1-1']) assert.ok(E.SPANISH_CUTSCENE_CAPTIONS[s]?.length, s);
});
ok('a lock shows its own name; a read of any of its 24 patterns counts toward it', () => {
  const pr = M.loadProgress(); assert.deepEqual(M.getPatternLocks(pr, lv.vowels, 10, 9, 'w8-l5').map((x: any) => x.label), ['words in beats', 'endings and prefixes', 'Latin parts', 'Greek parts']);
  let p: any = { settings: {}, totalForged: 0, patterns: {}, levelPatterns: {} }; for (const w of ['battle', 'giant', 'secret', 'sunrise']) p = M.recordPatternRead(p, entry(w).pattern, true, 'w8-l5', lv.mastery, lv.lockGroups); assert.deepEqual(Object.keys(p.levelPatterns['w8-l5']), ['multi3']); assert.equal(p.levelPatterns['w8-l5'].multi3.reads.length, 4);
  for (const e of all) assert.ok(LOCKS.includes(lockOf(e)), e.w); for (const k of Object.keys(lv.lockGroups)) assert.ok(all.some((e: any) => e.pattern === k), k + ' is used');
});
ok('older levels: words, waves, orders, seals and meanings unchanged (Blackout Hollow only gains its next level)', () => {
  for (const id of LB.LEVEL_ORDER) { const a = { ...L.LEVELS[id] }, b = { ...LB.LEVELS[id] }; if (id === 'w8-l4') { delete a.nextLevelId; delete b.nextLevelId; } assert.equal(js(a), js(b), id); assert.equal(js(B.BATTLE_ORDER_BANKS[id]), js(BB.BATTLE_ORDER_BANKS[id]), id); assert.equal(js(RS.RIFT_SEALS[id]), js(RB.RIFT_SEALS[id]), id); assert.equal(ST.STORIES[id], undefined, id); }
  for (const w in EB.WORD_GLOSSES) assert.equal(js(E.WORD_GLOSSES[w]), js(EB.WORD_GLOSSES[w]), w); assert.equal(PS.PASSAGE_BANKS['w8-l5'], undefined); assert.equal(PH.PHRASE_BANKS['w8-l5'], undefined);
});
ok('48 battle orders, 12 for each lock: the key is in the order, the choices are not; ids are new', () => {
  const o = B.BATTLE_ORDER_BANKS['w8-l5']; assert.equal(o.length, 48); const old = new Set(Object.entries(BB.BATTLE_ORDER_BANKS).flatMap(([, v]: any) => v.map((x: any) => x.id))); const c: any = {};
  for (const x of o) { assert.ok(!old.has(x.id)); assert.ok(doc.includes('. ' + x.text + '\n'), x.id); const w = x.text.toLowerCase().match(/[a-z']+/g); assert.ok(w.includes(x.key) && !x.others.some((y: string) => w.includes(y)), x.id); c[lockOf(entry(x.key))] = (c[lockOf(entry(x.key))] || 0) + 1; assert.equal(B.battleOrderTokens(x).filter((t: any) => t.hidden).length, 1); }
  assert.deepEqual(c, Object.fromEntries(LOCKS.map((k) => [k, 12])));
});
ok('the last Seal: 61, 107 and 149 words, with 3, 4 and 5 questions; 2 of 3, 3 of 4 and 4 of 5 is a full read', () => {
  const s = RS.getRiftSeal(lv); assert.equal(s.title, 'The Last Rift'); assert.deepEqual(['short', 'normal', 'long'].map((k) => RS.sealWordCount(s, k)), [61, 107, 149]); assert.deepEqual(['short', 'normal', 'long'].map((k) => [s.checks[k].length, RS.sealTapNeeded(s.checks[k].length)]), [[3, 2], [4, 3], [5, 4]]);
  for (const k of ['short', 'normal', 'long']) for (const c of s.checks[k]) { const w = RS.sealWords(s.sentences[k][c.sentence]); assert.equal(w.filter((x: string) => x === c.key).length, 1); assert.ok(!c.others.some((x: string) => s.sentences[k].flatMap(RS.sealWords).includes(x)), c.key); assert.equal(RS.sealTokens(s.sentences[k][c.sentence], c.key).filter((t: any) => t.hidden).length, 1); } for (const t of s.sentences.long) assert.ok(doc.includes(t));
});
ok('the story: 8 parts in order, two a lock, word for word from the doc; the answer is not in the part; the clue is a sentence of it', () => {
  assert.equal(story.parts.length, 8); const c: any = {}; const ids = new Set([...Object.values(B.BATTLE_ORDER_BANKS).flat(), ...Object.values(PS.PASSAGE_BANKS).flat(), ...Object.values(PH.PHRASE_BANKS).flat()].map((x: any) => x.id));
  story.parts.forEach((p: any, i: number) => { const text = p.sentences.join(' '), w = PC.phraseWords(text); assert.ok(!ids.has(p.id)); assert.ok(doc.includes(`**Part ${i + 1}. ${p.title}**`) && doc.includes('> ' + text + '\n'), p.title); assert.ok(doc.includes(`${p.question} **${p.answer}** (wrong: ${p.others.join(', ')})`), p.question); assert.ok(w.length >= 35 && w.length <= 48); assert.equal(p.sentences.length, 4);
    assert.ok(entry(p.word) && w.includes(p.word)); c[lockOf(entry(p.word))] = (c[lockOf(entry(p.word))] || 0) + 1; assert.ok(!w.includes(p.answer)); assert.equal(new Set([p.answer, ...p.others]).size, 3); assert.equal(p.question.split(' ').filter((t: string) => t === '...').length, 1); assert.ok(p.clue >= 1 && p.clue <= 4); assert.equal(p.sentences.flatMap(PL.passageTokens).map((t: any) => t.shown).join(' '), text); assert.equal(PL.passageTokens(p.question).length, p.question.split(' ').length - 1); });
  assert.deepEqual(c, Object.fromEntries(LOCKS.map((k) => [k, 2]))); for (const x of [ST.STORY_SO_FAR, ST.LOOK_BACK]) assert.ok(doc.includes(`| ${x.title} | ${x.line} | ${x.es} |`), x.title);
});
ok('the place is kept: the next battle goes on with the next part, and after Part 8 the story starts over', () => {
  delete store.rift_runners_story_place_v1; const seen: any[] = []; for (let k = 0; k < 18; k++) { const d = new SC.StoryDeck(), t = d.take(story); seen.push([t.n, t.last?.title ?? null, t.startsOver]); SC.saveStoryPlace(story, SC.nextStoryPlace(story, SC.loadStoryPlace(story))); }
  assert.deepEqual(seen.map((s) => s[0]), [1, 2, 3, 4, 5, 6, 7, 8, 1, 2, 3, 4, 5, 6, 7, 8, 1, 2]); assert.deepEqual(seen.map((s) => s[2]).map((x, i) => (x ? i : -1)).filter((x) => x >= 0), [8, 16]); assert.equal(seen[0][1], null); assert.equal(seen[1][1], 'The first rift'); assert.equal(seen[8][1], null);
  assert.ok(Object.keys(store).filter((k) => /story/.test(k)).every((k) => k.startsWith('rift_runners_')), 'Start fresh erases it');
  for (const bad of ['', '{', 'null', '[]', '{"road-so-far":{"next":99,"ended":0}}', '{"road-so-far":{"next":-1}}', '{"road-so-far":7}']) { store.rift_runners_story_place_v1 = bad; assert.deepEqual(SC.loadStoryPlace(story), { next: 0, ended: 0 }, bad); SC.saveStoryPlace(story, { next: 3, ended: 1 }); assert.deepEqual(SC.loadStoryPlace(story), { next: 3, ended: 1 }, bad); }
  assert.deepEqual(SC.loadStoryPlace(story, { getItem() { throw new Error('blocked'); }, setItem() { throw new Error('blocked'); } } as any), { next: 0, ended: 0 }); SC.saveStoryPlace(story, { next: 1, ended: 0 }, { getItem() { throw new Error('blocked'); }, setItem() { throw new Error('blocked'); } } as any); delete store.rift_runners_story_place_v1;
});
ok('a part counts as four words and a right first answer as one more; by tap a wrong answer is one missed read', () => {
  const r = (o: any) => SC.storyReads({ mode: 'speak', tries: 0, usedHelp: false, revealed: false, answerRight: true, ...o }); const T = true, F = false;
  assert.deepEqual(r({}), [T, T, T, T, T]); assert.deepEqual(r({ answerRight: false }), [T, T, T, T]); assert.deepEqual(r({ tries: 1 }), [F, F, F, F, T]); assert.deepEqual(r({ usedHelp: true, answerRight: false }), [F, F, F, F]); assert.deepEqual(r({ mode: 'tap' }), [T, T, T, T, T]); assert.deepEqual(r({ mode: 'tap', answerRight: false }), [T, T, T, F]); assert.deepEqual(r({ mode: 'tap', revealed: true, answerRight: false }), [F, F, F, F]);
});
ok('4000 battles of 7 waves: 2 to 4 words between parts, never inside the last-word warning, 4 to 7 parts a battle', () => {
  const every = Math.max(1, lv.waveEvery), counts: number[] = []; let warn = 0, waves = 0;
  for (let g = 0; g < 4000; g++) { const d = new SC.StoryDeck(); let parts = 0, gap = 0, left = every, wave = 0; let sawOne = false;
    while (wave < lv.minWaves) { let step: number; if (d.due(left)) { assert.ok(gap >= 2, 'gap ' + gap); assert.ok(left === 1 || left > 5); d.take(story, { next: 0, ended: 0 }); parts++; gap = 0; step = Math.random() < 0.8 ? 5 : 4; } else { d.noteWord(); gap++; step = 1; }
      if (left === 1) sawOne = true; const over = step - left; left -= step; if (left <= 0) { wave++; waves++; if (sawOne) warn++; sawOne = false; left = Math.max(1, every - Math.max(0, over)); } } counts.push(parts); }
  assert.equal(warn, waves, 'the last-word warning always shows'); const avg = counts.reduce((a, b) => a + b, 0) / counts.length; console.log('   words a wave', every, 'parts a battle: average', avg.toFixed(1), 'least', Math.min(...counts), 'most', Math.max(...counts)); assert.ok(avg >= 4 && avg <= 8, String(avg));
});
if (!process.env.WORLD) ok("stand-in: Blackout Hollow's map, waves and health until the World batch", () => { for (const k of ['pathUv', 'waves', 'balance', 'campUv', 'defenders']) assert.equal(js(lv[k]), js(L.LEVELS['w8-l4'][k]), k); });
if (process.env.CLIPS) ok('clips: every word, choice, order word, story word, question word and line is recorded', () => {
  const man = Object.assign({}, ...A.WORD_PACKS.map((d: string) => JSON.parse(fs.readFileSync(`public/assets/audio/${d}/manifest.json`, 'utf8')).en)), ui = JSON.parse(fs.readFileSync('public/assets/audio/ui/manifest.json', 'utf8')).en, miss = new Set<string>(), need = (k: string) => { if (!man[k]) miss.add(k); };
  for (const e of all) [e.w, ...e.options].forEach(need); for (const o of B.BATTLE_ORDER_BANKS['w8-l5']) [...o.text.toLowerCase().match(/[a-z']+/g), ...o.others].forEach(need);
  for (const p of story.parts) { [...PC.phraseWords([p.title, ...p.sentences, p.question].join(' ')), p.answer, ...p.others].forEach(need); if (!ui[SC.storyClip(p.id)]) miss.add(p.id); } for (const x of [ST.STORY_SO_FAR, ST.LOOK_BACK]) if (!ui[x.id]) miss.add(x.id);
  const s = RS.getRiftSeal(lv); for (const k of ['short', 'normal', 'long']) { s.sentences[k].flatMap(RS.sealWords).forEach(need); for (const c of s.checks[k]) c.others.forEach(need); } assert.deepEqual([...miss], []);
});
console.log(`${pass} of ${n} passed`); process.exit(pass === n ? 0 : 1);
