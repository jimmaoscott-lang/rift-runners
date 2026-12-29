// Dumps every learning card (rule card) the Studio can show, for build.py.
// Run from the Studio folder: STUDIO=$PWD node_modules/.bin/tsx <this file> OUT.json
import { writeFileSync } from 'fs';
import { pathToFileURL } from 'url';
const studio = process.env.STUDIO || process.cwd();
const L: any = await import(pathToFileURL(`${studio}/src/data/level1.ts`).href);
const E: any = await import(pathToFileURL(`${studio}/src/data/ellSpanish.ts`).href);
import { existsSync, readFileSync } from 'fs';
// The card picks its rule the way SoundRuleModal.tsx does: its own pattern for the patterns listed there, else the vowel sound.
const modal = readFileSync(`${studio}/src/components/SoundRuleModal.tsx`, 'utf8');
const ownBlock = modal.slice(modal.indexOf('const useOwnPattern'), modal.indexOf('const rule = getPatternRule'));
const own = [...ownBlock.matchAll(/pattern === '([^']+)'/g)].map((m) => m[1]);
if (own.length < 5) throw new Error('could not read useOwnPattern from SoundRuleModal.tsx');
// Dec 22 (S-368): a World 7 word that doubles a letter or drops an e also shows that spelling card (RuneForgePanel.tsx).
const EW: any = existsSync(`${studio}/src/data/endingWords.ts`) ? await import(pathToFileURL(`${studio}/src/data/endingWords.ts`).href) : null;
const out: any = { own, order: L.LEVEL_ORDER, rules: L.PATTERN_RULES, tips: E.SPANISH_RULE_TIPS, levels: {} };
for (const [id, lv] of Object.entries(L.LEVELS as Record<string, any>)) {
  out.levels[id] = { worldId: lv.worldId, num: lv.num, name: lv.name, worldName: lv.worldName, vowels: lv.vowels,
    comingSoon: lv.comingSoon, isPlacement: lv.isPlacement,
    words: [...lv.realWords, ...lv.runes].map((w: any) => {
      // same as getWordPattern in RuneForgePanel.tsx
      const p = String(w.pattern || (w.w.match(/[aeiou]/) || [lv.vowels[0]])[0]);
      return { w: w.w, kind: w.kind, pattern: p, vowelSound: w.vowelSound || null, rule: own.includes(p) ? p : w.vowelSound || p };
    }) };
  if (EW) for (const w of [...lv.realWords, ...lv.runes]) {
    const r = EW.isEndingPattern(w.pattern) ? EW.endingOf(w.w)?.rule : null;
    if (r) out.levels[id].words.push({ w: w.w, kind: w.kind, pattern: r, vowelSound: null, rule: r });
  }
}
// Dec 24 (S-395): the "What a prefix is" card belongs to no lock; the Forge shows it once, before the first prefix card.
const PW: any = existsSync(`${studio}/src/data/prefixWords.ts`) ? await import(pathToFileURL(`${studio}/src/data/prefixWords.ts`).href) : null;
if (PW) for (const lv of Object.values(out.levels) as any[]) {
  const first = lv.words.find((w: any) => PW.PREFIX_WORDS?.[w.w] || ['un', 're', 'pre', 'dis_mis'].includes(w.pattern));
  if (first) lv.words.push({ ...first, pattern: PW.PREFIX_CARD, vowelSound: null, rule: PW.PREFIX_CARD });
}
// Dec 24 (S-415): a root word shows the card for its own root after the "what a root is" card (RuneForgePanel.tsx).
const RW: any = existsSync(`${studio}/src/data/partWords.ts`) ? await import(pathToFileURL(`${studio}/src/data/partWords.ts`).href) : null;
if (RW) for (const lv of Object.values(out.levels) as any[]) for (const w of lv.words.filter((w: any) => w.pattern === 'roots')) {
  const r = RW.rootCardOf(w.w); if (r) lv.words.push({ ...w, pattern: r, vowelSound: null, rule: r });
}
// Dec 25 (S-447, S-449): a Latin prefix word also shows its second card (im- for not, n turns to m); the phrase card's rule line is no lock card.
const LW: any = existsSync(`${studio}/src/data/latinWords.ts`) ? await import(pathToFileURL(`${studio}/src/data/latinWords.ts`).href) : null;
if (LW) for (const lv of Object.values(out.levels) as any[]) for (const w of lv.words.filter((w: any) => LW.LATIN_PATTERNS.includes(w.pattern))) {
  const r = LW.latinCardOf(w.w); if (r) lv.words.push({ ...w, pattern: r, vowelSound: null, rule: r });
}
// Dec 26 (S-465): a Greek word also shows its second card (ph says f, ology, the strong beat, ch says k).
const GW: any = existsSync(`${studio}/src/data/greekWords.ts`) ? await import(pathToFileURL(`${studio}/src/data/greekWords.ts`).href) : null;
if (GW) for (const lv of Object.values(out.levels) as any[]) for (const w of lv.words.filter((w: any) => GW.GREEK_PATTERNS.includes(w.pattern))) {
  const r = GW.greekCardOf(w.w); if (r) lv.words.push({ ...w, pattern: r, vowelSound: null, rule: r });
}
const PH: any = existsSync(`${studio}/src/data/phrases.ts`) ? await import(pathToFileURL(`${studio}/src/data/phrases.ts`).href) : null;
if (PH) {
  out.rules = { ...out.rules, phrase: { label: 'Phrase cards', shortLabel: 'phrase', show: 'connect', word: 'connect', ruleAudioId: 'rule.phrase.v1', ruleLine: PH.PHRASE_LINE } };
  for (const id of Object.keys(PH.PHRASE_BANKS)) out.levels[id]?.words.push({ w: 'phrase', kind: 'real', pattern: 'phrase', vowelSound: null, rule: 'phrase' });
  // Dec 27 (S-479): the five lines for the marks on a sentence card.
  for (const [mark, ls] of Object.entries((PH.MARK_LINES || {}) as Record<string, any[]>)) for (const l of ls) {
    const k = l.id.split('.')[1], id = Object.keys(PH.PHRASE_BANKS).find((x) => PH.PHRASE_BANKS[x].some((q: any) => q.mark === mark));
    if (!out.rules[k]) out.rules[k] = { label: `Sentence cards: ${k.slice(5)}`, shortLabel: k.slice(5), show: 'connect', word: 'connect', ruleAudioId: l.id, ruleLine: l.line };
    if (id && !out.levels[id].words.some((w: any) => w.rule === k)) out.levels[id].words.push({ w: 'phrase', kind: 'real', pattern: k, vowelSound: null, rule: k });
  }
}
// Dec 28 (S-501, S-502): the passage card's three read lines, its "Read it again" card, and the passages themselves (one clip each, in the ui pack).
const PA: any = existsSync(`${studio}/src/data/passages.ts`) ? await import(pathToFileURL(`${studio}/src/data/passages.ts`).href) : null;
if (PA) for (const [id, bank] of Object.entries(PA.PASSAGE_BANKS as Record<string, any[]>)) {
  const rows: any[] = [...bank.map((p) => ({ k: `passage_${p.id}`, label: `Passage: ${p.word}`, id: `passage.${p.id}.v1`, line: p.sentences.join(' ') })),
    ...PA.PASSAGE_READ_LINES.map((l: any, i: number) => ({ k: `passage_read${i + 1}`, label: `Passage card: read ${i + 1}`, id: l.id, line: l.line })), { k: 'passage_again', label: PA.READ_AGAIN.title, id: PA.READ_AGAIN.id, line: PA.READ_AGAIN.line }];
  for (const r of rows) { out.rules[r.k] ??= { label: r.label, shortLabel: 'passage', show: 'passage', word: 'passage', ruleAudioId: r.id, ruleLine: r.line }; out.levels[id]?.words.push({ w: 'passage', kind: 'real', pattern: r.k, vowelSound: null, rule: r.k }); }
}
// Dec 29 (S-522, S-525): the story parts (one clip each, in the ui pack) and the two lines of a story card.
const SY: any = existsSync(`${studio}/src/data/stories.ts`) ? await import(pathToFileURL(`${studio}/src/data/stories.ts`).href) : null;
if (SY) for (const [id, st] of Object.entries(SY.STORIES as Record<string, any>)) {
  const rows: any[] = [...st.parts.map((p: any, i: number) => ({ k: `story_${p.id}`, label: `Story part ${i + 1}: ${p.title}`, id: `story.${p.id}.v1`, line: p.sentences.join(' ') })),
    { k: 'story_so_far', label: SY.STORY_SO_FAR.title, id: SY.STORY_SO_FAR.id, line: SY.STORY_SO_FAR.line }, { k: 'story_look_back', label: SY.LOOK_BACK.title, id: SY.LOOK_BACK.id, line: SY.LOOK_BACK.line }];
  for (const r of rows) { out.rules[r.k] ??= { label: r.label, shortLabel: 'story', show: 'story', word: 'story', ruleAudioId: r.id, ruleLine: r.line }; out.levels[id]?.words.push({ w: 'story', kind: 'real', pattern: r.k, vowelSound: null, rule: r.k }); }
}
// Dec 29 (S-538, S-540): the crystal gauge tip and the two lines a tap on the gauge plays (ui pack). They are no learning card; they sit under World 1 so they can be heard.
const app = readFileSync(`${studio}/src/App.tsx`, 'utf8'), hud = readFileSync(`${studio}/src/components/BattleHUD.tsx`, 'utf8');
const tip = app.match(/const KILL_CAP_TIP = '([^']+)'/)?.[1];
if (tip) for (const [k, label, id, line] of [['gauge_tip', 'Crystal gauge: the one-time tip', 'tip.killCap.v1', tip], ...[...hud.matchAll(/speakLine\('(hud\.kill[^']+)', '([^']+)'\)/g)].map((m) => [`gauge_${m[1]}`, m[1].includes('Full') ? 'Crystal gauge: tapped when full' : 'Crystal gauge: tapped', m[1], m[2]])]) {
  out.rules[k] ??= { label, shortLabel: 'gauge', show: 'gauge', word: 'gauge', ruleAudioId: id, ruleLine: line }; out.levels['w1-l5']?.words.push({ w: 'gauge', kind: 'real', pattern: k, vowelSound: null, rule: k });
}
// Dec 24: cards for word parts (World 6 and 7) play the rule line and then the student's own word part by part: no "as in".
const AU: any = await import(pathToFileURL(`${studio}/src/lib/audio.ts`).href);
out.syllable = Object.keys(out.rules).filter((k) => k === 'phrase' || k.startsWith('mark_') || k.startsWith('passage_') || k.startsWith('story_') || k.startsWith('gauge_') || AU.isSyllablePattern(k));
out.packs = AU.WORD_PACKS || ['words'];
writeFileSync(process.argv[2], JSON.stringify(out, null, 1));
console.log(Object.keys(out.rules).length, 'rules,', Object.keys(out.levels).length, 'levels');
