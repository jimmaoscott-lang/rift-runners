"""S-447 (Claude, Dec 25): Rift Edge reading code: con- and com-, in- and im-, ex- and sub-, inter- and trans-. Tiles, six rule cards,
lock colours, the mic check and its Sound check. Applies to Studio 02faa1d. Usage: python3 s447_patch.py ROOT"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
from rep import rep
import w8l1_list as W
R = sys.argv[1]
real, runes = W.rows()
loud, rv = W.vowel_places()
wrapped = lambda items: ''.join('  ' + ', '.join(items[i:i + 6]) + ',\n' for i in range(0, len(items), 6))

open(f'{R}/src/data/latinWords.ts', 'w', encoding='utf8').write("""// S-447 (Claude, Dec 25): words with a Latin prefix (con-, com-, in-, im-, ex-, sub-, inter-, trans-), from World 8 Level 1. One row
// per word: its prefix, the word that is left when the prefix comes off (only when that is a word a student may read in its place:
// port for import), and the sound key of every tile. The prefix is always the first tile; inter- is one tile.
// Built by Claude (tools/studio-tests/w8l1_list.py in the director's repo). Copy exactly; do not add or change a row.

/** The four locks of Rift Edge, two prefixes each. */
export const LATIN_PATTERNS = ['con_com', 'in_im', 'ex_sub', 'inter_trans'];
/** Cards that are never locks: in- and im- that mean not, and the n that turns to m. */
export const LATIN_CARDS = ['im_not', 'n_to_m'];

export type LatinPrefix = 'con' | 'com' | 'in' | 'im' | 'ex' | 'sub' | 'inter' | 'trans';

export interface LatinWord {
  prefix: LatinPrefix;
  base?: string;
  /** One sound belongs to the prefix and the base (connect, command, commit, transaction, transit). */
  shared?: boolean;
  sounds: string[];
}

export const LATIN_WORDS: Record<string, LatinWord> = {
  // W8-L1 Rift Edge
""" + W.table(real, runes) + """};

/** in- and im- mean not in these words. */
export const LATIN_NOT_WORDS = [""" + ', '.join("'%s'" % w for w in W.NOT) + """];

// The loud vowel of the base, as [its place among the checker's sounds, how many sounds the word has]. The mic uses it the way
// Shifting Sands does (S-425, S-431): a clear other vowel there is a miss or a Sound check.
export const LATIN_LOUD_VOWEL: Record<string, [number, number]> = {
""" + wrapped(loud) + """};
export const LATIN_R_VOWEL: Record<string, [number, number][]> = {
""" + wrapped(rv) + """};

export function latinOf(word?: string): LatinWord | null {
  return LATIN_WORDS[String(word || '').toLowerCase()] || null;
}

export function isLatinPattern(pattern?: string): boolean {
  const p = String(pattern || '');
  return LATIN_PATTERNS.includes(p) || LATIN_CARDS.includes(p);
}

/** The second card of a word: im- that means not (impossible), or the n that turned to m (import, combine). */
export function latinCardOf(word?: string): string | undefined {
  const w = String(word || '').toLowerCase();
  if (LATIN_NOT_WORDS.includes(w)) return 'im_not';
  const p = latinOf(w)?.prefix;
  return p === 'com' || p === 'im' ? 'n_to_m' : undefined;
}
""")

A = 'src/lib/audio.ts'
rep(R, A, "import { isPartPattern, partOf, PART_PATTERNS, ROOT_CARDS } from '../data/partWords'; // S-415\n",
    "import { isPartPattern, partOf, PART_PATTERNS, ROOT_CARDS } from '../data/partWords'; // S-415\nimport { isLatinPattern, latinOf, LATIN_PATTERNS, LATIN_CARDS } from '../data/latinWords'; // S-447\n")
rep(R, A, "...PART_PATTERNS, ...ROOT_CARDS];", "...PART_PATTERNS, ...ROOT_CARDS, ...LATIN_PATTERNS, ...LATIN_CARDS];")
rep(R, A, "    if (part && part.sounds.length === tiles.length) return part.sounds[idx];\n", """    if (part && part.sounds.length === tiles.length) return part.sounds[idx];
    // S-447: a Latin prefix and its base (trans | port, sub | ma | rine): every tile has its own sound key.
    const latin = isLatinPattern(pat) ? latinOf(tiles.join('')) : null;
    if (latin && latin.sounds.length === tiles.length) return latin.sounds[idx];
