// Writes every Spanish line of the Studio game to one JSON list, for tools/spanish-review/build_page.py.
// Usage: <studio>/node_modules/.bin/tsx tools/spanish-review/dump.mts STUDIO_FOLDER OUT.json   (absolute paths)
// Row: { sec, where, en, es, word?, def?, cognate?, level? }. Screen text typed inside components comes from
// screen-lines.json (typed by hand); check_complete.py proves that nothing in the source was missed.
import { writeFileSync, readFileSync } from 'fs';
import { dirname, join } from 'path';
import { fileURLToPath } from 'url';
const [studio, outFile] = process.argv.slice(2);
const imp = (p: string): Promise<any> => import(join(studio, 'src', p));
const L = await imp('data/level1.ts'), E = await imp('data/ellSpanish.ts'), S = await imp('data/cutsceneScripts.ts');
const T = await imp('data/tutorial.ts'), I = await imp('data/intel.ts'), R = await imp('data/scoutReports.ts');
const P = await imp('data/phrases.ts'), PA = await imp('data/passages.ts'), ST = await imp('data/stories.ts');
const G = await imp('data/loadoutGroups.ts'), V = await imp('data/videoCaptions.ts'), Q = await imp('lib/languageQuestion.ts');
const C = await imp('lib/crystalLimit.ts'), SC = await imp('lib/riftScan.ts'), SB = await imp('lib/scoutReport.ts');
const rows: any[] = [];
const add = (sec: string, where: string, en: string, es: string | undefined | null, more: any = {}) => { if (es) rows.push({ sec, where, en: en ?? '', es, ...more }); };
const levelName = (id: string) => { const lv = L.LEVELS[id]; return `World ${lv.worldId ?? id[1]} Level ${lv.num}, ${lv.name}`; };
const tag = (id: string) => id.toUpperCase();

