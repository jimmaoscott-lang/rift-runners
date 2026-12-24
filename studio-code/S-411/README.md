# S-411: Worlds 1 to 5 mic rule. A doubtful vowel opens the Sound check

Written and tested by Claude (Dec 24, 2026) on a scratch copy of the Studio. Base: Studio dfa11ff **with S-406 built**. S-406 must run first: S-411 uses its `doubt` mark and its Forge step. S-404 may be in or not (both give a file the edits fit).

## What it adds
- `speech.ts`, one-beat words only (Worlds 1 to 5, and the base of a World 7 ending word): when a word passed, the code reads the checker's first guess for the vowel. A doubt is:
  - a first guess that is a vowel the word does not accept, at 95 or more, while the word's own vowel is under 80 in the guesses or missing from them ("jit" for jet, "chop" for chap, "curd" for card); or
  - an or, ore or oar word whose first guess is a plain long o with no r, while the or sound scored under 60 ("cone" for core).
- A doubt is never a miss. The word still scores as a pass, with the `doubt` mark from S-406 on its diagnostic. In the Forge the mark opens the Sound check with the word's own three choices. A right tap pays as a spoken read. A wrong tap is a normal miss.
- With the Spanish voice fit on, the vowel pairs Spanish does not keep apart are left alone (short a and o, short i and e, short u and a or o, er with a clear vowel).
- Pass and miss do not change for any saved reply. The mic test page, Rift Scan, Rift Seal and Voice Check read only pass or miss, so they do not change.
- Left out on purpose: sh for ch, and v for b. Trial rules for them cost about 3 more Sound checks per 100 right readings and caught 2 or 3 wrong readings.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `speech.ts.edits.txt` | src/lib/speech.ts, 3 blocks |

Do not copy `S-411.patch` or `s411.test.mts`.

## Tests (scratch copy)
- Lint and build pass. The edits applied in order give exactly the tested file (`tools/studio-tests/w1w5-mic/s411_patch.py`), on S-406 alone and on S-404 plus S-406.
- `s411.test.mts` 8 of 8, on saved checker replies. New clips for this test: 3,870 (236 words, 5 robot voices, `tools/robot-voice-test/2026-12-24-w1-w5/`). Half of the words (picked by a hash of the word) were held back and never used to set the limits.
  - Tuning words: wrong readings that plainly pass fall from 78 of 350 to 41. 20 of 632 right readings get a Sound check.
  - Held-back words: 81 of 396 fall to 39. 35 of 663 right readings get a Sound check.
  - By group, all words: World 1 29 to 22 of 168; World 5 68 to 28 of 318; words starting with j, ch, sh or y 48 to 20 of 132.
  - Real words: 12 of 874 right readings checked. Made-up words: 43 of 421 (robot voices read made-up words poorly).
- Mr. Scott's real voice, 466 passing tries (all his saved lines): 5 new Sound checks. Two are his own planned wrong readings ("job" for jab) that pass today. No pass or miss changed.
- World 6: no change. World 7 ending words: the base can now raise a doubt (wrong readings 7 of 13 passing clips checked, right readings 1 of 38).
- Browser (`tools/studio-tests/w1w5-mic/s411_e2e.py`, fake mic, saved replies): all lines pass at 1366 x 768, 1093 x 614 and 1093 x 500, in Worlds 1, 2 and 5.
- Not tested: a real student voice, a Chromebook, audio by ear.
