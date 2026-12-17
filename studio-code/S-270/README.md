# S-270: Charger Ridge map, waves and health

Written and tested by Claude (Dec 17, 2026) on a scratch copy of the Studio at 0ae08ce with every earlier W5-L4 prompt applied (the S-269 state). Nothing was pushed to the Studio.

## What it adds
- the traced map (two roads, rifts, flare, Warden, the gorge as a no-build shape, `separateRoads: true`), the painting, 1,299 legal tower spots, seven waves and their Easy list, start crystals 640, health 0.06, 0.09, 0.12 and 0.13, and the Shock Trap on the tower bar.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `buildGround.ts.edits.txt` | 1 FIND and REPLACE block |
| `level1.ts.edits.txt` | 2 FIND and REPLACE blocks |
| `sprites.ts.edits.txt` | 1 FIND and REPLACE block |

Do not copy the `.patch` or the test files. They are for Claude's checks.

## Tests (scratch copy)
- Lint and build pass.
- Lab on this map (rule 3 and the smart plans): see docs/STUDIO-TESTS.md and the results folder `tools/power-plan/step9w5l4/results/s270`.
- Browser (`tools/studio-tests/w5l4/w5l4_play.py`) 24 of 24 at 1366 x 768 and 1093 x 614.
