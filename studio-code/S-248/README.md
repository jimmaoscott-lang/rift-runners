# S-248: Rocket Launcher, Lava Drake, Spark Mite

Written and tested by Claude (December 15, 2026) on a scratch copy of the Studio at ddc9d71 with S-246 and S-247 applied. Nothing was pushed to the Studio.

## What it adds
- **Rocket Launcher:** cost 155, upgrades 105 and 155. The rocket follows its target on the ground or in the air and bursts. Physical damage. Bunker Buster (220) cracks armor for 3 s. Swarm Rockets opens in World 6.
- **Lava Drake:** health 320, flies, armor 0.45, fire does 40%.
- **Spark Mite** (code id cinderswarm): health 60, speed 2.2, fire does nothing.
- Game, Balance Lab, Spanish lines, intel cards and the banked pictures. No level offers them until S-249 and S-251.
- Every drawing choice is marked "look: AI Studio may restyle".

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `BattleHUD.tsx.edits.txt` | 1 FIND and REPLACE blocks |
| `CanvasBattleEngine.ts.edits.txt` | 7 FIND and REPLACE blocks |
| `ellSpanish.ts.edits.txt` | 1 FIND and REPLACE blocks |
| `intel.ts.edits.txt` | 1 FIND and REPLACE blocks |
| `level1.ts.edits.txt` | 6 FIND and REPLACE blocks |
| `plannedLevels.ts.edits.txt` | 2 FIND and REPLACE blocks |
| `sim.ts.edits.txt` | 2 FIND and REPLACE blocks |
| `sprites.ts.edits.txt` | 4 FIND and REPLACE blocks |
| `testPlans.ts.edits.txt` | 3 FIND and REPLACE blocks |

## Tests (scratch copy)
- Lint and build pass.
- `tools/studio-tests/w5l2/s248_251_play.py` in headless Chrome: 31 of 31 at 1366 x 768 and at 1093 x 614 (the scout card there was a throwaway stand-in).
- Saved plans for W5-L1 and W4-L4 replay with the same results (0 moved).
