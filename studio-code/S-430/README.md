# S-430: a mic miss before the ending points at the missed tile

Written and tested by Claude (Dec 24, 2026) on a scratch copy of the Studio. Base: Studio 45606ff (S-415 to S-423 must be built).

## Why
Mr. Scott read "espansion" for expansion. The mic was right to refuse it, but the Forge opened the -tion and -sion card, and he had read that ending correctly. The mic already scores the ending apart from the rest of the word, so it knows where the miss was.

## What it adds
- `partWords.ts`: `PART_TILE_SOUNDS`, how many of the checker's sounds each tile before the ending holds, for the 34 words with two or more such tiles.
- `speech.ts`: `missedPartTile` and a new mark on a miss, `firstPart`. It is set when the ending was heard and the miss sits before it, and it carries the tile when the mic is sure. A root word (export, inject) gets the mark only when the tile is known and is not the root.
- `RuneForgePanel.tsx`: on a first spoken miss with that mark, the rule card stays closed. The line reads "You got the ending. Check this part, then read the word again." and the missed tile lights up and plays its sound. With no sure tile the line reads "Check the first part" and no tile lights. A root word says "You got the root."
- Pass and miss do not change for any reply. A wrong ending, an ending not heard, the Sound check, tap mode, the second miss, made-up words and every older level work as before.

## When the mic names a tile
- A sound counts as missed when it scored under 40 and the checker's first guess was another sound, or when it scored under 15.
- A weak vowel (uh, er) counts only when no vowel was heard there. The word's first consonant counts only when another sound of its tile is missed too.
- Every missed sound must sit in one tile. If the checker split the word another way, or two tiles are weak, no tile is named.
- direction, eruption and erupt never name a tile: the checker hears their first vowel and the r as one sound across two tiles.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `partWords.ts.edits.txt` | src/data/partWords.ts, 1 block |
| `speech.ts.edits.txt` | src/lib/speech.ts, 6 blocks |
| `RuneForgePanel.tsx.edits.txt` | src/components/RuneForgePanel.tsx, 8 blocks |

Do not copy `S-430.patch` or `s430.test.mts`.

The lit tile uses the amber colours the Forge already has, with a soft glow. The look is AI Studio's to adjust. Keep the `data-check-tile` mark on the button: Claude's test reads it.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files (`tools/studio-tests/w7l4/s430_patch.py`, `apply_edits_check.py`).
- `s430.test.mts`: 7 of 7. On 8,020 saved robot voice answers in four modes, pass, miss, the kind of miss and the Sound check are the same as before on every line. Older words keep the same note. Mr. Scott's 517 real voice lines: 0 different.
- New robot voice run, 52 readings in 5 voices, 260 clips, about 14 cents (`tools/robot-voice-test/w7l4-first-part`). "espansion": 3 voices named the ex tile, 2 opened the Sound check.
  - 185 clips with a slip before the ending: 97 were a miss. Of those, 66 named the right tile, 28 gave the line with no tile, 1 named a wrong tile, 2 opened the card as before.
  - 35 clips with a wrong ending or a wrong root: 17 were a miss. 16 opened the card, 1 named a tile.
  - The Dec 24 Shifting Sands run (485 answers): a tile was named 37 times, every time the right one.
- Browser (`tools/studio-tests/w7l4/s430_e2e.py`, fake mic, saved replies): 84 of 84 at 1366 x 768, 1093 x 614 and 1093 x 500.
- Not tested: a real student voice, a real mic, a Chromebook, audio by ear.
