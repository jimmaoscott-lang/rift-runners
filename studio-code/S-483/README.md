# S-483: Starfall Array, Rift Hydra and Shade Lord

Written and tested by Claude (Dec 27, 2026) on a scratch copy of the Studio. Base: Studio 7ba812d with S-480 (the clip prompts S-481 and S-482 change no code).

## What it adds
- The Starfall Array: bolts of true damage that fall on a wide patch of road from very far away, two specialties (Meteor Rain, Star Spear), its place in the Light group of the Loadout.
- The Rift Hydra (three Null Swarm come out when it falls, side by side) and the Shade Lord (hidden, shielded, plainly visible on Easy). Numbers, Intel cards, Spanish, Test Plan lines.
- Three older pictures stand in for the new ones. The prompt says which three lines of sprites.ts to point at the new pictures.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `BattleHUD.tsx.edits.txt` | src/components/BattleHUD.tsx, 1 block |
| `CanvasBattleEngine.ts.edits.txt` | src/game/CanvasBattleEngine.ts, 20 blocks |
| `ellSpanish.ts.edits.txt` | src/data/ellSpanish.ts, 1 block |
| `intel.ts.edits.txt` | src/data/intel.ts, 1 block |
| `level1.ts.edits.txt` | src/data/level1.ts, 5 blocks |
| `loadoutGroups.ts.edits.txt` | src/data/loadoutGroups.ts, 1 block |
| `plannedLevels.ts.edits.txt` | src/balance/planned/plannedLevels.ts, 1 block |
| `sim.ts.edits.txt` | src/balance/sim.ts, 1 block |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 2 blocks |
| `testPlans.ts.edits.txt` | src/balance/testPlans.ts, 2 blocks |

Do not copy `S-483.patch`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files.
- `s483_485.test.mts` (in S-485, run after S-485): 8 of 8.
- 37 older levels, 1,196 battles against their saved plans: 0 different.
- Headless Chrome, `tools/studio-tests/w8l3/w8l3_world_play.py` part b: 17 of 17 at 1366 x 768 and 1093 x 614.
