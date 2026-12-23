# S-400: Gamma Ray, Gilded Beetle and Crystal Spider

Written and tested by Claude (Dec 23, 2026) on a scratch copy of the Studio. Base: Studio ea4c66b with S-395 and S-396.

## What it adds
- The Gamma Ray: one ray a second, ground and air, no coat stops it. The creature glows 5 seconds and keeps losing health wherever it walks. One glow at a time; the ray aims first at a creature that is not glowing.
- Core Ray is open. Gamma Burst opens in World 8.
- The Gilded Beetle (coat 0.65) and the Crystal Spider (light does nothing; three Tomb Swarm when it breaks).
- The Chrono Tower's ring reads a level's `trapPower.chrono`, in the game and the Lab. No older level sets it.
- The Lab's robot learns the glow.
- The glow never sets off the white hit flash, so nothing blinks.
- The three pictures are pointed at the real files.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `BattleHUD.tsx.edits.txt` | src/components/BattleHUD.tsx, 1 block |
| `CanvasBattleEngine.ts.edits.txt` | src/game/CanvasBattleEngine.ts, 20 blocks |
| `bot.ts.edits.txt` | src/balance/bot.ts, 1 block |
| `ellSpanish.ts.edits.txt` | src/data/ellSpanish.ts, 1 block |
| `intel.ts.edits.txt` | src/data/intel.ts, 1 block |
| `level1.ts.edits.txt` | src/data/level1.ts, 9 blocks |
| `plannedLevels.ts.edits.txt` | src/balance/planned/plannedLevels.ts, 1 block |
| `sim.ts.edits.txt` | src/balance/sim.ts, 9 blocks |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 2 blocks |
| `testPlans.ts.edits.txt` | src/balance/testPlans.ts, 2 blocks |

Do not copy `S-400.patch` or `s400_402.test.mts`.

## Tests (scratch copy)
- Lint and build pass. The edit files of all six folders applied in order to ea4c66b give exactly the tested files.
- `s400_402.test.mts` (run after S-402): 7 of 7. Older towers, creatures and levels are unchanged.
- Golden plans of eight older levels: 0 moved.
- Not tested: a real mic, audio by ear, a Chromebook.
