# S-452: Photon Cannon, Rift Wraith and Void Hulk

Written and tested by Claude (Dec 25, 2026) on a scratch copy of the Studio. Base: Studio 02faa1d with S-447 to S-449.

## What it adds
- The Photon Cannon: one slow, wide blast of light about every 2.2 seconds, ground and air, true damage. No limit. Photon Burst and Photon Lance are both open.
- The Rift Wraith: fast, health 420. It follows the Sand Wraith rule.
- The Void Hulk: very slow, health 1,500, thick plates that take 55% off plain hits. A slow does half as much to it.
- Intel cards, tower card, Spanish, the Lab and the Test Plans know all three. Mr. Scott's three pictures are wired in.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `BattleHUD.tsx.edits.txt` | src/components/BattleHUD.tsx, 1 block |
| `CanvasBattleEngine.ts.edits.txt` | src/game/CanvasBattleEngine.ts, 23 blocks |
| `ellSpanish.ts.edits.txt` | src/data/ellSpanish.ts, 1 block |
| `intel.ts.edits.txt` | src/data/intel.ts, 1 block |
| `level1.ts.edits.txt` | src/data/level1.ts, 5 blocks |
| `plannedLevels.ts.edits.txt` | src/balance/planned/plannedLevels.ts, 1 block |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 2 blocks |
| `testPlans.ts.edits.txt` | src/balance/testPlans.ts, 2 blocks |

Do not copy `S-452.patch`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files.
- `s452_454.test.mts` (in S-454, run after S-454): 7 of 7. Older towers, creatures, levels and Test Plans are unchanged.
- Saved plans for Shifting Sands and Keeper Throne on the new build: 0 moved.
- Headless Chrome, `w8l1_world_play.py` part b: 15 of 15 at 1366 x 768 and 1093 x 614.
- The three pictures have no white gaps left inside them.
- Not tested: sound by ear, a Chromebook.
