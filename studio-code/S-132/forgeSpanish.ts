// S-132 (Claude, Dec 7): a Spanish line under the Forge feedback when Spanish captions are on.
// Each English Forge coaching line maps to one Spanish line. Lines not listed here get no Spanish line.
// The Spanish names the marked part of the word in place of the sound itself, so no sound name is translated.
// Button names stay as they appear on screen (Forge, SAY IT). These lines join the Spanish teacher's review.

export const FORGE_SPANISH_LINES: { match: RegExp; es: string }[] = [
  {
    match: /^The mic heard something different\. Check the .+, then read it again\.$/,
    es: 'El micrófono oyó algo diferente. Mira la parte marcada de la palabra y vuelve a leerla.',
  },
  {
    match: /^Look at the .+, then try again\.$/,
    es: 'Mira la parte marcada de la palabra y vuelve a intentarlo.',
  },
  {
    match: /^Listen to the word, then say it or tap Forge\.$/,
    es: 'Escucha la palabra. Luego dila o toca Forge.',
  },
  {
    match: /^Listen to the word, then tap Forge\.$/,
    es: 'Escucha la palabra y luego toca Forge.',
  },
  {
    match: /^Here it is\. Listen, then tap Forge\.$/,
    es: 'Aquí está. Escucha y luego toca Forge.',
  },
  {
    match: /^The mic could not tell those sounds apart\. Tap the sound that matches the word, then press Forge\.$/,
    es: 'El micrófono no pudo distinguir esos sonidos. Toca el sonido que va con la palabra y luego toca Forge.',
  },
  {
    match: /^The mic caught no word\. Press SAY IT and try again\.$/,
    es: 'El micrófono no oyó ninguna palabra. Toca SAY IT y vuelve a intentarlo.',
  },
  {
    match: /^The checker missed that one\. Press the mic and say it again\.$/,
    es: 'El micrófono no captó esa palabra. Toca SAY IT y dila otra vez.',
  },
  {
    match: /^Speak mode could not check this word right now\. Use the sound choices below\.$/,
    es: 'Ahora no se puede revisar esta palabra con la voz. Usa las opciones de sonido de abajo.',
  },
  {
    match: /^Let's run a quick mic check on .+ so Speak Mode fits your voice\.$/,
    es: 'Vamos a hacer una prueba rápida del micrófono para que se ajuste a tu voz.',
  },
  {
    match: /^Read the word\. Tap the sound that matches it, then press Forge\.$/,
    es: 'Lee la palabra. Toca el sonido que va con ella y luego toca Forge.',
  },
];

export function forgeSpanishLine(english: string): string | null {
  const line = (english || '').trim();
  for (const row of FORGE_SPANISH_LINES) {
    if (row.match.test(line)) return row.es;
  }
  return null;
}
