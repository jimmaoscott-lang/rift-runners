"""S-465 (Claude, Dec 26): Null Field reading code: tele- and auto-, photo- and micro-, bio- and geo-, graph and -meter. Tiles, eight
rule cards, lock colours, the mic check and its Sound check. Applies to Studio 9656c90. Usage: python3 s465_patch.py ROOT"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
from rep import rep
import w8l2_list as W
R = sys.argv[1]
real, runes = W.rows()
loud, rv = W.vowel_places()
wrapped = lambda items: ''.join('  ' + ', '.join(items[i:i + 6]) + ',\n' for i in range(0, len(items), 6))

open(f'{R}/src/data/greekWords.ts', 'w', encoding='utf8').write("""// S-465 (Claude, Dec 26): words built from Greek parts (tele, auto, photo, micro, bio, geo, graph, meter), from World 8 Level 2. One row
// per word: its Greek part, how many sounds that part has when it comes first, the word that is left when it comes off (only when
// that is a word a student may read in its place: phone for telephone), its second rule card, whether the strong beat moves, and the
// sound key of every tile. A tile always plays its clear form (bio says by-oh, also in biology); the whole word plays as it is said.
// Built by Claude (tools/studio-tests/w8l2_list.py in the director's repo). Copy exactly; do not add or change a row.

/** The four locks of Null Field, two Greek parts each. */
export const GREEK_PATTERNS = ['tele_auto', 'photo_micro', 'bio_geo', 'graph_meter'];
/** Cards that are never locks: -ology, ph says f, the strong beat moves, ch says k. */
export const GREEK_CARDS = ['ology', 'ph_f', 'strong_beat', 'ch_k'];

export interface GreekWord {
  part: string;
  /** How many sounds the first part has. Only in a word with a base. */
  first?: number;
  base?: string;
  card?: string;
  /** The strong beat falls on a tile whose clear form says a long o (biology, photography, thermometer, technology). */
  shift?: boolean;
  sounds: string[];
}

export const GREEK_WORDS: Record<string, GreekWord> = {
  // W8-L2 Null Field
""" + W.table(real, runes) + """};

// The loud vowel of the word, as [its place among the checker's sounds, how many sounds the word has]. The mic uses it the way
// Shifting Sands does (S-425, S-431): a clear other vowel there is a miss or a Sound check.
export const GREEK_LOUD_VOWEL: Record<string, [number, number]> = {
""" + wrapped(loud) + """};
export const GREEK_R_VOWEL: Record<string, [number, number][]> = {
""" + wrapped(rv) + """};

export function greekOf(word?: string): GreekWord | null {
  return GREEK_WORDS[String(word || '').toLowerCase()] || null;
}

export function isGreekPattern(pattern?: string): boolean {
  const p = String(pattern || '');
  return GREEK_PATTERNS.includes(p) || GREEK_CARDS.includes(p);
}

/** The second card of a word: ch says k (technology), -ology (biology), the strong beat (photography) or ph says f (graph). */
export function greekCardOf(word?: string): string | undefined {
  return greekOf(word)?.card;
}
""")

A = 'src/lib/audio.ts'
L447 = "import { isLatinPattern, latinOf, LATIN_PATTERNS, LATIN_CARDS } from '../data/latinWords'; // S-447\n"
rep(R, A, L447, L447 + "import { isGreekPattern, greekOf, GREEK_PATTERNS, GREEK_CARDS } from '../data/greekWords'; // S-465\n")
rep(R, A, "...LATIN_PATTERNS, ...LATIN_CARDS];", "...LATIN_PATTERNS, ...LATIN_CARDS, ...GREEK_PATTERNS, ...GREEK_CARDS];")
rep(R, A, "    if (latin && latin.sounds.length === tiles.length) return latin.sounds[idx];\n", """    if (latin && latin.sounds.length === tiles.length) return latin.sounds[idx];
    // S-465: Greek parts (tele | scope, bio | lo | gy): every tile has its own sound key, the clear form of the part.
    const greek = isGreekPattern(pat) ? greekOf(tiles.join('')) : null;
    if (greek && greek.sounds.length === tiles.length) return greek.sounds[idx];
""")
rep(R, 'src/components/BattleHUD.tsx', "  inter_trans: LOCK_STYLE_PALETTE[0], // S-447\n", """  inter_trans: LOCK_STYLE_PALETTE[0], // S-447
  tele_auto: LOCK_STYLE_PALETTE[1], // S-465
  photo_micro: LOCK_STYLE_PALETTE[4], // S-465
  bio_geo: LOCK_STYLE_PALETTE[2], // S-465
  graph_meter: LOCK_STYLE_PALETTE[0], // S-465
