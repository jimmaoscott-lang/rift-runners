"""S-430 (Claude, Dec 24): Shifting Sands. A mic miss that sits before a heard ending (espansion for expansion) no longer
opens the ending's card. The Forge says the ending was right and lights the tile that was missed.
Usage: python3 -I s430_patch.py STUDIO_COPY [EDITS_OUT_DIR]. Patches the copy in place (base: Studio 45606ff); with a second
argument it also writes the .edits.txt files for studio-code/S-430/."""
import os, sys
R = sys.argv[1]
OUT = sys.argv[2] if len(sys.argv) > 2 else None
EDITS = {}

def rep(rel, find, new):
    p = os.path.join(R, rel); s = open(p, encoding='utf-8').read()
    assert s.count(find) == 1, (rel, find[:70], s.count(find))
    open(p, 'w', encoding='utf-8').write(s.replace(find, new)); EDITS.setdefault(rel, []).append((find, new))

PW = 'src/data/partWords.ts'; SP = 'src/lib/speech.ts'; RF = 'src/components/RuneForgePanel.tsx'

# ---- partWords.ts: how many sounds each tile before the ending holds
rep(PW, "\nexport function partOf(word?: string): PartWord | null {", """
// S-430 (Claude, Dec 24): how many of the checker's sounds each tile holds, for the tiles before the ending (a root word: every
// tile). Only words with two or more such tiles are listed; the mic uses it to say which tile a miss sits in. direction, eruption
// and erupt are left out: the checker hears their first vowel and the r as one sound across two tiles.
export const PART_TILE_SOUNDS: Record<string, number[]> = {
  protection: [3, 3], inspection: [2, 4], construction: [3, 5], information: [2, 2, 2], expansion: [3, 3], extension: [3, 3],
  invasion: [2, 2], explosion: [3, 3], adventure: [2, 3], departure: [2, 2], furniture: [2, 2], enjoyable: [2, 2],
  predictable: [3, 4], affordable: [1, 3], remarkable: [2, 3], dependable: [2, 4], reasonable: [2, 3], invisible: [2, 3],
  incredible: [2, 4], report: [2, 3], export: [3, 3], construct: [3, 6], instruct: [2, 6], reject: [2, 4], inject: [2, 4],
  interrupt: [2, 2, 4], inspect: [2, 5], respect: [2, 5], predict: [3, 4], contradict: [3, 3, 4], subtract: [3, 5],
  distract: [3, 5], inform: [2, 3], perform: [2, 3],
};

export function partOf(word?: string): PartWord | null {""")

# ---- speech.ts
rep(SP, "import { isPartPattern, partOf, type PartEnd, type PartWord } from '../data/partWords'; // S-415",
        "import { isPartPattern, partOf, PART_TILE_SOUNDS, type PartEnd, type PartWord } from '../data/partWords'; // S-415, S-430")
rep(SP, "  doubt?: { expected: string; heard: string }; // S-406: the word passed, but one sound may be another: the Forge asks a Sound check\n",
        "  doubt?: { expected: string; heard: string }; // S-406: the word passed, but one sound may be another: the Forge asks a Sound check\n"
        "  // S-430: a Shifting Sands miss that sits before an ending that was heard (or before a root that was heard). tile: which\n"
        "  // tile, when the mic is sure. The Forge then leaves the ending's card closed and points at the tile.\n"
        "  firstPart?: { tile?: number };\n")
