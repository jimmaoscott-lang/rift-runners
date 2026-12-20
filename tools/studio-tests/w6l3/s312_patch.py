"""S-312 (Claude, Dec 20): Cloud Deck reading code. Applies to a scratch Studio copy at db307c4.
Usage: python3 -I s312_patch.py ROOT"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rep import rep
R = sys.argv[1]

# audio.ts: two new syllable patterns.
rep(R, 'src/lib/audio.ts', """// a part that ends in y says long e (py).
export const SYLLABLE_PATTERNS = ['compound', 'vccv', 'open', 'flex', 'y_e'];""",
"""// a part that ends in y says long e (py).
// S-312 (Claude, Dec 20): Cloud Deck adds consonant-le (can | dle, ta | ble) and three middle consonants (hun | dred).
// The le part plays its own syl: clip (syl:dle says "dul"); an open first part says its long vowel (ta).
export const SYLLABLE_PATTERNS = ['compound', 'vccv', 'open', 'flex', 'y_e', 'cle', 'vcccv'];""")

# speech.ts: two-part keys, the le split, a final schwa stays relaxed.
S = 'src/lib/speech.ts'
rep(R, S, """export const TWO_SYLLABLE_KEYS = ['compound', 'vccv', 'open', 'flex', 'y_e'];
/** S-302: two-part keys where a final vowel must be heard (World 5 and Skyport Docks words keep their rule). */
export const VOWEL_END_KEYS = ['open', 'flex', 'y_e'];""",
"""// S-312 (Claude, Dec 20): consonant-le (candle) and three middle consonants (hundred) are two-part words too. An le
// word is split in front of the consonant before its final l (can | dle, ta | ble), so "can" alone is a miss and a
// plain "candl" passes. A word that ends in a relaxed vowel (extra) keeps the relaxed-vowel rule.
export const TWO_SYLLABLE_KEYS = ['compound', 'vccv', 'open', 'flex', 'y_e', 'cle', 'vcccv'];
/** S-302: two-part keys where a final vowel must be heard (World 5 and Skyport Docks words keep their rule). */
export const VOWEL_END_KEYS = ['open', 'flex', 'y_e', 'vcccv'];
/** S-312: two-part keys split in front of the consonant before a final l (candle, table). */
export const LE_END_KEYS = ['cle'];""")
rep(R, S, """  usedProfile: boolean,
  vowelEndHeard = false
): { outcome: 'match' | 'miss'; note: string; diagnostic: SpeechDiagnostic } {""",
"""  usedProfile: boolean,
  vowelEndHeard = false,
  leEnd = false
): { outcome: 'match' | 'miss'; note: string; diagnostic: SpeechDiagnostic } {""")
rep(R, S, """  let part1 = 100;
  let part2 = 100;
  if (vi.length >= 2) {
    const between = vi[1] - vi[0] - 1;
    const split = vi[0] + 1 + Math.floor(between / 2);
    const cons""",
"""  let part1 = 100;
  let part2 = 100;
  // S-312: an le word splits in front of the consonant before the final l (k æ n | d ə l), whether or not a vowel
  // is heard before the l.
  let leSplit = -1;
  if (leEnd && ph.length >= 3 && ph[ph.length - 1].p === 'l') {
    let j = ph.length - 2;
    if (VOWELS.includes(ph[j].p)) j -= 1;
    if (j >= 1 && !VOWELS.includes(ph[j].p)) leSplit = j;
  }
  if (vi.length >= 2 || leSplit > 0) {
    const between = vi.length >= 2 ? vi[1] - vi[0] - 1 : 0;
    const split = leSplit > 0 ? leSplit : vi[0] + 1 + Math.floor(between / 2);
    const cons""")
rep(R, S, """    const endVowel = vowelEndHeard && tail && VOWELS.includes(tail.p) && ph.length - 1 >= split ? tail : null;""",
"""    // S-312: a final relaxed vowel (the a in extra) is not judged on its own, as in every two-part word.
    const endVowel = vowelEndHeard && tail && VOWELS.includes(tail.p) && tail.p !== 'ə' && ph.length - 1 >= split ? tail : null;""")
rep(R, S, """    if (endVowel) part2 = Math.min(part2, Math.round(endVowel.score || 0));
  }""", """    if (endVowel) part2 = Math.min(part2, Math.round(endVowel.score || 0));
    // S-312: the le part counts only as well as its final l is heard, so "lit" for little is a miss (the t is in both).
    if (leSplit > 0) part2 = Math.min(part2, Math.round(tail.score || 0));
  }""")
rep(R, S, """    return scoreTwoSyllableWord(w, ph, wordMin, consAvgMin, graceActive, Boolean(activeProfile), VOWEL_END_KEYS.includes(explicitKey));""",
"""    return scoreTwoSyllableWord(w, ph, wordMin, consAvgMin, graceActive, Boolean(activeProfile), VOWEL_END_KEYS.includes(explicitKey), LE_END_KEYS.includes(explicitKey));""")

# level1.ts: two rule cards.
rep(R, 'src/data/level1.ts', """    ruleAudioId: 'rule.y_e.v1',
    ruleLine: 'At the end of a longer word, y says long e, like in happy.',
  },