""")
F = 'src/components/RuneForgePanel.tsx'
L = "import { isLatinPattern, latinCardOf } from '../data/latinWords'; // S-447\n"
rep(R, F, L, L + "import { isGreekPattern, greekCardOf } from '../data/greekWords'; // S-465\n")
L = "  if (isPrefixPattern(pat) || isLatinPattern(pat)) return 'prefix and its base'; // S-395, S-447\n"
rep(R, F, L, L + "  if (isGreekPattern(pat)) return 'parts of the word'; // S-465\n")
rep(R, F, "isLatinPattern(lockPat) ? latinCardOf(cur.w) : undefined;", "isLatinPattern(lockPat) ? latinCardOf(cur.w) : isGreekPattern(lockPat) ? greekCardOf(cur.w) : undefined;")

S = 'src/lib/speech.ts'
rep(R, S, "import { decidePartCheck, decideLatinCheck } from './tapCheck'; // S-415, S-447\n", "import { decidePartCheck, decideLatinCheck, decideGreekCheck } from './tapCheck'; // S-415, S-447, S-465\nimport { isGreekPattern, greekOf, GREEK_LOUD_VOWEL, GREEK_R_VOWEL, type GreekWord } from '../data/greekWords'; // S-465\n")
rep(R, S, "|| isLatinPattern(explicit)) return Array.from(keys); // S-368, S-395, S-415, S-447", "|| isLatinPattern(explicit) || isGreekPattern(explicit)) return Array.from(keys); // S-368, S-395, S-415, S-447, S-465")
rep(R, S, "PART_LOUD_VOWEL[key] || LATIN_LOUD_VOWEL[key]; // S-447", "PART_LOUD_VOWEL[key] || LATIN_LOUD_VOWEL[key] || GREEK_LOUD_VOWEL[key]; // S-447, S-465")
rep(R, S, "|| LATIN_R_VOWEL[String(word || '').toLowerCase()] || []) {", "|| LATIN_R_VOWEL[String(word || '').toLowerCase()] || GREEK_R_VOWEL[String(word || '').toLowerCase()] || []) {")
rep(R, S, "function scoreEndingWord(\n", open(f'{HERE}/greekscore.ts.txt', encoding='utf8').read() + "\nfunction scoreEndingWord(\n")
rep(R, S, "  // S-447: a word with a Latin prefix (import, submarine, interrupt).\n", """  // S-465: a word built from Greek parts (telescope, biology, thermometer).
  if (isGreekPattern(explicitKey)) {
    const info = greekOf(target);
    const spanish = opts?.spanishL1 ?? getSpanishL1Mode();
    return info
      ? scoreGreekWord(target, w, ph, info, consAvgMin, wordMin, graceActive, Boolean(activeProfile), spanish)
      : scoreMultiPartWord(w, ph, wordMin, consAvgMin, graceActive, Boolean(activeProfile), false, spanish, true);
  }
  // S-447: a word with a Latin prefix (import, submarine, interrupt).
""")
rep(R, S, "          const partCheck = part && partMissed", """          // S-465: telescope read as "scope", or biology with the strong beat not moved yet: a Sound check.
          const greek = isGreekPattern(word.pattern) ? greekOf(word.w) : null;
          const greekMissed = Boolean(greek) && scored.outcome === 'miss' && scored.diagnostic.kind === 'ending';
          const greekConfirmed = greekMissed && chromeMatched && word.kind !== 'rune';
          const greekCheck = greek && greekMissed && !greekConfirmed && Array.isArray(options?.taughtPatterns) ? decideGreekCheck(word.w, greek, scored.diagnostic.heard || '', chromeHeard) : null;
          const partCheck = part && partMissed""")
rep(R, S, "            latinCheck; // S-447\n", "            latinCheck || // S-447\n            greekCheck; // S-465\n")
rep(R, S, "partConfirmed || latinConfirmed)", "partConfirmed || latinConfirmed || greekConfirmed)")
rep(R, 'src/lib/tapCheck.ts', "// S-381: from Rune Hall a word can also be read with one of these endings (darker for darkness).\n", """// S-465 (Claude, Dec 26): Null Field. The first Greek part was not heard (scope for telescope), or the strong beat was not moved yet
// (by-oh-LOH-jee for biology; heardAs is then empty). When the browser clearly wrote another word built on the same rest
// (microscope for telescope, geology for biology), that is a reading miss, so there is no Sound check.
const GREEK_LIST = ['tele', 'auto', 'photo', 'micro', 'bio', 'geo', 'peri', 'dia', 'centi', 'milli', 'kilo', 'thermo', 'speedo', 'phono', 'poly'];
export function decideGreekCheck(target: string, info: { part: string; base?: string }, heardAs: string, heard: string[]): TapCheck | null {
  const t = String(target || '').toLowerCase();
  if (!t) return null;
  const first = GREEK_LIST.find((p) => t.startsWith(p)) || '';
  const rest = t.slice(first.length);
  const others = first ? GREEK_LIST.map((p) => p + rest).filter((x) => x !== t && x !== info.base) : [];
  const words = heard.join(' ').toLowerCase().split(/[^a-z]+/).filter(Boolean);
  if (words.some((x) => others.includes(x))) return null;
  return { target, partner: heardAs ? info.base || '' : '', reason: 'ending', expected: t, heard: heardAs };
}

