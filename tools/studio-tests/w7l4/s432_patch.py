"""S-432 (Claude, Dec 24): the missed tile, three fixes from Mr. Scott's mic testing of S-430.
Usage: python3 -I s432_patch.py STUDIO_COPY [EDITS_OUT_DIR]. Patches the copy in place (base: Studio 80d5231 with S-431); with a second
argument it also writes the .edits.txt files for studio-code/S-432/."""
import os, sys
R = sys.argv[1]
OUT = sys.argv[2] if len(sys.argv) > 2 else None
EDITS = {}

def rep(rel, find, new):
    p = os.path.join(R, rel); s = open(p, encoding='utf-8').read()
    assert s.count(find) == 1, (rel, find[:70], s.count(find))
    open(p, 'w', encoding='utf-8').write(s.replace(find, new)); EDITS.setdefault(rel, []).append((find, new))

PW = 'src/data/partWords.ts'; SP = 'src/lib/speech.ts'; RF = 'src/components/RuneForgePanel.tsx'; AP = 'src/App.tsx'

# ---- speech.ts: a word with one tile before the ending always names that tile; a softer second look for longer words
rep(SP, """  const counts = PART_TILE_SOUNDS[String(word || '').toLowerCase()] || (info.end && info.sounds.length === 2 ? [sounds.length] : null);
  if (!counts || counts.reduce((a, n) => a + n, 0) !== sounds.length) return undefined;
  const isVowel""", """  // S-432: one tile before the ending (ac | tion, frac | ture): the miss can only sit there ("auction", "frocture").
  if (info.end && info.sounds.length === 2) return 0;
  const counts = PART_TILE_SOUNDS[String(word || '').toLowerCase()] || null;
  if (!counts || counts.reduce((a, n) => a + n, 0) !== sounds.length) return undefined;
  const isVowel""")
rep(SP, """  if (tiles.length !== 1) return undefined;
  if (!info.end && tiles[0] === counts.length - 1) return undefined; // the root itself: its card is the right help
  return tiles[0];""", """  // S-432: no sound was plainly missed. A second, softer look: one sound under 60 whose clear first guess (95 or more) is
  // another sound, a weak vowel and the first consonant left out as above.
  if (!tiles.length) {
    at = 0;
    counts.forEach((n, t) => {
      const soft = sounds.slice(at, at + n).some((q, i) => !weak(q) && !(at + i === 0 && !isVowel(q.p)) && (q.score || 0) < 60 && Boolean(topSound(q)) && topSound(q) !== q.p && topScore(q) >= 95);
      if (soft) tiles.push(t);
      at += n;
    });
  }
  if (tiles.length !== 1) return undefined;
  if (!info.end && tiles[0] === counts.length - 1) return undefined; // the root itself: its card is the right help
  return tiles[0];""")

# ---- RuneForgePanel.tsx
# the lit tile goes off when the mic opens again
rep(RF, """    const pat = getWordPattern(cur, level.vowels[0]);
    sound.stopSpeaking();
    sound.duck(2);
    setListening(true);""", """    const pat = getWordPattern(cur, level.vowels[0]);
    sound.stopSpeaking();
    sound.duck(2);
    setCheckTileIdx(null); // S-432: the lit tile is for the try before; a Sound check on this try must not keep it
    setListening(true);""")
# a miss the mic placed before a heard ending is a reading slip, so it does not count toward the mic check
rep(RF, "    if (cur.kind !== 'rune' && res.diagnostic?.kind !== 'consonant') {\n      const nextPatMisses",
        "    // S-432: the mic heard the ending and placed the slip before it, so it hears this voice. That miss is a reading slip and\n"
        "    // does not count toward the mic check.\n"
        "    if (cur.kind !== 'rune' && res.diagnostic?.kind !== 'consonant' && !(isPartPattern(pat) && res.diagnostic?.firstPart)) {\n      const nextPatMisses")

if OUT:
    for rel, edits in EDITS.items():
        n = len(edits)
        t = [f"EDITS FOR {rel}  ({n} edit{'s' if n > 1 else ''})", 'Written and tested by Claude on Studio 80d5231 with S-431. Apply the edits in order. Each one says: find this text',
             '(it appears exactly once), replace it with the new text. Keep the spaces exactly. Do not retype from memory and do not',
             f'reorder. If any FIND text is not in the file, stop and tell Mr. Scott. Applying all {n} edits to the file at that',
             'commit gives exactly the file Claude tested.', '']
        for k, (f, r) in enumerate(edits, 1):
            t += [f'===== EDIT {k} of {n} =====', '----- FIND this exact text (it appears once; keep every space) -----', f, '----- REPLACE it with this exact text -----', r, '----- END EDIT -----', '']
        open(os.path.join(OUT, os.path.basename(rel) + '.edits.txt'), 'w', encoding='utf-8').write('\n'.join(t))
    print('edits written:', {k: len(v) for k, v in EDITS.items()})