""")
rep(R, 'src/components/BattleHUD.tsx', "  roots: LOCK_STYLE_PALETTE[0], // S-415\n", """  roots: LOCK_STYLE_PALETTE[0], // S-415
  con_com: LOCK_STYLE_PALETTE[1], // S-447
  in_im: LOCK_STYLE_PALETTE[4], // S-447
  ex_sub: LOCK_STYLE_PALETTE[2], // S-447
  inter_trans: LOCK_STYLE_PALETTE[0], // S-447
""")
F = 'src/components/RuneForgePanel.tsx'
rep(R, F, "import { isPartPattern, partOf, rootCardOf } from '../data/partWords'; // S-415, S-430\n",
    "import { isPartPattern, partOf, rootCardOf } from '../data/partWords'; // S-415, S-430\nimport { isLatinPattern, latinCardOf } from '../data/latinWords'; // S-447\n")
rep(R, F, "  if (isPrefixPattern(pat)) return 'prefix and its base'; // S-395\n", "  if (isPrefixPattern(pat) || isLatinPattern(pat)) return 'prefix and its base'; // S-395, S-447\n")
rep(R, F, "lockPat === 'roots' ? rootCardOf(cur.w) : undefined;", "lockPat === 'roots' ? rootCardOf(cur.w) : isLatinPattern(lockPat) ? latinCardOf(cur.w) : undefined; // S-447: im- that means not, n to m")

S = 'src/lib/speech.ts'
rep(R, S, "import { decidePartCheck } from './tapCheck'; // S-415\n", "import { decidePartCheck, decideLatinCheck } from './tapCheck'; // S-415, S-447\nimport { isLatinPattern, latinOf, LATIN_LOUD_VOWEL, LATIN_R_VOWEL, type LatinPrefix, type LatinWord } from '../data/latinWords'; // S-447\n")
rep(R, S, "|| isPartPattern(explicit)) return Array.from(keys); // S-368, S-395, S-415", "|| isPartPattern(explicit) || isLatinPattern(explicit)) return Array.from(keys); // S-368, S-395, S-415, S-447")
rep(R, S, "  const spot = PART_LOUD_VOWEL[String(word || '').toLowerCase()];\n", "  const key = String(word || '').toLowerCase();\n  const spot = PART_LOUD_VOWEL[key] || LATIN_LOUD_VOWEL[key]; // S-447\n")
rep(R, S, "of PART_R_VOWEL[String(word || '').toLowerCase()] || []) {", "of PART_R_VOWEL[String(word || '').toLowerCase()] || LATIN_R_VOWEL[String(word || '').toLowerCase()] || []) {")
rep(R, S, "function scoreEndingWord(\n", open(f'{HERE}/latinscore.ts.txt', encoding='utf8').read() + "\nfunction scoreEndingWord(\n")
rep(R, S, "  // S-368: a word with an ending: its base by the base's own rule, then the ending.\n", """  // S-447: a word with a Latin prefix (import, submarine, interrupt).
  if (isLatinPattern(explicitKey)) {
    const info = latinOf(target);
    const spanish = opts?.spanishL1 ?? getSpanishL1Mode();
    const scored = info ? scoreLatinWord(target, w, ph, info, consAvgMin, wordMin, graceActive, Boolean(activeProfile), spanish) : null;
    return scored || scoreMultiPartWord(w, ph, wordMin, consAvgMin, graceActive, Boolean(activeProfile), false, spanish, true);
  }
  // S-368: a word with an ending: its base by the base's own rule, then the ending.
""")
rep(R, S, "          const partCheck = part && partMissed", """          // S-447: import read as "port": the base was clear and the prefix was not heard, so it is a Sound check.
          const latin = isLatinPattern(word.pattern) ? latinOf(word.w) : null;
          const latinMissed = Boolean(latin) && scored.outcome === 'miss' && scored.diagnostic.kind === 'ending';
          const latinConfirmed = latinMissed && chromeMatched && word.kind !== 'rune';
          const latinCheck = latin && latinMissed && !latinConfirmed && Array.isArray(options?.taughtPatterns) ? decideLatinCheck(word.w, latin, chromeHeard) : null;
          const partCheck = part && partMissed""")
rep(R, S, "            partCheck; // S-415\n", "            partCheck || // S-415\n            latinCheck; // S-447\n")
rep(R, S, "endingConfirmed || partConfirmed)", "endingConfirmed || partConfirmed || latinConfirmed)")
rep(R, 'src/lib/tapCheck.ts', "// S-381: from Rune Hall a word can also be read with one of these endings (darker for darkness).\n", """// S-447 (Claude, Dec 25): Rift Edge. The base was heard and the prefix was not (port for import). When the browser clearly wrote the
// same base with another prefix (export), that is a reading miss, so there is no Sound check. The partner is the base when it is a
// word (port). Otherwise it is empty, and the word's own three choices show.
const LATIN_LIST = ['con', 'com', 'in', 'im', 'ex', 'sub', 'inter', 'trans', 'un', 're', 'pre', 'dis', 'mis', 'de', 'e', 'pro', 'per'];
export function decideLatinCheck(target: string, info: { prefix: string; base?: string }, heard: string[]): TapCheck | null {
  const t = String(target || '').toLowerCase();
  if (!t) return null;
  const rest = t.slice(info.prefix.length);
  const others = LATIN_LIST.map((p) => p + rest).filter((x) => x !== t && x !== info.base);
  const words = heard.join(' ').toLowerCase().split(/[^a-z]+/).filter(Boolean);
  if (words.some((x) => others.includes(x))) return null;
  return { target, partner: info.base || '', reason: 'ending', expected: t, heard: info.base || '' };
}