// S-381: from Rune Hall a word can also be read with one of these endings (darker for darkness).
""")

CARDS = [
 ('tele_auto', 'tele- and auto-', 'tele-, auto-', 'tele | scope', 'telescope', 'tele- means far: telephone, telescope. auto- means self: automatic, autograph.'),
 ('photo_micro', 'photo- and micro-', 'photo-, micro-', 'photo | graph', 'photograph', 'photo- means light: photograph, photon. micro- means tiny: microscope, microchip.'),
 ('bio_geo', 'bio- and geo-', 'bio-, geo-', 'bio | mass', 'biomass', 'bio- means life: biology, biography. geo- means earth: geology, geography.'),
 ('graph_meter', 'graph and -meter', 'graph, -meter', 'cen | ti | meter', 'centimeter', 'graph means write or draw: telegraph, photograph. -meter means measure: thermometer, speedometer.'),
 ('ology', '-ology', '-ology', 'ec | ology', 'ecology', '-ology means the study of: biology, ecology.'),
 ('ph_f', 'ph says f', 'ph says f', 'photo', 'photo', 'ph says f: photo, graph, phone.'),
 ('strong_beat', 'the strong beat moves', 'strong beat', 'photo | gra | phy', 'photography', 'The strong beat can move in a long word: photograph, photography.'),
 ('ch_k', 'ch can say k', 'ch says k', 'tech | no | lo | gy', 'technology', 'ch can say k in Greek words: technology, chemist.'),
]
ES = {
 'tele_auto': ('Partes tele- y auto-', 'La parte tele- quiere decir "lejos": "telephone" (teléfono), "telescope" (telescopio). La parte auto- quiere decir "por sí mismo": "automatic" (automático), "autograph" (autógrafo).', 'Son iguales en español: teléfono, telescopio, automático, autógrafo.'),
 'photo_micro': ('Partes photo- y micro-', 'La parte photo- quiere decir "luz": "photograph" (fotografía), "photon" (fotón). La parte micro- quiere decir "muy pequeño": "microscope" (microscopio), "microchip".', 'En español foto- se escribe con f: fotografía, fotón. Micro- es igual: microscopio.'),
 'bio_geo': ('Partes bio- y geo-', 'La parte bio- quiere decir "vida": "biology" (biología), "biography" (biografía). La parte geo- quiere decir "tierra": "geology" (geología), "geography" (geografía).', 'Son iguales en español: biología, biografía, geología, geografía.'),
 'graph_meter': ('Partes graph y -meter', 'La parte graph quiere decir "escribir" o "dibujar": "telegraph", "photograph". La parte -meter quiere decir "medir": "thermometer", "speedometer".', 'En español son -grafo, -grafía y -metro: telégrafo, fotografía, termómetro, kilómetro.'),
 'ology': ('El final -ology', 'El final -ology quiere decir "el estudio de": "biology", "ecology".', 'En español es -logía: biología, ecología.'),
 'ph_f': ('ph suena como f', 'En inglés, las letras ph suenan como la f de "foto" y "teléfono": "photo", "graph", "phone".', 'En español ese sonido se escribe con f: foto, gráfico, teléfono.'),
 'strong_beat': ('La parte fuerte cambia de lugar', 'En una palabra larga, la parte que suena más fuerte puede cambiar de lugar: "photograph", "photography". Prueba la palabra de una forma y luego de la otra.', 'Pasa igual en español: fotógrafo, fotografía.'),
 'ch_k': ('ch puede sonar como k', 'En palabras que vienen del griego, las letras ch pueden sonar como la c de "casa": "technology", "chemist".', 'En español se escribe con c o qu: tecnología, químico.'),
}
if __name__ == '__main__':
    A1 = "  // S-447 (Claude, Dec 25): Rift Edge. Latin prefixes. im_not and n_to_m are cards only, no lock.\n"
    rep(R, 'src/data/level1.ts', A1, "  // S-465 (Claude, Dec 26): Null Field. Greek word parts. ology, ph_f, strong_beat and ch_k are cards only, no lock.\n" + ''.join(
        f"  {k}: {{\n    label: '{a}',\n    shortLabel: '{b}',\n    show: '{c}',\n    word: '{w}',\n    ruleAudioId: 'rule.{k}.v1',\n    ruleLine: '{t}',\n  }},\n" for k, a, b, c, w, t in CARDS) + A1)
    A2 = "  // S-447 (Claude, Dec 25): Rift Edge. New lines for the Spanish teacher review.\n"
    rep(R, 'src/data/ellSpanish.ts', A2, "  // S-465 (Claude, Dec 26): Null Field. New lines for the Spanish teacher review.\n" + ''.join(
        f"  {k}: {{\n    labelEs: '{a}',\n    tipEs: '{b}',\n    bridgeEs: '{c}',\n  }},\n" for k, (a, b, c) in ES.items()) + A2)
    print('S-465 applied')
