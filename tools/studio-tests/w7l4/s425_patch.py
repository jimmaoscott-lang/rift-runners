"""S-425 (Claude, Dec 24): Shifting Sands. The loud vowel of a word is never treated as a weak vowel. When the checker's clear
first guess there is another vowel (constriction for construction, destruct for distract), a low score is a miss and a
middling score is a Sound check. Usage: python3 -I s425_patch.py STUDIO_COPY [EDITS_OUT_DIR]. Patches the copy in place
(base: Studio b196000, with S-430); with a second argument it also writes the .edits.txt files for studio-code/S-425/."""
import os, sys
TABLE = '''  action: [0, 5], station: [2, 6], motion: [1, 5], direction: [2, 7], protection: [4, 9], inspection: [4, 9],
  construction: [6, 11], prediction: [4, 9], eruption: [1, 6], information: [5, 9], tension: [1, 6], expansion: [4, 9],
  extension: [4, 9], invasion: [3, 7], explosion: [5, 9], picture: [1, 5], future: [2, 5], nature: [1, 4], capture: [1, 5],
  mixture: [1, 6], creature: [2, 5], adventure: [3, 7], structure: [3, 7], texture: [1, 6], fracture: [2, 6], culture: [1, 5],
  feature: [1, 4], lecture: [1, 5], moisture: [1, 5], readable: [1, 7], washable: [1, 7], enjoyable: [3, 8], fixable: [1, 8],
  predictable: [4, 11], dependable: [3, 10], reasonable: [1, 9], visible: [1, 7], possible: [1, 7], invisible: [3, 9],
  flexible: [2, 9], sensible: [1, 8], incredible: [4, 10], export: [0, 6], construct: [6, 9], instruct: [5, 8], reject: [3, 6],
  inject: [3, 6], erupt: [1, 4], interrupt: [5, 8], inspect: [4, 7], respect: [4, 7], predict: [4, 7], contradict: [7, 10],
  subtract: [5, 8], distract: [5, 8],'''
R = sys.argv[1]
OUT = sys.argv[2] if len(sys.argv) > 2 else None
EDITS = {}

def rep(rel, find, new):
    p = os.path.join(R, rel); s = open(p, encoding='utf-8').read()
    assert s.count(find) == 1, (rel, find[:70], s.count(find))
    open(p, 'w', encoding='utf-8').write(s.replace(find, new)); EDITS.setdefault(rel, []).append((find, new))

PW = 'src/data/partWords.ts'; SP = 'src/lib/speech.ts'

rep(PW, "\nexport function partOf(word?: string): PartWord | null {", """
// S-425 (Claude, Dec 24): the loud vowel of each Shifting Sands word: [which of the checker's sounds it is, counted from 0,
// how many sounds the word has]. Words whose loud vowel is a vowel with r (report, portable, version) are left out.
export const PART_LOUD_VOWEL: Record<string, [number, number]> = {
TABLE
};

export function partOf(word?: string): PartWord | null {""".replace('TABLE', TABLE))

rep(SP, "import { isPartPattern, partOf, PART_TILE_SOUNDS, type PartEnd, type PartWord } from '../data/partWords'; // S-415, S-430",
        "import { isPartPattern, partOf, PART_LOUD_VOWEL, PART_TILE_SOUNDS, type PartEnd, type PartWord } from '../data/partWords'; // S-415, S-430, S-425")

