"""S-415 (Claude, Dec 24): Shifting Sands reading code: -tion and -sion, -ture, -able and -ible, and eight roots. Tiles, eight rule
cards, lock colours, the mic check and its Sound check. Applies to a scratch Studio copy, with or without S-404 and S-406 to S-414.
Usage: python3 s415_patch.py ROOT"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
from rep import rep
import w7l4_list as W
R = sys.argv[1]
real, runes = W.rows()

open(f'{R}/src/data/partWords.ts', 'w', encoding='utf8').write("""// S-415 (Claude, Dec 24): words with a longer ending (-tion, -sion, -ture, -able, -ible) or a root (port, struct, ject, rupt, spect,
// dict, tract, form), from World 7 Level 4. One row per word: its ending or its root, the word it comes from when that is a word
// a student may read in its place (inspect for inspection), and the sound key of every tile.
// Built by Claude (tools/studio-tests/w7l4_list.py in the director's repo). Copy exactly; do not add or change a row.

/** The four locks of Shifting Sands. roots is also the card that says what a root is. */
export const PART_PATTERNS = ['tion_sion', 'ture', 'able', 'roots'];
/** Two roots a card. These are never locks: a root word shows its own card once the roots card has been seen. */
export const ROOT_CARDS = ['port_struct', 'ject_rupt', 'spect_dict', 'tract_form'];

/** How the ending sounds: action, invasion, picture, readable. */
export type PartEnd = 'shun' | 'zhun' | 'cher' | 'able';

export interface PartWord {
  end?: PartEnd;
  root?: string;
  base?: string;
  sounds: string[];
}

export const PART_WORDS: Record<string, PartWord> = {
  // W7-L4 Shifting Sands
""" + W.table(real, runes) + """};

export function partOf(word?: string): PartWord | null {
  return PART_WORDS[String(word || '').toLowerCase()] || null;
}

export function isPartPattern(pattern?: string): boolean {
  const p = String(pattern || '');
  return PART_PATTERNS.includes(p) || ROOT_CARDS.includes(p);
}

/** The card for a word's own root, or undefined. */
export function rootCardOf(word?: string): string | undefined {
  const root = partOf(word)?.root;
  return root ? ROOT_CARDS.find((c) => c.split('_').includes(root)) : undefined;
}
""")

A = 'src/lib/audio.ts'
rep(R, A, "import { isPrefixPattern, prefixOf, prefixTileKey } from '../data/prefixWords'; // S-395\n",
    "import { isPrefixPattern, prefixOf, prefixTileKey } from '../data/prefixWords'; // S-395\nimport { isPartPattern, partOf, PART_PATTERNS, ROOT_CARDS } from '../data/partWords'; // S-415\n")
rep(R, A, "'un', 're', 'pre', 'dis_mis', 'prefix'];", "'un', 're', 'pre', 'dis_mis', 'prefix', ...PART_PATTERNS, ...ROOT_CARDS];")
rep(R, A, "    if (prefixed) return prefixTileKey(prefixed, idx);\n", """    if (prefixed) return prefixTileKey(prefixed, idx);
    // S-415: a longer ending or a root (in | spec | tion, re | port): every tile has its own sound key.
    const part = isPartPattern(pat) ? partOf(tiles.join('')) : null;
    if (part && part.sounds.length === tiles.length) return part.sounds[idx];
""")

rep(R, 'src/components/BattleHUD.tsx', "  dis_mis: LOCK_STYLE_PALETTE[0], // S-395\n", """  dis_mis: LOCK_STYLE_PALETTE[0], // S-395
  tion_sion: LOCK_STYLE_PALETTE[1], // S-415
  ture: LOCK_STYLE_PALETTE[4], // S-415
  able: LOCK_STYLE_PALETTE[2], // S-415
  roots: LOCK_STYLE_PALETTE[0], // S-415
