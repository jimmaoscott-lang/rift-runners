# S-505: Nova Bomb, Gloom Moth and Prism Drake

Written and tested by Claude (Dec 27, 2026) on a scratch copy of the Studio. Base: Studio 0f2983e with S-502.

## What it adds
- The Nova Bomb: one slow shell, a very wide blast, true damage. The Balance Lab fights it as the Ember Cannon's shot.
- The Gloom Moth: the Hornet Drone's jam rule with its own numbers (4.5, every 4 seconds, 2 seconds). The Prism Drake: flies, a coat, no beam hurts it.
- Cards, Spanish, Loadout group, Test Plan lines and the three banked pictures. Plain looks, marked "S-505 look", for S-508.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `BattleHUD.tsx.edits.txt` | src/components/BattleHUD.tsx, 1 block |
| `CanvasBattleEngine.ts.edits.txt` | src/game/CanvasBattleEngine.ts, 21 blocks |
| `ellSpanish.ts.edits.txt` | src/data/ellSpanish.ts, 1 block |
| `intel.ts.edits.txt` | src/data/intel.ts, 1 block |
| `level1.ts.edits.txt` | src/data/level1.ts, 5 blocks |
| `loadoutGroups.ts.edits.txt` | src/data/loadoutGroups.ts, 1 block |
| `plannedCreatures.ts.edits.txt` | src/balance/planned/plannedCreatures.ts, 1 block |
| `plannedLevels.ts.edits.txt` | src/balance/planned/plannedLevels.ts, 2 blocks |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 2 blocks |
| `testPlans.ts.edits.txt` | src/balance/testPlans.ts, 2 blocks |

Do not copy `S-505.patch`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files.
- `s505_507.test.mts` after S-507: 8 of 8.
- Headless Chrome, `w8l4_world_play.py` parts m, n and r: 13 of 13 at 1366 x 768 and 1093 x 614.