rep(SP, """function scorePartWord(
  target: string,""", """/**
 * S-425 (Claude, Dec 24): the loud vowel of a Shifting Sands word read as another vowel (constriction for construction, destruct
 * for distract). The older rules let it go: after the first beat they take a short first guess (ih, uh, eh) for a weak vowel,
 * and the loud vowel is never weak. A slip is: the checker's first guess there is another vowel, not a near one, at 95 or more,
 * while the word's own vowel scored under 85. sure (a miss): it scored under 50. Otherwise it is a doubt: a Sound check.
 * In 210 right robot voice readings the loud vowel never scored under 74 with another vowel as the first guess.
 */
const LOUD_VOWEL_GUESS = 95;
const LOUD_VOWEL_DOUBT = 85;
const LOUD_VOWEL_MISS = 50;
export function loudVowelSlip(word: string, ph: HeardSound[], spanishL1: boolean): { want: string; heard: string; lost: boolean; at: number } | null {
  const spot = PART_LOUD_VOWEL[String(word || '').toLowerCase()];
  if (!spot || ph.length !== spot[1]) return null; // not listed, or the checker split the word another way
  const q = ph[spot[0]];
  const top = topSound(q);
  if (!q || !VOWELS.includes(q.p) || !top || top === q.p || !VOWELS.includes(top) || topScore(q) < LOUD_VOWEL_GUESS) return null;
  const near = [...(LONG_NEAR_VOWEL[q.p] || []), ...(spanishL1 ? LONG_NEAR_VOWEL_ES[q.p] || [] : [])];
  if (near.includes(top) || (q.score || 0) >= LOUD_VOWEL_DOUBT) return null;
  return { want: q.p, heard: top, lost: (q.score || 0) < LOUD_VOWEL_MISS, at: spot[0] };
}

function scorePartWord(
  target: string,""")

rep(SP, """  if (lost?.lost) return miss('consonant', { expected: plainSwapSound(lost.want), heard: plainSwapSound(lost.heard), ...first }, `, lost ${lost.want}${firstTag}`);
""", """  if (lost?.lost) return miss('consonant', { expected: plainSwapSound(lost.want), heard: plainSwapSound(lost.heard), ...first }, `, lost ${lost.want}${firstTag}`);
  // S-425: the loud vowel read as another vowel. A sure slip is a miss; the Forge points at its tile when the tile is known.
  const loud = loudVowelSlip(target, ph, spanishL1);
  if (loud?.lost) {
    const counts = PART_TILE_SOUNDS[String(target || '').toLowerCase()] || (info.end && info.sounds.length === 2 ? [sounds.length] : null);
    let loudTile: number | undefined;
    if (counts && counts.reduce((a, n) => a + n, 0) === sounds.length) {
      let at = 0;
      counts.forEach((n, t) => { if (loud.at >= at && loud.at < at + n) loudTile = t; at += n; });
      if (!info.end && loudTile === counts.length - 1) loudTile = undefined; // the root itself: its card is the right help
    }
    const part: Partial<SpeechDiagnostic> = ending ? (ending.heard && !ending.wrong ? { firstPart: loudTile === undefined ? {} : { tile: loudTile } } : {}) : loudTile === undefined ? {} : { firstPart: { tile: loudTile } };
    return miss('vowel_swap', { expected: plainSwapSound(loud.want), heard: plainSwapSound(loud.heard), ...part }, `, loud vowel ${loud.want} heard as ${loud.heard}${part.firstPart ? `, miss before the ${ending ? 'ending' : 'root'}${loudTile === undefined ? '' : `, tile ${loudTile + 1}`}` : ''}`);
  }
""")

rep(SP, """  const doubt = lost || clearSoundDoubt(sounds, spanishL1); // S-406's doubt: the word passes, and the Forge asks one Sound check
  return {
    ...base,""", """  const doubt = lost || loud || clearSoundDoubt(sounds, spanishL1); // S-406's doubt: the word passes, and the Forge asks one Sound check (S-425: the loud vowel too)
  return {
    ...base,""")

if OUT:
    for rel, edits in EDITS.items():
        n = len(edits)
        t = [f"EDITS FOR {rel}  ({n} edit{'s' if n > 1 else ''})", 'Written and tested by Claude on Studio commit b196000. Apply the edits in order. Each one says: find this text',
             '(it appears exactly once), replace it with the new text. Keep the spaces exactly. Do not retype from memory and do not',
             f'reorder. If any FIND text is not in the file, stop and tell Mr. Scott. Applying all {n} edits to the file at that',
             'commit gives exactly the file Claude tested.', '']
        for k, (f, r) in enumerate(edits, 1):
            t += [f'===== EDIT {k} of {n} =====', '----- FIND this exact text (it appears once; keep every space) -----', f, '----- REPLACE it with this exact text -----', r, '----- END EDIT -----', '']
        open(os.path.join(OUT, os.path.basename(rel) + '.edits.txt'), 'w', encoding='utf-8').write('\n'.join(t))
    print('edits written:', {k: len(v) for k, v in EDITS.items()})
