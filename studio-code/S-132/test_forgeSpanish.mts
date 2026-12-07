// S-132 unit checks. Copy to the Studio root and run: node_modules/.bin/tsx test_forgeSpanish.mts
import { forgeSpanishLine, FORGE_SPANISH_LINES } from './src/lib/forgeSpanish.ts';
import fs from 'fs';
let pass = 0, fail = 0;
const ck = (name: string, ok: boolean, d: unknown = '') => { ok ? pass++ : fail++; if (!ok) console.log('FAIL', name, d); };
const cases: [string, string | null][] = [
  ['The mic heard something different. Check the "sh" sound, then read it again.', 'El micrófono oyó algo diferente. Mira la parte marcada de la palabra y vuelve a leerla.'],
  ['The mic heard something different. Check the silent e, then read it again.', 'El micrófono oyó algo diferente. Mira la parte marcada de la palabra y vuelve a leerla.'],
  ['The mic heard something different. Check the vowel sound, then read it again.', 'El micrófono oyó algo diferente. Mira la parte marcada de la palabra y vuelve a leerla.'],
  ['Look at the soft c, then try again.', 'Mira la parte marcada de la palabra y vuelve a intentarlo.'],
  ['Look at the "tch" sound, then try again.', 'Mira la parte marcada de la palabra y vuelve a intentarlo.'],
  ['Listen to the word, then say it or tap Forge.', 'Escucha la palabra. Luego dila o toca Forge.'],
  ['Listen to the word, then tap Forge.', 'Escucha la palabra y luego toca Forge.'],
  ['Here it is. Listen, then tap Forge.', 'Aquí está. Escucha y luego toca Forge.'],
  ['The mic could not tell those sounds apart. Tap the sound that matches the word, then press Forge.', 'El micrófono no pudo distinguir esos sonidos. Toca el sonido que va con la palabra y luego toca Forge.'],
  ['The mic caught no word. Press SAY IT and try again.', 'El micrófono no oyó ninguna palabra. Toca SAY IT y vuelve a intentarlo.'],
  ['The checker missed that one. Press the mic and say it again.', 'El micrófono no captó esa palabra. Toca SAY IT y dila otra vez.'],
  ['Speak mode could not check this word right now. Use the sound choices below.', 'Ahora no se puede revisar esta palabra con la voz. Usa las opciones de sonido de abajo.'],
  ["Let's run a quick mic check on sh digraph so Speak Mode fits your voice.", 'Vamos a hacer una prueba rápida del micrófono para que se ajuste a tu voz.'],
  ['Read the word. Tap the sound that matches it, then press Forge.', 'Lee la palabra. Toca el sonido que va con ella y luego toca Forge.'],
  ['Forged. You\'ll see this word again soon.', null],
  ['Opening mic...', null],
  ['', null],
];
for (const [en, es] of cases) ck('map: ' + en, forgeSpanishLine(en) === es, forgeSpanishLine(en));
// Every English line the Forge panel sets that this file means to cover is still in RuneForgePanel.tsx
const panel = fs.readFileSync('./src/components/RuneForgePanel.tsx', 'utf8');
for (const s of ["The mic heard something different. Check the ${hintSoundPhrase(cur, pat)}, then read it again.", 'The mic caught no word. Press SAY IT and try again.', 'Listen to the word, then say it or tap Forge.', 'Here it is. Listen, then tap Forge.', 'Read the word. Tap the sound that matches it, then press Forge.', 'The checker missed that one. Press the mic and say it again.', 'The mic could not tell those sounds apart.'])
  ck('panel has: ' + s, panel.includes(s));
ck('old blaming line gone', !panel.includes('read it clearly'));
ck('old first-miss line gone', !panel.includes("Let's check the ${hintSoundPhrase"));
for (const r of FORGE_SPANISH_LINES) ck('no dash or label in: ' + r.es, !/[—–]|\bELL\b|\bL1\b/.test(r.es));
console.log(`${pass} of ${pass + fail} pass`);
