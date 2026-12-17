# S-280: Titan Forge map, waves, health and scout reports

Written and tested by Claude (Dec 17, 2026) on a scratch copy of the Studio. Nothing was pushed to the Studio. Base: Studio 60ffa0c with S-276, S-277 and S-279 applied.

## What it adds
- The traced Titan Forge map and tower ground, seven waves, health 0.11 / 0.23 / 0.19 / 0.19, 760 start crystals, the Plasma Cannon on the bar, seven scout reports (Wave 7 has one with the forge lord, shown when the locks are full).

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `buildGround.ts.edits.txt` | 1 FIND and REPLACE block |
| `level1.ts.edits.txt` | 3 FIND and REPLACE blocks |
| `scoutReport.ts.edits.txt` | 4 FIND and REPLACE blocks |
| `scoutReports.ts.edits.txt` | 3 FIND and REPLACE blocks |
| `sprites.ts.edits.txt` | 1 FIND and REPLACE block |

Do not copy the `.patch` or the test files. They are for Claude's checks.

## Tests (scratch copy)
- Lint and build pass. `s280.test.mts` 4 of 4. Browser `w5l5_play.py` 28 of 28 at 1366 x 768 and 1093 x 614; Charger Ridge `w5l4_play.py` still 24 of 24 at 1366 x 768.
- Balance Lab on the built level: plan A 8 of 8 on all four (Expert 95% reader, Anchor 14.6); plan B wins Easy, loses Normal and Hard; rule 3 on Hard 0.20 passes (control 42, lowest 34).
