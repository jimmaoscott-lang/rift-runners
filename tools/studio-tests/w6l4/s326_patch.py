"""S-326 (Claude, Dec 20): Storm Gantry reading code. Applies to a scratch Studio copy at 8e2a4af.
Usage: python3 -I s326_patch.py ROOT"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rep import rep
R = sys.argv[1]

# audio.ts: two new syllable patterns, and the parts said the way they sound in the word.
A = 'src/lib/audio.ts'
rep(R, A, """export const SYLLABLE_PATTERNS = ['compound', 'vccv', 'open', 'flex', 'y_e', 'cle', 'vcccv'];""",
"""// S-326 (Claude, Dec 20): Storm Gantry adds long words of three or four parts (fan | tas | tic, hel | i | cop | ter) and
// two vowels that split (li | on). Each part plays its own syl: clip, read as spelled, with the parts in
// PART_SOUNDS said the way they sound in the word: a vowel alone in the middle is soft and quick (the i in animal),
// and i before a vowel says ee (the di in radio).
export const SYLLABLE_PATTERNS = ['compound', 'vccv', 'open', 'flex', 'y_e', 'cle', 'vcccv', 'multi3', 'v_v'];
/** S-326: patterns with a split mark before every part after the first. */
export const MULTI_PART_PATTERNS = ['multi3', 'v_v'];
export function isMultiPartPattern(pattern?: string): boolean {
  return MULTI_PART_PATTERNS.includes(String(pattern || ''));
}
/** S-326: for a long word, the part (by tile index) that plays a clip said as in the word. Key syl:<value>. */
export const PART_SOUNDS: Record<string, Record<number, string>> = {
  animal: { 1: 'i_soft' },
  capital: { 1: 'i_soft' },
  family: { 1: 'i_soft' },
  president: { 1: 'i_soft' },
  navigate: { 1: 'i_soft' },
  helicopter: { 1: 'i_soft' },
  enemy: { 1: 'e_soft' },
  benefit: { 1: 'e_soft' },
  document: { 1: 'u_soft' },
  violin: { 1: 'o_soft' },
  pioneer: { 1: 'o_soft' },
  telescope: { 1: 'e_soft' },
  idea: { 2: 'a_soft' },
  radio: { 1: 'di_ee' },
  studio: { 1: 'di_ee' },
  audio: { 1: 'di_ee' },
};""")
rep(R, A, """  // S-287: a syllable tile plays the whole syllable.
  if (isSyllablePattern(pat)) {
    return `${pat === 'compound' ? 'part' : 'syl'}:${rawTile}`;""",
"""  // S-287: a syllable tile plays the whole syllable.
  if (isSyllablePattern(pat)) {
    // S-326: a part said the way it sounds in the word (an | i | mal plays syl:i_soft).
    const said = isMultiPartPattern(pat) ? PART_SOUNDS[tiles.join('').toLowerCase()]?.[idx] : undefined;
    if (said) return `syl:${said}`;
    return `${pat === 'compound' ? 'part' : 'syl'}:${rawTile}`;""")

# RuneForgePanel.tsx and SoundRuleModal.tsx: a split mark before every part of a long word.
F = 'src/components/RuneForgePanel.tsx'
rep(R, F, "import { isSilentETile, isSyllablePattern, sound, tileSoundKey } from '../lib/audio';",
    "import { isMultiPartPattern, isSilentETile, isSyllablePattern, sound, tileSoundKey } from '../lib/audio';")
rep(R, F, """                    {syllableTiles && idx === (cur.targetTileIdx ?? 1) && (""",
"""                    {/* S-326: a long word (fan | tas | tic) has a split mark before every part after the first. */}
                    {syllableTiles && (idx === (cur.targetTileIdx ?? 1) || (idx > 0 && isMultiPartPattern(curPat))) && (""")
M = 'src/components/SoundRuleModal.tsx'
rep(R, M, "import { isSilentETile, isSyllablePattern, sound, tileSoundKey } from '../lib/audio';",
    "import { isMultiPartPattern, isSilentETile, isSyllablePattern, sound, tileSoundKey } from '../lib/audio';")
rep(R, M, """                {syllableCard && idx === highlightIdx && (""",
"""                {/* S-326: a split mark before every part of a long word. */}
                {syllableCard && (idx === highlightIdx || (idx > 0 && isMultiPartPattern(String(pattern)))) && (""")

# speech.ts: words of three or more parts, and two vowels that split.
S = 'src/lib/speech.ts'
rep(R, S, """  if (TWO_SYLLABLE_KEYS.includes(explicit)) return Array.from(keys);""",
"""  if (TWO_SYLLABLE_KEYS.includes(explicit) || MULTI_PART_KEYS.includes(explicit)) return Array.from(keys);""")
rep(R, S, """function ipaToPlainSound(ipa?: string | null): string | undefined {""",
"""// S-326 (Claude, Dec 20): Storm Gantry. A long word (fantastic, helicopter) and a word with two vowels that split
// (lion) are checked part by part, the S-287 way extended to any number of parts. The phonemes are split between
// each pair of vowels next to each other in the word (half the consonants between them go to each side). Every
// part must be heard: a part's score is its consonants' average, or its vowel's score when it has no consonant (the
// o in radio). A word that ends in a vowel that is not a relaxed vowel needs that vowel heard (S-302). The word
// score must pass. Relaxed vowels inside a part are not judged, so a natural "animal" passes and "fantas" misses.
// Two vowels that split (v_v): the second vowel of the pair must be heard, so "line" misses for lion and "quite"
// for quiet. fuel, cruel, duel and poem are often said in one beat, which is a correct reading, so for those four
// the second vowel is not judged on its own.
export const MULTI_PART_KEYS = ['multi3', 'v_v'];
/** S-326: v_v words where a one-beat reading is correct (fyool, pome). */
export const ONE_BEAT_OK_WORDS = ['fuel', 'cruel', 'duel', 'poem'];

export function scoreMultiPartWord(
  w: { accuracy?: number },
  ph: Array<{ p: string; score: number }>,
  wordMin: number,
  consAvgMin: number,
  graceActive: boolean,
  usedProfile: boolean,
  splitVowelHeard = false
): { outcome: 'match' | 'miss'; note: string; diagnostic: SpeechDiagnostic } {
  const acc = Math.round(w.accuracy || 0);
  const vi = ph.map((q, i) => (VOWELS.includes(q.p) ? i : -1)).filter((i) => i >= 0);
  const tag = usedProfile ? ' [adapted]' : graceActive ? ' [grace]' : '';
  const avg = (xs: Array<{ score: number }>) => (xs.length ? xs.reduce((a, q) => a + (q.score || 0), 0) / xs.length : 100);
  const cuts: number[] = [];
  for (let k = 0; k + 1 < vi.length; k++) cuts.push(vi[k] + 1 + Math.floor((vi[k + 1] - vi[k] - 1) / 2));
  const bounds = [0, ...cuts, ph.length];
  const parts: number[] = [];
  for (let k = 0; k + 1 < bounds.length; k++) {
    const seg = ph.slice(bounds[k], bounds[k + 1]);
    const cons = seg.filter((q) => !VOWELS.includes(q.p));
    let score = Math.round(cons.length ? avg(cons) : avg(seg));
    // Two vowels that split: the part that starts with the second vowel needs that vowel heard.
    if (splitVowelHeard && k > 0 && vi[k] === vi[k - 1] + 1 && bounds[k] === vi[k]) {
      score = Math.min(score, Math.round(ph[vi[k]].score || 0));
    }
    parts.push(score);
  }
  const tail = ph[ph.length - 1];
  if (parts.length > 1 && tail && VOWELS.includes(tail.p) && tail.p !== 'ə') {
    parts[parts.length - 1] = Math.min(parts[parts.length - 1], Math.round(tail.score || 0));
  }
  const missing = parts.findIndex((p) => p < consAvgMin);
  const pass = acc >= wordMin && missing < 0;
  const partMissing = !pass && missing > 0 && parts.slice(0, missing).every((p) => p >= consAvgMin);
  return {
    outcome: pass ? 'match' : 'miss',
    note: `${parts.length} parts ${parts.join('/')} word ${acc}${partMissing ? ` (part ${missing + 1} missing)` : ''}${tag}`,
    diagnostic: {
      kind: pass ? 'pass' : 'unclear',
      score: acc,
      usedGrace: graceActive,
      usedProfile,
      observed: { wordScore: acc },
    },
  };
}

function ipaToPlainSound(ipa?: string | null): string | undefined {""")
rep(R, S, """  // S-287: compound and VC/CV words are checked as whole words in two parts.
  if (TWO_SYLLABLE_KEYS.includes(explicitKey)) {""",
"""  // S-326: long words and two vowels that split are checked part by part.
  if (MULTI_PART_KEYS.includes(explicitKey)) {
    const splitVowel = explicitKey === 'v_v' && !ONE_BEAT_OK_WORDS.includes(String(target || '').toLowerCase());
    return scoreMultiPartWord(w, ph, wordMin, consAvgMin, graceActive, Boolean(activeProfile), splitVowel);
  }
  // S-287: compound and VC/CV words are checked as whole words in two parts.
  if (TWO_SYLLABLE_KEYS.includes(explicitKey)) {""")

# level1.ts: two rule cards.
rep(R, 'src/data/level1.ts', """    ruleLine: 'Three consonants in the middle? Two of them stay together. Split so they stay in one part: hun, dred, hundred.',
  },
""", """    ruleLine: 'Three consonants in the middle? Two of them stay together. Split so they stay in one part: hun, dred, hundred.',
  },
  // S-326 (Claude, Dec 20): Storm Gantry. A long word is more parts read the same way; two vowels that split.
  multi3: {
    label: 'Long words',
    shortLabel: 'long word',
    show: 'fan | tas | tic',
    word: 'fantastic',
    ruleAudioId: 'rule.multi3.v1',
    ruleLine: 'A long word? Find the vowels. Split the word into parts with the rules you know. Read each part, then put them together: fan, tas, tic, fantastic. A vowel alone in the middle can be soft and quick: an, i, mal, animal.',
  },
  v_v: {
    label: 'Two vowels that split',
    shortLabel: 'v | v',
    show: 'li | on',
    word: 'lion',
    ruleAudioId: 'rule.v_v.v1',
    ruleLine: 'Two vowels side by side that are not a team? Split between them. The first vowel is long: li, on, lion. In a long word, i before a vowel can say ee: ra, di, o, radio.',
  },
""")

# BattleHUD.tsx: lock colors.
rep(R, 'src/components/BattleHUD.tsx', """  vcccv: LOCK_STYLE_PALETTE[0], // S-312
};""", """  vcccv: LOCK_STYLE_PALETTE[0], // S-312
  multi3: LOCK_STYLE_PALETTE[2], // S-326
  v_v: LOCK_STYLE_PALETTE[1], // S-326
};""")

# ellSpanish.ts: Spanish tips (draft lines for the Spanish teacher review).
rep(R, 'src/data/ellSpanish.ts', """    bridgeEs: 'Grupos como "dr", "tr" y "pl" también existen en español (dragón, tren, plato). No los separes.',
  },
""", """    bridgeEs: 'Grupos como "dr", "tr" y "pl" también existen en español (dragón, tren, plato). No los separes.',
  },
  // S-326 (Claude, Dec 20): long words and two vowels that split. New lines for the Spanish teacher review.
  multi3: {
    labelEs: 'Palabras largas',
    tipEs: 'Una palabra larga tiene más partes. Busca las vocales, separa la palabra en partes, lee cada parte y júntalas: "fan", "tas", "tic", "fantastic".',
    bridgeEs: 'Como en español, cada parte tiene una vocal. Pero en inglés una parte suena fuerte y las otras suaves y rápidas: "AN-i-mal", no "a-ni-MAL".',
  },
  v_v: {
    labelEs: 'Dos vocales que se separan',
    tipEs: 'Si dos vocales juntas no forman un equipo, sepáralas. La primera vocal dice su nombre: "li" y "on", "lion".',
    bridgeEs: 'En español "radio" e "idea" se dicen casi igual. En inglés "io" se separa: "ra-di-o", y la "i" suena como la "i" en español.',
  },
""")
print('S-326 applied')
