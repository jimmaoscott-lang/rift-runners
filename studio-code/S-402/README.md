# S-402: Gilded Crypt scout reports

Written and tested by Claude (Dec 23, 2026) on a scratch copy of the Studio. Base: Studio ea4c66b with S-395, S-396, S-400 and S-401.

## What it adds
- Six reports, Waves 2 to 7, each with a cause and effect question. True on every difficulty.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `scoutReports.ts.edits.txt` | src/data/scoutReports.ts, 2 blocks |

Do not copy `S-402.patch`.

## Tests (scratch copy)
- Lint and build pass. The edit files of all six folders applied in order to ea4c66b give exactly the tested files.
- `s400_402.test.mts` (in S-400): 7 of 7.
- `tools/studio-tests/w7l3/w7l3_play.py` parts b and c: 18 of 18 at both sizes.
- Not tested: a real mic, audio by ear, a Chromebook.