""")

F = 'src/components/RuneForgePanel.tsx'
rep(R, F, "import { isPrefixPattern, PREFIX_CARD } from '../data/prefixWords'; // S-395\n",
    "import { isPrefixPattern, PREFIX_CARD } from '../data/prefixWords'; // S-395\nimport { isPartPattern, rootCardOf } from '../data/partWords'; // S-415\n")
rep(R, F, "  if (isPrefixPattern(pat)) return 'prefix and its base'; // S-395\n",
    "  if (isPrefixPattern(pat)) return 'prefix and its base'; // S-395\n  if (isPartPattern(pat)) return pat === 'roots' ? 'root of the word' : 'ending of the word'; // S-415\n")
rep(R, F, "    const spelling = isEndingPattern(lockPat) ? endingOf(cur.w)?.rule : undefined;\n",
    "    // S-415: a root word shows the card for its own root once the roots card has been seen.\n"
    "    const spelling = isEndingPattern(lockPat) ? endingOf(cur.w)?.rule : lockPat === 'roots' ? rootCardOf(cur.w) : undefined;\n")

S = 'src/lib/speech.ts'
# every place below stays clear of the lines S-404 looks for, so the two can run in either order
rep(R, S, "import { SPEECH_SCORE_CONFIG, WordEntry } from '../data/level1';\n", "import { isPartPattern, partOf, type PartEnd, type PartWord } from '../data/partWords'; // S-415\nimport { decidePartCheck } from './tapCheck'; // S-415\nimport { SPEECH_SCORE_CONFIG, WordEntry } from '../data/level1';\n")
rep(R, S, "|| isEndingPattern(explicit) || isPrefixPattern(explicit)) return Array.from(keys); // S-368, S-395", "|| isEndingPattern(explicit) || isPrefixPattern(explicit) || isPartPattern(explicit)) return Array.from(keys); // S-368, S-395, S-415")
rep(R, S, "function scoreEndingWord(\n", open(f'{HERE}/partscore.ts.txt', encoding='utf8').read() + "\nfunction scoreEndingWord(\n")
rep(R, S, "  // S-368: a word with an ending: its base by the base's own rule, then the ending.\n", """  // S-415: a word with a longer ending or a root (inspection, readable, report).
  if (isPartPattern(explicitKey)) {
    const info = partOf(target);
    const spanish = opts?.spanishL1 ?? getSpanishL1Mode();
    const scored = info ? scorePartWord(w, ph, info, consAvgMin, wordMin, graceActive, Boolean(activeProfile), spanish) : null;
    return scored || scoreMultiPartWord(w, ph, wordMin, consAvgMin, graceActive, Boolean(activeProfile), false, spanish, true);
  }
  // S-368: a word with an ending: its base by the base's own rule, then the ending.
""")
A = "          // S-368: a clear base with no ending heard is a Sound check for everyone, not only with the Spanish voice fit.\n"
rep(R, S, A, """          // S-415: inspection read as "inspect": the base was clear and the ending was not heard, so it is a Sound check.
          const part = isPartPattern(word.pattern) ? partOf(word.w) : null;
          const partMissed = Boolean(part) && scored.outcome === 'miss' && scored.diagnostic.kind === 'ending';
          const partConfirmed = partMissed && chromeMatched && word.kind !== 'rune';
          const partCheck = part && partMissed && !partConfirmed && Array.isArray(options?.taughtPatterns) ? decidePartCheck(word.w, part, chromeHeard) : null;
""" + A)
rep(R, S, "            doubtCheck; // S-406\n", "            doubtCheck || // S-406\n            partCheck; // S-415\n")
rep(R, S, "(scored.alignmentDrop || scored.nasalSchwa || endingConfirmed)", "(scored.alignmentDrop || scored.nasalSchwa || endingConfirmed || partConfirmed)")

rep(R, 'src/lib/tapCheck.ts', "// S-381: from Rune Hall a word can also be read with one of these endings (darker for darkness).\n", """// S-415 (Claude, Dec 24): Shifting Sands. The first part of the word was heard and its ending was not (inspect for inspection). When
// the browser clearly wrote the same word part with another ending (inspector, fraction for fracture), that is a reading miss, so
// there is no Sound check. The partner is the base when the base is a word (inspect). Otherwise it is empty, and the word's own
// three choices show.
const PART_TAILS: Record<string, string> = { shun: '[ts]ion', zhun: 'sion', cher: 'ture', able: '[ai]ble' };
export function decidePartCheck(target: string, info: { end?: string; base?: string }, heard: string[]): TapCheck | null {
  const t = String(target || '').toLowerCase();
  if (!t || !info.end) return null;
  const stem = t.replace(new RegExp(PART_TAILS[info.end] + '$'), '');
  const words = heard.join(' ').toLowerCase().split(/[^a-z]+/).filter(Boolean);
  const other = /(tion|sion|ture|able|ible|ing|ed|or|er|ive|al|ment)$/;
  const long = /(tion|sion|ture|able|ible)$/; // nation for nature: two letters are enough when the other ending is a long one
  if (words.some((x) => x !== t && x !== info.base && x.startsWith(stem) && (stem.length > 2 ? other : long).test(x))) return null;
  return { target, partner: info.base || '', reason: 'ending', expected: t, heard: info.base || '' };
}

