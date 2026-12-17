# S-279: Plasma Cannon, Fire Elemental and the Ashfall Titan

Written and tested by Claude (Dec 17, 2026) on a scratch copy of the Studio. Nothing was pushed to the Studio. Base: Studio 60ffa0c with S-276 and S-277 applied.

## What it adds
- The Plasma Cannon (blast damage, not fire), the Fire Elemental (fireproof, double from frost), the Ashfall Titan with Eruption, in the game and the Balance Lab, with Intel, Spanish and pictures.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `BattleHUD.tsx.edits.txt` | 1 FIND and REPLACE block |
| `CanvasBattleEngine.ts.edits.txt` | 12 FIND and REPLACE blocks |
| `ellSpanish.ts.edits.txt` | 1 FIND and REPLACE block |
| `intel.ts.edits.txt` | 1 FIND and REPLACE block |
| `level1.ts.edits.txt` | 8 FIND and REPLACE blocks |
| `plannedLevels.ts.edits.txt` | 1 FIND and REPLACE block |
| `sim.ts.edits.txt` | 2 FIND and REPLACE blocks |
| `sprites.ts.edits.txt` | 2 FIND and REPLACE blocks |
| `testPlans.ts.edits.txt` | 4 FIND and REPLACE blocks |

Do not copy the `.patch` or the test files. They are for Claude's checks.

## Tests (scratch copy)
- Lint and build pass. `s280.test.mts` (in S-280) and `tools/studio-tests/w5l5/w5l5_play.py` cover it.