rep(SP, "\nfunction scorePartWord(\n", """
/**
 * S-430 (Claude, Dec 24): which tile a Shifting Sands miss sits in. sounds: the checker's sounds before the ending (a root
 * word: all of them). A sound is missed when it scored under 40 and the checker's first guess is another sound, or under 15.
 * A weak vowel (uh, er) is counted only when no vowel was heard there at all: a full vowel there is a right reading. The word's first consonant is counted only
 * when another sound of its tile is missed too: the checker often mishears the very first sound.
 * Answers a tile only when every missed sound sits in one tile, and for a root word only when that tile is not the root.
 * undefined: the mic cannot say (the checker split the word another way, or more than one tile is weak).
 */
export function missedPartTile(word: string, info: PartWord, sounds: HeardSound[]): number | undefined {
  const counts = PART_TILE_SOUNDS[String(word || '').toLowerCase()] || (info.end && info.sounds.length === 2 ? [sounds.length] : null);
  if (!counts || counts.reduce((a, n) => a + n, 0) !== sounds.length) return undefined;
  const isVowel = (p: string) => VOWELS.includes(p) || /.ɹ$/.test(p);
  const weak = (q: HeardSound) => ['ə', 'ɚ'].includes(q.p) && (isVowel(topSound(q)) || (q.score || 0) >= 15);
  const missed = (q: HeardSound) => !weak(q) && ((q.score || 0) < 15 || ((q.score || 0) < 40 && Boolean(topSound(q)) && topSound(q) !== q.p));
  const tiles: number[] = [];
  let at = 0;
  counts.forEach((n, t) => {
    const bad = sounds.slice(at, at + n).map((q, i) => (missed(q) ? at + i : -1)).filter((i) => i >= 0);
    if (bad.length && !(bad.length === 1 && bad[0] === 0 && !isVowel(sounds[0].p))) tiles.push(t);
    at += n;
  });
  if (tiles.length !== 1) return undefined;
  if (!info.end && tiles[0] === counts.length - 1) return undefined; // the root itself: its card is the right help
  return tiles[0];
}

function scorePartWord(
""")
rep(SP, """  const miss = (kind: SpeechDiagnostic['kind'], more: Partial<SpeechDiagnostic> = {}, tag = '') => ({ outcome: 'miss' as const, note: note + tag, diagnostic: { ...base.diagnostic, kind, score: acc, ...more } });
  if (base.outcome !== 'match') return { ...base, note };
  const lost = lostPartSound(sounds);
  if (lost?.lost) return miss('consonant', { expected: plainSwapSound(lost.want), heard: plainSwapSound(lost.heard) }, `, lost ${lost.want}`);
""", """  const miss = (kind: SpeechDiagnostic['kind'], more: Partial<SpeechDiagnostic> = {}, tag = '') => ({ outcome: 'miss' as const, note: note + tag, diagnostic: { ...base.diagnostic, kind, score: acc, ...more } });
  // S-430: the ending was heard, so the miss sits before it (espansion for expansion). A root word: only when the tile is known.
  const tile = missedPartTile(target, info, sounds);
  const first: Partial<SpeechDiagnostic> = (ending ? ending.heard && !ending.wrong : tile !== undefined) ? { firstPart: tile === undefined ? {} : { tile } } : {};
  const firstTag = first.firstPart ? `, miss before the ${ending ? 'ending' : 'root'}${tile === undefined ? '' : `, tile ${tile + 1}`}` : '';
  if (base.outcome !== 'match') return { ...base, note: note + firstTag, diagnostic: { ...base.diagnostic, ...first } };
  const lost = lostPartSound(sounds);
  if (lost?.lost) return miss('consonant', { expected: plainSwapSound(lost.want), heard: plainSwapSound(lost.heard), ...first }, `, lost ${lost.want}${firstTag}`);
""")
rep(SP, """function scorePartWord(
  w: { accuracy?: number },
  ph: HeardSound[],
  info: PartWord,
""", """function scorePartWord(
  target: string,
  w: { accuracy?: number },
  ph: HeardSound[],
  info: PartWord,
""")
rep(SP, "const scored = info ? scorePartWord(w, ph, info, consAvgMin, wordMin, graceActive, Boolean(activeProfile), spanish) : null;",
        "const scored = info ? scorePartWord(target, w, ph, info, consAvgMin, wordMin, graceActive, Boolean(activeProfile), spanish) : null; // S-430: target")

# ---- RuneForgePanel.tsx
rep(RF, "import { isPartPattern, rootCardOf } from '../data/partWords'; // S-415",
        "import { isPartPattern, partOf, rootCardOf } from '../data/partWords'; // S-415, S-430")
rep(RF, "\nfunction shuffle<T>(arr: T[]): T[] {", """
// S-430: a Shifting Sands mic miss that sits before a heard ending or root. The card stays closed; this line shows.
export function firstPartLine(word: string, tileKnown: boolean): string {
  const got = partOf(word)?.end ? 'ending' : 'root';
  return `You got the ${got}. Check ${tileKnown ? 'this part' : 'the first part'}, then read the word again.`;
}

function shuffle<T>(arr: T[]): T[] {""")
rep(RF, "  const [blendTileIdx, setBlendTileIdx] = useState<number | null>(null);\n",
        "  const [blendTileIdx, setBlendTileIdx] = useState<number | null>(null);\n"
        "  const [checkTileIdx, setCheckTileIdx] = useState<number | null>(null); // S-430: the tile the mic missed\n")