// S-381: from Rune Hall a word can also be read with one of these endings (darker for darkness).
""")

L = 'src/data/level1.ts'
CARDS = [
 ('tion_sion', '-tion and -sion', '-tion, -sion', 'ac | tion', 'action', '-tion says shun: action, station. -sion says shun or zhun: tension, invasion.'),
 ('ture', '-ture ending', '-ture', 'pic | ture', 'picture', '-ture says cher: picture, future.'),
 ('able', '-able and -ible', '-able, -ible', 'read | able', 'readable', '-able and -ible mean can be: read, readable. You can see it, so it is visible.'),
 ('roots', 'Roots', 'roots', 're | port', 'report', 'A root is the main part of a word. Find the root, then read the parts round it.'),
 ('port_struct', 'Roots port and struct', 'port, struct', 're | port', 'report', 'port means carry: a report carries news back. struct means build: construct.'),
 ('ject_rupt', 'Roots ject and rupt', 'ject, rupt', 're | ject', 'reject', 'ject means throw: reject, throw back. rupt means break: erupt, break out.'),
 ('spect_dict', 'Roots spect and dict', 'spect, dict', 'in | spect', 'inspect', 'spect means look: inspect, look into. dict means say: predict, say before.'),
 ('tract_form', 'Roots tract and form', 'tract, form', 'sub | tract', 'subtract', 'tract means pull: subtract, pull away. form means shape: inform.'),
]
if __name__ == '__main__':
    rep(R, L, "  // S-395 (Claude, Dec 23): Gilded Crypt. Prefixes, and one card that says what a prefix is (card only, no lock).\n",
        "  // S-415 (Claude, Dec 24): Shifting Sands. Longer endings and roots. The four root pairs are cards only, no lock.\n" + ''.join(
        f"  {k}: {{\n    label: '{a}',\n    shortLabel: '{b}',\n    show: '{c}',\n    word: '{w}',\n    ruleAudioId: 'rule.{k}.v1',\n    ruleLine: '{t}',\n  }},\n" for k, a, b, c, w, t in CARDS)
        + "  // S-395 (Claude, Dec 23): Gilded Crypt. Prefixes, and one card that says what a prefix is (card only, no lock).\n")
    rep(R, 'src/data/ellSpanish.ts', "  // S-395 (Claude, Dec 23): Gilded Crypt. New lines for the Spanish teacher review.\n", """  // S-415 (Claude, Dec 24): Shifting Sands. New lines for the Spanish teacher review.
  tion_sion: {
    labelEs: 'Terminaciones -tion y -sion',
    tipEs: 'La terminación -tion suena "shon", con una vocal muy corta: "action", "station". La terminación -sion suena igual en "tension". En "invasion" suena más suave, como una "sh" con voz.',
    bridgeEs: 'Es como -ción y -sión en español: acción, estación, invasión.',
  },
  ture: {
    labelEs: 'Terminación -ture',
    tipEs: 'La terminación -ture suena "cher": "picture", "future". La e final no suena.',
    bridgeEs: 'Es como -tura en español: cultura, aventura.',
  },
  able: {
    labelEs: 'Terminaciones -able e -ible',
    tipEs: 'Las terminaciones -able e -ible quieren decir "que se puede": "read" (leer), "readable" (que se puede leer). Las dos suenan igual en inglés.',
    bridgeEs: 'Es igual en español: lavable, visible, posible.',
  },
  roots: {
    labelEs: 'Raíces',
    tipEs: 'La raíz es la parte principal de la palabra. Busca la raíz y luego lee las partes que están a los lados.',
    bridgeEs: 'Muchas raíces son iguales en español: importar, exportar, transportar.',
  },
  port_struct: {
    labelEs: 'Raíces port y struct',
    tipEs: 'La raíz port quiere decir "llevar": "report". La raíz struct quiere decir "construir": "construct".',
    bridgeEs: 'En español: portátil, exportar; construir, estructura.',
  },
  ject_rupt: {
    labelEs: 'Raíces ject y rupt',
    tipEs: 'La raíz ject quiere decir "lanzar": "reject". La raíz rupt quiere decir "romper": "erupt".',
    bridgeEs: 'En español: inyectar; interrumpir, erupción.',
  },
  spect_dict: {
    labelEs: 'Raíces spect y dict',
    tipEs: 'La raíz spect quiere decir "mirar": "inspect". La raíz dict quiere decir "decir": "predict".',
    bridgeEs: 'En español: inspeccionar; predecir, dictar.',
  },
  tract_form: {
    labelEs: 'Raíces tract y form',
    tipEs: 'La raíz tract quiere decir "jalar": "subtract". La raíz form quiere decir "dar forma": "inform".',
    bridgeEs: 'En español: extraer, tractor; formar, informar.',
  },
  // S-395 (Claude, Dec 23): Gilded Crypt. New lines for the Spanish teacher review.
""")
    print('S-415 applied')
