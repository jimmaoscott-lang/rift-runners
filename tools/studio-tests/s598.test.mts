// Run: tsx s598.test.mts STUDIO_FOLDER  (a Studio copy with S-598 in it)
import { readFileSync, existsSync } from 'fs'; import { join } from 'path';
const st = process.argv[2]; const { SPANISH_RULE_TIPS } = await import(join(st, 'src/data/ellSpanish.ts')); const { spanishTipSteps, spanishSpokenText } = await import(join(st, 'src/lib/spanishSpeech.ts'));
let ok = 0, bad = 0; const t = (n: string, c: boolean, x: any = '') => { c ? ok++ : bad++; if (!c) console.log('FAIL', n, x); };
const en = new Set<string>(); for (const d of ['words', 'words2', 'words3']) { const p = join(st, 'public/assets/audio', d, 'manifest.json'); if (existsSync(p)) Object.keys(JSON.parse(readFileSync(p, 'utf8')).en).forEach((k) => en.add(k)); }
t('slash', spanishSpokenText('espalda / atrás') === 'espalda, atrás'); t('sound marks', spanishSpokenText('(a larga /ei/).') === '(a larga ei).'); t('suffix', spanishSpokenText('La -ing dice') === 'La ing dice'); t('prefix', spanishSpokenText('La parte tele- quiere') === 'La parte tele quiere'); t('plain', spanishSpokenText('más rápido') === 'más rápido'); t('inside hyphen', spanishSpokenText('ca-sa') === 'ca-sa');
const letters = (s: string) => s.toLowerCase().replace(/[^\p{L}]/gu, ''); const noClip = new Set<string>(); let words = 0, longest = 0;
for (const [k, tip] of Object.entries<any>(SPANISH_RULE_TIPS)) {
  const full = tip.tipEs + ' ' + tip.bridgeEs, steps: any[] = spanishTipSteps(k, full);
  t('nothing lost ' + k, letters(steps.map((s) => s.es ?? s.word).join('')) === letters(full), steps);
  for (const s of steps) { if (s.word) { words++; if (!en.has(s.word)) noClip.add(s.word); } else { longest = Math.max(longest, s.es.length); t('no slash ' + k, !s.es.includes('/'), s.es); } }
  if (process.argv[3] === 'show') console.log(k, steps.map((s) => (s.word ? '[' + s.word + ']' : s.es)).join(' | '));
}
const w = (k: string) => spanishTipSteps(k, SPANISH_RULE_TIPS[k].tipEs + ' ' + SPANISH_RULE_TIPS[k].bridgeEs).filter((s: any) => s.word).map((s: any) => s.word).join(' ');
t('red is English', w('e') === 'red pen', w('e')); t('plan', w('pl') === 'plan', w('pl')); t('coin', w('oi') === 'coin coin', w('oi')); t('sin', !w('ful_less').includes('sin'), w('ful_less')); t('sin ng', w('ng').includes('sin sing'), w('ng')); t('animal', w('multi3') === 'fantastic animal', w('multi3'));
t('words with no clip', [...noClip].sort().join() === 'cow,sheep', [...noClip]);
console.log(`${ok} passed, ${bad} failed; ${words} English words, longest Spanish piece ${longest} letters`); process.exit(bad ? 1 : 0);