// S-381: from Rune Hall a word can also be read with one of these endings (darker for darkness).
""")

L = 'src/data/level1.ts'
CARDS = [
 ('con_com', 'con- and com-', 'con-, com-', 'con | nect', 'connect', 'con- and com- mean together: connect, combine. In some words the meaning is hard to see.'),
 ('in_im', 'in- and im-', 'in-, im-', 'in | hale', 'inhale', 'in- and im- can mean in: inhale, import.'),
 ('im_not', 'in- and im- for not', 'in-, im- not', 'in | ac | tive', 'inactive', 'in- and im- can mean not: inactive, impossible.'),
 ('n_to_m', 'n turns to m', 'n to m', 'com | bine', 'combine', 'Before p, b or m, the n turns to m: import, combine.'),
 ('ex_sub', 'ex- and sub-', 'ex-, sub-', 'ex | port', 'export', 'ex- means out: exhale, export. sub- means under: submarine, subway.'),
 ('inter_trans', 'inter- and trans-', 'inter-, trans-', 'trans | port', 'transport', 'inter- means between: intersect, interrupt. trans- means across: transport, transfer.'),
]
ES = {
 'con_com': ('Prefijos con- y com-', 'Los prefijos con- y com- quieren decir "juntos": "connect" (conectar), "combine" (combinar). La primera vocal suena muy corta en muchas palabras. En algunas palabras el significado no se ve claro.', 'Son iguales en español: conectar, combinar, completo.'),
 'in_im': ('Prefijos in- e im-', 'Los prefijos in- e im- pueden querer decir "adentro": "inhale" (inhalar), "import" (importar).', 'Son iguales en español: inhalar, importar, incluir.'),
 'im_not': ('in- e im- que quieren decir "no"', 'Los prefijos in- e im- también pueden querer decir "no": "inactive" (inactivo), "impossible" (imposible).', 'Es igual en español: inactivo, imposible, invisible.'),
 'n_to_m': ('La n cambia a m', 'Antes de p, b o m, la n del prefijo cambia a m: "import", "combine".', 'En español pasa lo mismo antes de p y b: importar, combinar.'),
 'ex_sub': ('Prefijos ex- y sub-', 'El prefijo ex- quiere decir "afuera": "exhale", "export". El prefijo sub- quiere decir "debajo": "submarine", "subway".', 'Son iguales en español: exhalar, exportar, submarino.'),
 'inter_trans': ('Prefijos inter- y trans-', 'El prefijo inter- quiere decir "entre": "intersect", "interrupt". El prefijo trans- quiere decir "a través" o "al otro lado": "transport", "transfer".', 'Son iguales en español: interrumpir, transportar, transferir.'),
}
if __name__ == '__main__':
    A1 = "  // S-415 (Claude, Dec 24): Shifting Sands. Longer endings and roots. The four root pairs are cards only, no lock.\n"
    rep(R, L, A1, "  // S-447 (Claude, Dec 25): Rift Edge. Latin prefixes. im_not and n_to_m are cards only, no lock.\n" + ''.join(
        f"  {k}: {{\n    label: '{a}',\n    shortLabel: '{b}',\n    show: '{c}',\n    word: '{w}',\n    ruleAudioId: 'rule.{k}.v1',\n    ruleLine: '{t}',\n  }},\n" for k, a, b, c, w, t in CARDS) + A1)
    A2 = "  // S-415 (Claude, Dec 24): Shifting Sands. New lines for the Spanish teacher review.\n"
    rep(R, 'src/data/ellSpanish.ts', A2, "  // S-447 (Claude, Dec 25): Rift Edge. New lines for the Spanish teacher review.\n" + ''.join(
        f"  {k}: {{\n    labelEs: '{a}',\n    tipEs: '{b}',\n    bridgeEs: '{c}',\n  }},\n" for k, (a, b, c) in ES.items()) + A2)
    print('S-447 applied')
