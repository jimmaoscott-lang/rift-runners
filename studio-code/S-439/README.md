# S-439: Keeper Throne scout reports

Written and tested by Claude (Dec 25, 2026) on a scratch copy of the Studio. Base: Studio 28b7d43 with S-434 to S-438.

## What it adds
- Scout reports for Waves 2 to 7. Wave 7 has two texts: the keeper is named only when the locks are full.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `scoutReports.ts.edits.txt` | src/data/scoutReports.ts, 2 blocks |

Do not copy `S-439.patch` or `s437_439.test.mts`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files.
- `s437_439.test.mts`: the pictures and the counts in the text match the waves on every difficulty.
- Headless Chrome, `w7l5_play.py` part c: 9 of 9 at 1366 x 768, 1093 x 614, 1366 x 650 and 1093 x 500.
