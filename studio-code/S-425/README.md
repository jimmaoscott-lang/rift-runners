# S-425: the loud vowel of a Shifting Sands word

Written and tested by Claude (Dec 24, 2026) on a scratch copy of the Studio. Base: Studio b196000 (S-430 must be built).

## Why
Test 187 found that a changed vowel before the ending often passes on the mic: all five robot voices passed "constriction" for construction. The checker did score the u low (0 to 50) and named "ih" as its first guess. The older rules let it go, because after the first beat they take a short first guess (ih, uh, eh) for a weak vowel. The loud vowel of a word is never weak.

## What it adds
- `partWords.ts`: `PART_LOUD_VOWEL`, the spot of the loud vowel in 55 of the 64 Shifting Sands words. The 9 words whose loud vowel is a vowel with r are left out (report, portable, version and the like).
- `speech.ts`: `loudVowelSlip`. A slip is: the checker's first guess at the loud vowel is another vowel, not a near one, at 95 or more, and the word's own vowel scored under 85.
  - Under 50: a miss (kind `vowel_swap`). With S-430 the Forge says "You got the ending. Check this part" and lights the tile. In a root word with the slip in the root, the root's card opens.
  - 50 to 84: the word passes and the Forge asks one Sound check, as in S-406.
- The Spanish voice fit keeps its near vowels, so a for u is left alone there.
- Nothing else changes. Older levels never reach this code.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `partWords.ts.edits.txt` | src/data/partWords.ts, 1 block |
| `speech.ts.edits.txt` | src/lib/speech.ts, 4 blocks |

Do not copy `S-425.patch` or `s425.test.mts`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files (`tools/studio-tests/w7l4/s425_patch.py`, `apply_edits_check.py`).
- `s425.test.mts`: 6 of 6.
- 745 saved robot voice answers for Shifting Sands, three modes: all 235 right readings give the same answer as before, in every mode. Wrong readings that pass: 73 before, 62 after (5 are now a miss, 6 a Sound check). "constriction": 4 voices a miss with tile 2 lit, 1 a Sound check. "destruct" for distract: 1 a miss, 3 a Sound check. "expunsion": 2 a Sound check.
- 7,792 saved answers for older words (robot voices and Mr. Scott's 517 real voice lines), three modes: 0 different.
- Browser: `s430_e2e.py` on a build with S-425, all pass at three sizes.
- `s430.test.mts` check 6 ("the same as before S-430") now differs on the lines above, by design. Use `s425.test.mts`.

## What it does not fix
Most of the 62 that still pass cannot be caught from the mic: the checker gave the loud vowel 100 with the right vowel as its first guess ("tansion", "inspaction", "pretection", "perdict"). Tap mode stays the firm check.

Not tested: a real student voice, a real mic, a Chromebook, audio by ear. No real voice line holds a Shifting Sands word yet.