""", """    ruleAudioId: 'rule.y_e.v1',
    ruleLine: 'At the end of a longer word, y says long e, like in happy.',
  },
  // S-312 (Claude, Dec 20): Cloud Deck. Count back three letters for a consonant-le word; keep a blend whole.
  cle: {
    label: 'Consonant-le',
    shortLabel: 'c + le',
    show: 'can | dle',
    word: 'candle',
    ruleAudioId: 'rule.cle.v1',
    ruleLine: 'A consonant and le at the end? Count back three letters and split there. If the first part ends in a vowel, the vowel is long: ta, ble, table. If it ends in a consonant, the vowel is short: can, dle, candle.',
  },
  vcccv: {
    label: 'Three consonants in the middle',
    shortLabel: 'vcccv',
    show: 'hun | dred',
    word: 'hundred',
    ruleAudioId: 'rule.vcccv.v1',
    ruleLine: 'Three consonants in the middle? Two of them stay together. Split so they stay in one part: hun, dred, hundred.',
  },
""")

# BattleHUD.tsx: lock colors.
rep(R, 'src/components/BattleHUD.tsx', """  y_e: LOCK_STYLE_PALETTE[1], // S-302
};""", """  y_e: LOCK_STYLE_PALETTE[1], // S-302
  cle: LOCK_STYLE_PALETTE[2], // S-312
  vcccv: LOCK_STYLE_PALETTE[0], // S-312
};""")

# ellSpanish.ts: Spanish tips (draft lines for the Spanish teacher review).
rep(R, 'src/data/ellSpanish.ts', """    bridgeEs: 'Es el sonido de la "i" en "sí". No digas "ai" al final de "happy".',
  },
""", """    bridgeEs: 'Es el sonido de la "i" en "sí". No digas "ai" al final de "happy".',
  },
  // S-312 (Claude, Dec 20): consonant-le and three middle consonants. New lines for the Spanish teacher review.
  cle: {
    labelEs: 'Consonante + le',
    tipEs: 'Si la palabra termina en consonante + "le", cuenta tres letras desde el final y separa ahí: "can" y "dle", "ta" y "ble". Si la primera parte termina en vocal, la vocal dice su nombre: "table".',
    bridgeEs: 'En español no hay palabras que terminen así. La parte "dle" suena casi como "dul", sin "e" al final: no digas "dleh".',
  },
  vcccv: {
    labelEs: 'Tres consonantes en el medio',
    tipEs: 'Si hay tres consonantes en el medio, dos de ellas van juntas. Separa para que queden en la misma parte: "hun" y "dred", "hundred".',
    bridgeEs: 'Grupos como "dr", "tr" y "pl" también existen en español (dragón, tren, plato). No los separes.',
  },
""")
print('S-312 applied')
