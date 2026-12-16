# S-255: Prism Tower, Obsidian Knight, Smoke Shade

Written and tested by Claude (December 16, 2026) on a scratch copy of the Studio at d79e5bf with S-253 applied. Nothing was pushed to the Studio.

## What it adds
- **Prism Tower:** cost 165, upgrades 110 and 165. A beam of light that hits three creatures, ground and air. Solar Prism (230) is one hot beam that grows. Rainbow Prism opens in World 6.
- **Obsidian Knight:** health 420, armor 0.3. Arrows do nothing (NO HARM puff). A Harpoon is not an arrow. Its shield halves every hit except zaps, light, blasts and true damage.
- **Smoke Shade** (code id smokephantom): health 170, camo. Plainly visible on Easy.
- Game, Balance Lab, Spanish lines, intel cards and the banked pictures. No level offers them until S-256.
- Every drawing choice is marked "S-255 look".

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `BattleHUD.tsx.edits.txt` | 1 FIND and REPLACE block |
| `CanvasBattleEngine.ts.edits.txt` | 10 FIND and REPLACE blocks |
| `bot.ts.edits.txt` | 3 FIND and REPLACE blocks |
| `ellSpanish.ts.edits.txt` | 1 FIND and REPLACE block |
| `intel.ts.edits.txt` | 1 FIND and REPLACE block |
| `level1.ts.edits.txt` | 8 FIND and REPLACE blocks |
| `plannedLevels.ts.edits.txt` | 2 FIND and REPLACE blocks |
| `sim.ts.edits.txt` | 7 FIND and REPLACE blocks |
| `sprites.ts.edits.txt` | 4 FIND and REPLACE blocks |
| `testPlans.ts.edits.txt` | 4 FIND and REPLACE blocks |

## Tests (scratch copy)
- Lint passes. `s255.test.mts` 4 of 4.
- `tools/studio-tests/w5l3/w5l3_play.py` (with S-253 to S-257) in headless Chrome: 31 of 31 at 1366 x 768 and at 1093 x 614.
