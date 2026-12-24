# S-431: the vowel with r of a Shifting Sands word

Written and tested by Claude (Dec 24, 2026) on a scratch copy of the Studio. Base: Studio 80d5231 (S-425 must be built).

## Why
Mr. Scott's own voice was accepted on "expert" for export and "preform" for perform. S-425 checks each word's loud vowel but left out the ten words whose vowel has an r (export, report, perform, portable and the like). The checker does hear the slip: for "expert" it scored the "or" 0 to 25 and named "er" as its first guess, in all five robot voices.

## What it adds
- `partWords.ts`: `PART_R_VOWEL`, the place of the vowel with r in ten words. perform has two places, so the er of per- is checked too.
- `speech.ts`: `rVowelSlip`, used right beside S-425's `loudVowelSlip`. A slip is: the checker's first guess there, at 95 or more, is a sound of another family (or, ar, and er with uh are the three families), while the word's own sound scored under 85.
  - Under 30: a miss. Before an ending the Forge lights the tile (S-430). In a root word with the slip in the root, the root's card opens.
  - 30 to 84: the word passes and the Forge asks one Sound check, as S-406 and S-425 do.
- Nothing else changes. Older levels never reach this code.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `partWords.ts.edits.txt` | src/data/partWords.ts, 1 block |
| `speech.ts.edits.txt` | src/lib/speech.ts, 3 blocks |

Do not copy `S-431.patch` or `s431.test.mts`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files (`tools/studio-tests/w7l4/s431_patch.py`, `apply_edits_check.py`).
- `s431.test.mts`: 7 of 7.
- New robot voice run, 35 readings in 5 voices, 175 clips, about 10 cents (`tools/robot-voice-test/w7l4-r-vowel`).
- 920 saved Shifting Sands answers, four modes: every one of the 275 right readings gives the same answer as before. Wrong readings that pass: 100 before, 78 after. "expert" for export: 5 of 5 voices a miss (it was 5 of 5 a pass). "preform": 2 a miss, 2 a Sound check, 1 still passes.
- Older words, 7,275 robot answers and Mr. Scott's 579 real voice lines: 0 different. His 15 real voice r vowels would not be flagged.
- Not tested: a real mic, a student voice, a Chromebook, audio by ear.

## What it does not fix
The checker gave these a high score with the right sound as its first guess, so the mic cannot catch them: "perfarm" for perform (5 of 5 pass), "farniture" (4 of 5), "predaction" for prediction (3 of 5), "idventure" (3 of 5, a weak first vowel). Tap mode stays the firm check.