const seen = new Set<string>();
for (const id of L.LEVEL_ORDER) for (const w of L.LEVELS[id].realWords) {
  const g = E.getWordGloss(w.w, w.es, w.cognate); if (!g) { console.log('NO SPANISH', id, w.w); continue; }
  const key = w.w.toLowerCase() + '|' + g.es; if (seen.has(key)) continue; seen.add(key);
  add('Word meanings', w.w, g.enDef, g.es, { word: w.w, def: g.enDef, cognate: !!g.cognate, level: tag(id) });
}
for (const [k, t] of Object.entries<any>(E.SPANISH_RULE_TIPS)) {
  const r = L.getPatternRule(k);
  add('Sound tips', k, r?.ruleLine ?? '', `${t.tipEs} ${t.bridgeEs}`, { label: t.labelEs, tip: t.tipEs, bridge: t.bridgeEs });
}
for (const id of L.LEVEL_ORDER) for (const part of ['opening', 'victory', 'defeat']) {
  const beats = S.CUTSCENE_SCRIPTS[id]?.[part];
  if (!beats) { console.log('no script', id, part); continue; }
  for (const b of beats) b.es.forEach((es: string, i: number) => add('Cutscenes', `${tag(id)} ${part}, ${b.id} line ${i + 1}`, b.captions[i] ?? 'Whole voice line: ' + b.voiceText, es));
}
for (const [src, caps] of Object.entries<any>(V.VIDEO_CAPTIONS)) for (const c of caps) add('Video captions', src.split('/').pop()!, c.en, c.es);
for (const s of T.TUTORIAL_STEPS) { add('Tutorial', 'Step ' + s.number, s.en, s.es); add('Tutorial', 'Step ' + s.number + ' in tap mode', s.tapOnlyEn, s.tapOnlyEs); }
for (const [k, d] of Object.entries<any>(E.SPANISH_DEFENDERS)) {
  const en = L.DEFENDERS[k];
  add('Towers and powers', `Tower name (${k})`, en.name, d.nameEs); add('Towers and powers', `Tower card (${k})`, en.desc, d.descEs);
  for (const b of ['a', 'b']) { const sp = en.specs?.[b] ?? en.specializations?.[b] ?? en.spec?.[b] ?? {}; add('Towers and powers', `Upgrade name (${k})`, sp.name, d.spec[b].nameEs); add('Towers and powers', `Upgrade card (${k})`, sp.desc ?? sp.description, d.spec[b].descEs); }
}
for (const [k, d] of Object.entries<any>(E.SPANISH_HERO_POWERS)) { const en = L.HERO_POWERS[k]; add('Towers and powers', `Hero power name (${k})`, en.name, d.nameEs); add('Towers and powers', `Hero power card (${k})`, en.desc, d.descEs); }
for (const g of G.LOADOUT_GROUPS) { add('Towers and powers', 'Loadout group name', g.name, g.nameEs); add('Towers and powers', 'Loadout group', g.hint, g.hintEs); }
add('Towers and powers', 'Loadout group name', 'More', 'Más');
for (const [k, c] of Object.entries<any>(I.CREATURE_INTEL)) { add('Creature cards', `${k}, what it does`, c.does, c.esDoes); add('Creature cards', `${k}, what beats it`, c.beats, c.esBeats); }
add('Scout report questions', 'every report with no question of its own', R.SCOUT_QUESTION, '¿Qué va a venir primero?');
const qs = new Set<string>();
for (const [id, list] of Object.entries<any>(R.SCOUT_REPORTS)) for (const r of list) { if (!r.questionEs) continue; const k = r.question + '|' + r.questionEs; if (qs.has(k)) continue; qs.add(k); add('Scout report questions', tag(id) + ' wave ' + r.wave, r.question, r.questionEs, { ctx: r.text }); }
const B = SB.SCOUT_BONUS_TEXT;
add('Scout report questions', 'The dare', B.dare, B.dareEs); add('Scout report questions', 'Dare button', B.keep, B.keepEs); add('Scout report questions', 'Dare button', B.hide(10), B.hideEs(10)); add('Scout report questions', 'Dare button', B.lookBack, B.lookBackEs); add('Scout report questions', 'Dare', B.oneMore, B.oneMoreEs);
add('Reading cards', 'Phrase card', P.PHRASE_LINE, P.PHRASE_LINE_ES);
const ml = new Set<string>(); for (const list of Object.values<any>(P.MARK_LINES)) for (const m of list) if (!ml.has(m.id)) { ml.add(m.id); add('Reading cards', 'Mark card', m.line, m.es); }
for (const m of PA.PASSAGE_READ_LINES) add('Reading cards', 'Passage card', m.line, m.es);
add('Reading cards', 'Read it again card', PA.READ_AGAIN.line, PA.READ_AGAIN.es); add('Reading cards', 'Story card', ST.STORY_SO_FAR.line, ST.STORY_SO_FAR.es); add('Reading cards', 'Story card', ST.LOOK_BACK.line, ST.LOOK_BACK.es);
const X = SC.SCAN_TEXT;
for (const k of ['intro', 'introAgain', 'madeUpNote', 'doneLine', 'partDoneLine', 'cogsLine']) add('Rift Scan', k, X[k], X[k + 'Es']);
X.partIntroEs.forEach((es: string, i: number) => add('Rift Scan', `part ${i + 1} intro`, X.partIntro[i], es));
const LQ = Q.LANGUAGE_QUESTION_TEXT;
add('Other screen text', 'First launch question', LQ.en, LQ.es); add('Other screen text', 'First launch question', LQ.yes, LQ.yesEs); add('Other screen text', 'First launch question', LQ.no, LQ.noEs);
add('Other screen text', 'Rune Forge', C.CRYSTALS_FULL_MESSAGE, C.CRYSTALS_FULL_MESSAGE_ES); add('Other screen text', 'Rune Forge', C.NOTHING_TO_BUY_LINE, C.NOTHING_TO_BUY_LINE_ES);
// Screen lines are typed by hand, so each one is looked up in its own source file. { } marks a value the game fills in.
const here = dirname(fileURLToPath(import.meta.url)), fixes = JSON.parse(readFileSync(join(here, 'fixes-s597.json'), 'utf8'));
const flat = (t: string) => t.replace(/\s+/g, ' ');
for (const s of JSON.parse(readFileSync(join(here, 'screen-lines.json'), 'utf8'))) {
  const code = flat(readFileSync(join(studio, 'src', s.file), 'utf8')), inCode = (t: string) => flat(t).split(/\{[^}]*\}/).every((p) => code.includes(p.trim()));
  let es = s.es; if (!inCode(es)) for (const f of fixes) if (!f.word && es.includes(f.old)) es = es.replace(f.old, f.new);
  if (!inCode(es)) console.log('NOT IN THE CODE ANY MORE, fix screen-lines.json:', s.file, es);
  add('Other screen text', s.where, s.en, es);
}
writeFileSync(outFile, JSON.stringify(rows, null, 1));
const n: any = {}; for (const r of rows) n[r.sec] = (n[r.sec] ?? 0) + 1;
console.log(rows.length, JSON.stringify(n), 'rows with no English:', rows.filter((r) => !r.en).map((r) => r.where + ' ' + r.es).slice(0, 12));
// Lines still in the code that no student can reach: old cutscene captions kept as a fallback.
const live = new Set(S.allScriptBeats().map((b: any) => b.id));
console.log('old caption ids with no live scene:', Object.keys(E.SPANISH_CUTSCENE_CAPTIONS).filter((k) => !live.has(k)).join(' '));
