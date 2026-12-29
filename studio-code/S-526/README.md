# S-526: Photon Fortress, Rift Champion and the Heart of the Rift

Written and tested by Claude (Dec 29, 2026) on a scratch copy of the Studio. Base: Studio c9ece64 (S-522 to S-525 are in).

The last boss uses Mr. Scott's Rift Behemoth picture (`sprite_rift_behemoth_1798512013508.jpg`, synced in c9ece64). The white gap between its front and back legs is cleared; the glowing crack stays.

## What it adds
- The Photon Fortress: a very long reach, one shot about every eight seconds, one wide blast of true damage. The Balance Lab fights it as the Ember Cannon's shot.
- The Rift Champion: a coat and a shell. The Heart of the Rift: the last boss. Under two thirds and under one third of its health one champion steps out of the west rift and one out of the east rift (`HEART_RULES`, read by the game and the Lab).
- Cards, Spanish, Loadout group, Test Plan lines and the three banked pictures. Plain looks, marked "S-526 look", for S-529.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `BattleHUD.tsx.edits.txt` | src/components/BattleHUD.tsx, 1 block |
| `CanvasBattleEngine.ts.edits.txt` | src/game/CanvasBattleEngine.ts, 33 blocks |
| `ellSpanish.ts.edits.txt` | src/data/ellSpanish.ts, 1 block |
| `intel.ts.edits.txt` | src/data/intel.ts, 1 block |
| `level1.ts.edits.txt` | src/data/level1.ts, 6 blocks |
| `loadoutGroups.ts.edits.txt` | src/data/loadoutGroups.ts, 1 block |
| `plannedLevels.ts.edits.txt` | src/balance/planned/plannedLevels.ts, 1 block |
| `sim.ts.edits.txt` | src/balance/sim.ts, 2 blocks |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 3 blocks |
| `testPlans.ts.edits.txt` | src/balance/testPlans.ts, 2 blocks |

Do not copy `S-526.patch`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files.
- `s526_528.test.mts` (in S-528) after S-528: 7 of 7.
- Headless Chrome, `w8l5_world_play.py` parts f, h, m and r: all pass.