rep(RF, "    setShowMeaning(false);\n    setBlendTileIdx(null);\n    shownAtRef.current = performance.now();",
        "    setShowMeaning(false);\n    setBlendTileIdx(null);\n    setCheckTileIdx(null); // S-430\n    shownAtRef.current = performance.now();")
rep(RF, """    if (nextTries === 1) {
      setShowTiles(true);
      setFeedback(`Let's check the ${hintSoundPhrase(cur, pat)}, then read it again.`);
      openRuleForCurrent(false);
    } else {
      setRevealed(true);
      setShowTiles(true);
      const correctIdx = choices.indexOf(cur.w);
      if (correctIdx >= 0) setSelectedIdx(correctIdx);
      setFeedback(
        tapOnlyMode ? 'Listen to the word, then tap Forge.' : 'Listen to the word, then say it or tap Forge.'
      );""", """    // S-430: the ending (or the root) was heard and the miss sits before it. Its card would teach what the student just did
    // right, so the card stays closed: the line says so, and the missed tile lights up and plays its sound.
    const firstPart = isPartPattern(pat) && cur.kind !== 'rune' ? res.diagnostic?.firstPart : undefined;
    if (nextTries === 1 && firstPart) {
      const tileArr = cur.tiles || [];
      const t = typeof firstPart.tile === 'number' && firstPart.tile >= 0 && firstPart.tile < tileArr.length ? firstPart.tile : null;
      setShowTiles(true);
      setCheckTileIdx(t);
      setFeedback(firstPartLine(cur.w, t !== null));
      if (t !== null) {
        void sound.speakPhoneme(tileSoundKey(tileArr, t, { pattern: String(pat), vowelSound: cur.vowelSound, targetTileIdx: cur.targetTileIdx }));
      }
    } else if (nextTries === 1) {
      setShowTiles(true);
      setFeedback(`Let's check the ${hintSoundPhrase(cur, pat)}, then read it again.`);
      openRuleForCurrent(false);
    } else {
      setCheckTileIdx(null); // S-430
      setRevealed(true);
      setShowTiles(true);
      const correctIdx = choices.indexOf(cur.w);
      if (correctIdx >= 0) setSelectedIdx(correctIdx);
      setFeedback(
        tapOnlyMode ? 'Listen to the word, then tap Forge.' : 'Listen to the word, then say it or tap Forge.'
      );""")
rep(RF, "                  const isBlendingNow = blendTileIdx === idx;\n",
        "                  const isBlendingNow = blendTileIdx === idx;\n"
        "                  const isCheckTile = checkTileIdx === idx; // S-430: the tile the mic missed\n")
rep(RF, """                    <button
                      type="button"
                      onClick={() =>
                        sound.speakPhoneme(
                          tileSoundKey(tileArr, idx, {""", """                    <button
                      type="button"
                      data-check-tile={isCheckTile ? 'true' : undefined}
                      onClick={() =>
                        sound.speakPhoneme(
                          tileSoundKey(tileArr, idx, {""")
rep(RF, """                          : isSilentE
                          ? 'border-dashed border-amber-400/75 bg-amber-500/10 text-amber-200/80'
                          : isTarget""", """                          : isCheckTile
                          ? 'border-amber-400 bg-amber-500/20 text-amber-200 shadow-[0_0_12px_rgba(251,191,36,0.55)]'
                          : isSilentE
                          ? 'border-dashed border-amber-400/75 bg-amber-500/10 text-amber-200/80'
                          : isTarget""")

if OUT:
    for rel, edits in EDITS.items():
        n = len(edits)
        t = [f"EDITS FOR {rel}  ({n} edit{'s' if n > 1 else ''})", 'Written and tested by Claude on Studio commit 45606ff. Apply the edits in order. Each one says: find this text',
             '(it appears exactly once), replace it with the new text. Keep the spaces exactly. Do not retype from memory and do not',
             f'reorder. If any FIND text is not in the file, stop and tell Mr. Scott. Applying all {n} edits to the file at that',
             'commit gives exactly the file Claude tested.', '']
        for k, (f, r) in enumerate(edits, 1):
            t += [f'===== EDIT {k} of {n} =====', '----- FIND this exact text (it appears once; keep every space) -----', f, '----- REPLACE it with this exact text -----', r, '----- END EDIT -----', '']
        open(os.path.join(OUT, os.path.basename(rel) + '.edits.txt'), 'w', encoding='utf-8').write('\n'.join(t))
    print('edits written:', {k: len(v) for k, v in EDITS.items()})
