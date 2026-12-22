# S-364: Overlord Spire scout reports

Written and tested by Claude (Dec 22, 2026) on a scratch copy of the Studio. Base: Studio d98aaf4 with S-359, S-360, S-362 and S-363.

## What it adds
- Seven scout report texts for Waves 2 to 7 (Wave 7 has one with the Overlord and one without; both ask the same question and have the same answer), with Spanish questions.
- The answer words "escort" and "overlord" linked to their pictures.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `scoutReports.ts.edits.txt` | src/data/scoutReports.ts, 2 blocks |

Do not copy `S-364.patch`.

## Tests (scratch copy)
- Lint and build pass after each prompt. The edit files of S-359, S-360, S-362, S-363 and S-364 applied in order to d98aaf4 give exactly the tested files.
- `studio-code/S-362/s362_364.test.mts` 6 of 6 covers this prompt too. The word checker shows 0 flags.
