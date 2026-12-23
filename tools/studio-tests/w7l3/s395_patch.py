"""S-395 (Claude, Dec 23): Gilded Crypt reading code: prefixes un-, re-, pre-, dis- and mis-. Tiles, five rule cards, lock colours,
and the mic check World 6 long words use (every part must be heard). The prefix Sound check is S-404.
Applies to a scratch Studio copy at ea4c66b. Usage: python3 s395_patch.py ROOT"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
from rep import rep
import w7l3_list as W
R = sys.argv[1]
real, runes = W.rows()

open(f'{R}/src/data/prefixWords.ts', 'w', encoding='utf8').write("""// S-395 (Claude, Dec 23): words with a prefix (un-, re-, pre-, dis-, mis-), from World 7 Level 3. One row per word: its prefix and
// its base. A word whose base is one tile (un | lock) plays the prefix, then the base word. A longer base is split into its beats
// (un | ex | pect | ed); parts then lists the sound key of every tile.
// Built by Claude (tools/studio-tests/w7l3_list.py in the director's repo). Copy exactly; do not add or change a row.

/** The four prefix locks. dis- and mis- share one. */
export const PREFIX_PATTERNS = ['un', 're', 'pre', 'dis_mis'];
/** The rule card that says what a prefix is. It is never a lock; the Forge shows it once, before the first prefix card. */
export const PREFIX_CARD = 'prefix';

export type Prefix = 'un' | 're' | 'pre' | 'dis' | 'mis';

export interface PrefixWord {
  prefix: Prefix;
  base: string;
  parts?: string[];
}

export const PREFIX_WORDS: Record<string, PrefixWord> = {
  // W7-L3 Gilded Crypt
""" + W.table(real, runes) + """};

export function prefixOf(word?: string): PrefixWord | null {
  return PREFIX_WORDS[String(word || '').toLowerCase()] || null;
}

export function isPrefixPattern(pattern?: string): boolean {
  const p = String(pattern || '');
  return PREFIX_PATTERNS.includes(p) || p === PREFIX_CARD;
}

/** The sound key a tile of a prefix word plays: syl:un, then base:lock or the beat's own key. */
export function prefixTileKey(info: PrefixWord, idx: number): string {
  return info.parts?.[idx] || (idx === 0 ? `syl:${info.prefix}` : `base:${info.base}`);
}
""")

A = 'src/lib/audio.ts'
rep(R, A, "import { endingOf, endingSoundKey, isEndingPattern } from '../data/endingWords';\n",
    "import { endingOf, endingSoundKey, isEndingPattern } from '../data/endingWords';\nimport { isPrefixPattern, prefixOf, prefixTileKey } from '../data/prefixWords'; // S-395\n")
rep(R, A, "'drop_e_er', 'y_to_i']; // S-381: Rune Hall (dark | ness)", "'drop_e_er', 'y_to_i', 'un', 're', 'pre', 'dis_mis', 'prefix']; // S-381: Rune Hall (dark | ness). S-395: Gilded Crypt (un | lock)")
rep(R, A, "    // S-326: a part said the way it sounds in the word (an | i | mal plays syl:i_soft).\n", """    // S-395: prefix | base, or prefix | the beats of a longer base.
    const prefixed = isPrefixPattern(pat) ? prefixOf(tiles.join('')) : null;
    if (prefixed) return prefixTileKey(prefixed, idx);
    // S-326: a part said the way it sounds in the word (an | i | mal plays syl:i_soft).
""")

rep(R, 'src/components/BattleHUD.tsx', "  ness_ment: LOCK_STYLE_PALETTE[0], // S-381\n", """  ness_ment: LOCK_STYLE_PALETTE[0], // S-381
  un: LOCK_STYLE_PALETTE[1], // S-395
  re: LOCK_STYLE_PALETTE[4], // S-395
  pre: LOCK_STYLE_PALETTE[2], // S-395
  dis_mis: LOCK_STYLE_PALETTE[0], // S-395
