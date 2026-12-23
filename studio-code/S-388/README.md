# S-388: Rune Hall scout reports

Written and tested by Claude (Dec 23, 2026) on a scratch copy of the Studio. Base: Studio 0c465c4 with the Rune Hall code prompts before this one (S-381, S-382, S-386, S-387, S-388, in that order; S-383 to S-385 are audio only).

## What it adds
- Six scout reports (Waves 2 to 7) with cause and effect questions and Spanish questions. Each is true on every difficulty.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `scoutReports.ts.edits.txt` | src/data/scoutReports.ts, 2 blocks |

Do not copy `S-388.patch`.

## Tests (scratch copy)
- Lint and build pass. The edit files of all five folders applied in order to 0c465c4 give exactly the tested files.
- `s386_388.test.mts` 6 of 6; `w7l2_play.py` part c, 5 of 5 at both screen sizes.
- Not tested: a real mic, audio by ear, a Chromebook.
