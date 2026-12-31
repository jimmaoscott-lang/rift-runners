// Run: tsx s597.test.mts STUDIO_FOLDER FIXES_JSON  (a Studio copy with S-597 in it)
import { readFileSync } from 'fs'; import { join } from 'path';
const st = process.argv[2]; const imp = (p: string) => import(join(st, 'src', p));
const L: any = await imp('data/level1.ts'), E: any = await imp('data/ellSpanish.ts'), C: any = await imp('data/cutsceneScripts.ts');
let ok = 0, bad = 0; const t = (n: string, c: boolean, x: any = '') => { c ? ok++ : bad++; if (!c) console.log('FAIL', n, x); };
const src: Record<string, string> = {}; const read = (f: string) => (src[f] ??= readFileSync(join(st, f), 'utf8').replace(/\\"/g, '"'));
for (const f of JSON.parse(readFileSync(process.argv[3], 'utf8'))) {
  if (f.word) t(f.word, E.getWordGloss(f.word)?.es === f.new, E.getWordGloss(f.word));
  else { t('new text in ' + f.file + ': ' + f.new, read(f.file).includes(f.new)); if (!f.new.includes(f.old)) t('old text gone from ' + f.file + ': ' + f.old, !read(f.file).includes(f.old)); }
}
let marked = 0, noDef: string[] = []; const never = ['mix', 'chat', 'pin', 'chance', 'target', 'magnet', 'helmet', 'contest', 'expect', 'quiet', 'urge'];
const seen = new Set<string>();
for (const id of L.LEVEL_ORDER) for (const w of L.LEVELS[id].realWords) { if (seen.has(w.w)) continue; seen.add(w.w); const g = E.getWordGloss(w.w, w.es, w.cognate); if (g.cognate) marked++; if (!g.enDef) noDef.push(w.w); }
t('every word has a meaning line', !noDef.length, noDef); t('animal is marked', E.getWordGloss('animal', 'animal', true).cognate); for (const w of never) t(w + ' is never marked', !E.getWordGloss(w, 'x', true).cognate);
let joined = 0; for (const b of C.allScriptBeats()) { const s0 = C.getScriptSpanishCaption(b.id, 0); if (!b.captions.length) { joined++; t('whole Spanish for ' + b.id, s0 === b.es.join(' '), s0); } else b.es.forEach((e: string, i: number) => t(b.id + ' ' + i, C.getScriptSpanishCaption(b.id, i) === e)); }
t('no Sello for a lock', !/Sellos/.test(JSON.stringify(C.CUTSCENE_SCRIPTS)));
console.log(`${ok} passed, ${bad} failed; ${marked} of ${seen.size} words marked as cognates; ${joined} scenes joined`); process.exit(bad ? 1 : 0);
