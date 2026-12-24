"""S-431 (Claude, Dec 24): Shifting Sands mic rule, the vowel with r. "expert" for export is refused.
Usage: python3 -I s431_patch.py STUDIO_COPY [EDITS_OUT_DIR]. Patches the copy in place (base: Studio 80d5231); with a second
argument it also writes the .edits.txt files for studio-code/S-431/."""
import os, sys
R = sys.argv[1]
OUT = sys.argv[2] if len(sys.argv) > 2 else None
EDITS = {}

def rep(rel, find, new):
    p = os.path.join(R, rel); s = open(p, encoding='utf-8').read()
    assert s.count(find) == 1, (rel, find[:70], s.count(find))
    open(p, 'w', encoding='utf-8').write(s.replace(find, new)); EDITS.setdefault(rel, []).append((find, new))

PW = 'src/data/partWords.ts'; SP = 'src/lib/speech.ts'; RF = 'src/components/RuneForgePanel.tsx'; AP = 'src/App.tsx'

# ---- partWords.ts: where the vowel with r sits
rep(PW, "\nexport function partOf(word?: string): PartWord | null {", """
// S-431 (Claude, Dec 24): the vowel with r that carries a Shifting Sands word or its root (export, report, perform), as
// [its place among the checker's sounds, how many sounds the word has]. S-425 left these words out. perform has two rows:
// the er of per- too, so "preform" is caught.
export const PART_R_VOWEL: Record<string, [number, number][]> = {
  version: [[1, 5]], departure: [[3, 6]], furniture: [[1, 6]], portable: [[1, 7]], affordable: [[2, 8]], remarkable: [[3, 9]],
  report: [[3, 5]], export: [[4, 6]], inform: [[3, 5]], perform: [[3, 5], [1, 5]],
};

export function partOf(word?: string): PartWord | null {""")

# ---- speech.ts
rep(SP, "import { isPartPattern, partOf, PART_LOUD_VOWEL, PART_TILE_SOUNDS,", "import { isPartPattern, partOf, PART_LOUD_VOWEL, PART_R_VOWEL, PART_TILE_SOUNDS,")
rep(SP, "\nfunction scorePartWord(\n", """
/**
 * S-431 (Claude, Dec 24): the vowel with r of a Shifting Sands word read as another sound (expert for export, infirm for
 * inform, preform for perform). A slip: the checker's first guess there, at 95 or more, is a sound of another family
 * (or, ar, and er with uh are the three families), while the word's own sound scored under 85. sure (a miss): it scored
 * under 30. Otherwise it is a doubt: a Sound check. In 80 right robot voice readings of these words and 15 of
 * Mr. Scott's real voice r vowels, none scored under 85 with another family as the first guess.
 */
const R_VOWEL_FAMILY: Record<string, string> = { 'ɔɹ': 'or', 'ɑɹ': 'ar', 'ɝ': 'er', 'ɚ': 'er', 'ə': 'er', 'ɹ': 'er' };
const R_VOWEL_GUESS = 95;
const R_VOWEL_DOUBT = 85;
const R_VOWEL_MISS = 30;
export function rVowelSlip(word: string, ph: HeardSound[]): { want: string; heard: string; lost: boolean; at: number } | null {
  let found: { want: string; heard: string; lost: boolean; at: number } | null = null;
  for (const [at, len] of PART_R_VOWEL[String(word || '').toLowerCase()] || []) {
    const q = ph[at];
    if (ph.length !== len || !q || !R_VOWEL_FAMILY[q.p]) continue; // the checker split the word another way
    const top = topSound(q);
    if (!top || top === q.p || R_VOWEL_FAMILY[top] === R_VOWEL_FAMILY[q.p] || topScore(q) < R_VOWEL_GUESS || (q.score || 0) >= R_VOWEL_DOUBT) continue;
    const slip = { want: q.p, heard: top, lost: (q.score || 0) < R_VOWEL_MISS, at };
    if (slip.lost) return slip;
    found = found || slip;
  }
  return found;
}

function scorePartWord(
""")
rep(SP, "  const loud = loudVowelSlip(target, ph, spanishL1);\n", "  const loud = loudVowelSlip(target, ph, spanishL1) || rVowelSlip(target, ph); // S-431: or its vowel with r\n")

if OUT:
    for rel, edits in EDITS.items():
        n = len(edits)
        t = [f"EDITS FOR {rel}  ({n} edit{'s' if n > 1 else ''})", 'Written and tested by Claude on Studio 80d5231. Apply the edits in order. Each one says: find this text',
             '(it appears exactly once), replace it with the new text. Keep the spaces exactly. Do not retype from memory and do not',
             f'reorder. If any FIND text is not in the file, stop and tell Mr. Scott. Applying all {n} edits to the file at that',
             'commit gives exactly the file Claude tested.', '']
        for k, (f, r) in enumerate(edits, 1):
            t += [f'===== EDIT {k} of {n} =====', '----- FIND this exact text (it appears once; keep every space) -----', f, '----- REPLACE it with this exact text -----', r, '----- END EDIT -----', '']
        open(os.path.join(OUT, os.path.basename(rel) + '.edits.txt'), 'w', encoding='utf-8').write('\n'.join(t))
    print('edits written:', {k: len(v) for k, v in EDITS.items()})
