# S-290: Drone Bay, Sky Glider and Hover Bot

Written and tested by Claude (Dec 18, 2026) on a scratch copy of the Studio. Nothing was pushed to the Studio. Base: Studio fe5bebc with S-287 applied.

## What it adds
- The Drone Bay (World 6 tower): two drones, each zaps one creature, ground or air, range 14. Zap damage, so a Hover Bot's shell does not halve it. It fires like the Archer Tower with two targets. Planned numbers (Power Plan). Hunter Drones (specialty B) opens with the tower; Drone Swarm (A) shows "Opens in World 7".
- The Sky Glider (fast flier) and the Hover Bot (a ground creature with a shell: halves every hit except zaps, beams of light and blasts), with Intel cards, Spanish lines and their banked pictures.
- The drone's shot is tagged `look: 'drone'` so S-294 can draw it as a drone. Until then it looks like an arrow.
- Fix (Test 134): the word contact gets the tap choice cantact, the clip S-289 recorded. S-287 had cintact.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `level1.ts.edits.txt` | src/data/level1.ts, 7 blocks |
| `CanvasBattleEngine.ts.edits.txt` | src/game/CanvasBattleEngine.ts, 6 blocks |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 2 blocks |
| `BattleHUD.tsx.edits.txt` | src/components/BattleHUD.tsx, 1 block |
| `intel.ts.edits.txt` | src/data/intel.ts, 1 block |
| `ellSpanish.ts.edits.txt` | src/data/ellSpanish.ts, 1 block |
| `testPlans.ts.edits.txt` | src/balance/testPlans.ts, 2 blocks |
| `plannedLevels.ts.edits.txt` | src/balance/planned/plannedLevels.ts, 1 block |

Do not copy `S-290.patch` or `s290_292.test.mts`. They are for Claude's checks.

## Tests (scratch copy)
- Lint and build pass. The edit files of S-287, S-290, S-291 and S-292 applied in order to fe5bebc give exactly the tested files.
- `s290_292.test.mts` 7 of 7 (after S-292). Browser `tools/studio-tests/w6l1/w6l1_play.py` 29 of 29 at 1366 x 768 and 1093 x 614. Older levels: Titan Forge 28 of 28, Charger Ridge 24 of 24, S-287 browser 13 of 13 at both sizes, `s287.test.mts` 10 of 10.