""")

F = 'src/components/RuneForgePanel.tsx'
rep(R, F, "import { endingOf, isEndingPattern } from '../data/endingWords'; // S-368\n",
    "import { endingOf, isEndingPattern } from '../data/endingWords'; // S-368\nimport { isPrefixPattern, PREFIX_CARD } from '../data/prefixWords'; // S-395\n")
rep(R, F, "  if (isEndingPattern(pat)) return 'base word and its ending'; // S-368\n",
    "  if (isEndingPattern(pat)) return 'base word and its ending'; // S-368\n  if (isPrefixPattern(pat)) return 'prefix and its base'; // S-395\n")
rep(R, F, "    const p: PatternKey = spelling && ruleSeenRef.current[lockPat] ? spelling : lockPat;\n",
    "    // S-395: a prefix word shows the card that says what a prefix is once, before its own card.\n"
    "    const firstPrefix = isPrefixPattern(lockPat) && !ruleSeenRef.current[PREFIX_CARD];\n"
    "    const p: PatternKey = firstPrefix ? PREFIX_CARD : spelling && ruleSeenRef.current[lockPat] ? spelling : lockPat;\n")

S = 'src/lib/speech.ts'
rep(R, S, "BEAT_ENDINGS } from '../data/endingWords'; // S-368\n", "BEAT_ENDINGS } from '../data/endingWords'; // S-368\nimport { isPrefixPattern } from '../data/prefixWords'; // S-395\n")
rep(R, S, "|| isEndingPattern(explicit)) return Array.from(keys); // S-368", "|| isEndingPattern(explicit) || isPrefixPattern(explicit)) return Array.from(keys); // S-368, S-395")
rep(R, S, """  splitVowelHeard = false,
  spanishL1 = false
): { outcome: 'match' | 'miss'; note: string; diagnostic: SpeechDiagnostic } {
  const acc = Math.round(w.accuracy || 0);
  const vi = ph.map((q, i) => (VOWELS.includes(q.p) ? i : -1)).filter((i) => i >= 0);
""", """  splitVowelHeard = false,
  spanishL1 = false,
  rVowels = false // S-395: a vowel with its r in one sound (clear, fair) makes a beat too. Prefix words only.
): { outcome: 'match' | 'miss'; note: string; diagnostic: SpeechDiagnostic } {
  const acc = Math.round(w.accuracy || 0);
  const isBeat = (p: string) => VOWELS.includes(p) || (rVowels && p.length > 1 && p.endsWith('ɹ'));
  const vi = ph.map((q, i) => (isBeat(q.p) ? i : -1)).filter((i) => i >= 0);
""")
rep(R, S, """    const seg = ph.slice(bounds[k], bounds[k + 1]);
    const cons = seg.filter((q) => !VOWELS.includes(q.p));
    let score = Math.round(cons.length ? avg(cons) : avg(seg));
    // Two vowels that split:""", """    const seg = ph.slice(bounds[k], bounds[k + 1]);
    const cons = seg.filter((q) => !isBeat(q.p));
    let score = Math.round(cons.length ? avg(cons) : avg(seg));
    // Two vowels that split:""")
rep(R, S, "  if (parts.length > 1 && tail && VOWELS.includes(tail.p) && tail.p !== 'ə') {\n    parts[parts.length - 1] = Math.min(parts[parts.length - 1], Math.round(tail.score || 0));\n  }\n  const missing",
    "  if (parts.length > 1 && tail && isBeat(tail.p) && tail.p !== 'ə') {\n    parts[parts.length - 1] = Math.min(parts[parts.length - 1], Math.round(tail.score || 0));\n  }\n  const missing")
rep(R, S, "  // S-326: long words and two vowels that split are checked part by part.\n  if (MULTI_PART_KEYS.includes(explicitKey)) {",
    "  // S-326: long words and two vowels that split are checked part by part. S-395: a word with a prefix too.\n  if (MULTI_PART_KEYS.includes(explicitKey) || isPrefixPattern(explicitKey)) {")
rep(R, S, "Boolean(activeProfile), splitVowel, opts?.spanishL1 ?? getSpanishL1Mode());", "Boolean(activeProfile), splitVowel, opts?.spanishL1 ?? getSpanishL1Mode(), isPrefixPattern(explicitKey));")

L = 'src/data/level1.ts'
CARDS = [
 ('prefix', 'What a prefix is', 'prefix', 'pre | fix', 'prefix', 'A prefix is a word part that goes first. Read the prefix, read the base, then put them together.'),
 ('un', 'un- prefix', 'un-', 'un | lock', 'unlock', 'The prefix un- means not, or the other way: fair, unfair. Lock, unlock.'),
 ('re', 're- prefix', 're-', 're | start', 'restart', 'The prefix re- means again or back: start, restart. Turn, return.'),
 ('pre', 'pre- prefix', 'pre-', 'pre | paid', 'prepaid', 'The prefix pre- means before: paid, prepaid. In some words the base is not a word you know: prevent.'),
 ('dis_mis', 'dis- and mis- prefixes', 'dis-, mis-', 'dis | agree', 'disagree', 'The prefix dis- means not or apart: agree, disagree. The prefix mis- means wrong: spell, misspell.'),
]
if __name__ == '__main__':
    rep(R, L, "  // S-381 (Claude, Dec 23): Rune Hall. Endings that build longer words, and three spelling cards (cards only, no lock).\n",
        "  // S-395 (Claude, Dec 23): Gilded Crypt. Prefixes, and one card that says what a prefix is (card only, no lock).\n" + ''.join(
        f"  {k}: {{\n    label: '{a}',\n    shortLabel: '{b}',\n    show: '{c}',\n    word: '{w}',\n    ruleAudioId: 'rule.{k}.v1',\n    ruleLine: '{t}',\n  }},\n" for k, a, b, c, w, t in CARDS)
        + "  // S-381 (Claude, Dec 23): Rune Hall. Endings that build longer words, and three spelling cards (cards only, no lock).\n")
    rep(R, 'src/data/ellSpanish.ts', "  // S-381 (Claude, Dec 23): Rune Hall. New lines for the Spanish teacher review.\n", """  // S-395 (Claude, Dec 23): Gilded Crypt. New lines for the Spanish teacher review.
  prefix: {
    labelEs: 'Qué es un prefijo',
    tipEs: 'Un prefijo es una parte de la palabra que va primero. Lee el prefijo, lee la palabra base y luego júntalos.',
    bridgeEs: 'El español también tiene prefijos: hacer, rehacer; aparecer, desaparecer.',
  },
  un: {
    labelEs: 'Prefijo un-',
    tipEs: 'El prefijo un- quiere decir "no" o "lo contrario": "fair" (justo), "unfair" (injusto); "lock", "unlock".',
    bridgeEs: 'Es como in- o des- en español: infeliz, desbloquear.',
  },
  re: {
    labelEs: 'Prefijo re-',
    tipEs: 'El prefijo re- quiere decir "otra vez" o "de vuelta": "start", "restart"; "turn", "return". Suena "ri".',
    bridgeEs: 'Es igual en español: rehacer, reconstruir.',
  },
  pre: {
    labelEs: 'Prefijo pre-',
    tipEs: 'El prefijo pre- quiere decir "antes": "paid" (pagado), "prepaid" (pagado antes). Suena "pri". A veces la base no es una palabra que conoces: "prevent".',
    bridgeEs: 'Es igual en español: prevenir, prehistórico.',
  },
  dis_mis: {
    labelEs: 'Prefijos dis- y mis-',
    tipEs: 'El prefijo dis- quiere decir "no" o "separar": "agree", "disagree". El prefijo mis- quiere decir "mal": "spell", "misspell".',
    bridgeEs: 'La dis- es como des-: desaparecer. La mis- es como mal-: malentender.',
  },
  // S-381 (Claude, Dec 23): Rune Hall. New lines for the Spanish teacher review.
""")
    print('S-395 applied')
