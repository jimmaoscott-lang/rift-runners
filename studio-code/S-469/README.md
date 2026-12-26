# S-469: Photon Spire, Null Swarm and Mirror Knight

Written and tested by Claude (Dec 26, 2026) on a scratch copy of the Studio. Base: Studio 9656c90 with S-466 (the clip prompts S-467 and S-468 change no code).

## What it adds
- The Photon Spire: a chain of true damage that skips no creature, two specialties (Photon Web, Photon Arc), its own thin gold line, its place in the Light group of the Loadout.
- The Null Swarm (zaps do nothing) and the Mirror Knight (beams do nothing, a front shield). Numbers, Intel cards, Spanish, pictures, Test Plan lines.
- One "No effect" mark for a whole swarm every 1.6 seconds, so a pack does not cover the screen in marks.
- A new level setting: the Gamma Ray's glow can be turned down on one level (trapPower.gammaray). The game and the Lab read it the same way.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `BattleHUD.tsx.edits.txt` | src/components/BattleHUD.tsx, 1 block |
| `CanvasBattleEngine.ts.edits.txt` | src/game/CanvasBattleEngine.ts, 15 blocks |
| `ellSpanish.ts.edits.txt` | src/data/ellSpanish.ts, 1 block |
| `intel.ts.edits.txt` | src/data/intel.ts, 1 block |
| `level1.ts.edits.txt` | src/data/level1.ts, 6 blocks |
| `loadoutGroups.ts.edits.txt` | src/data/loadoutGroups.ts, 1 block |
| `plannedLevels.ts.edits.txt` | src/balance/planned/plannedLevels.ts, 1 block |
| `sim.ts.edits.txt` | src/balance/sim.ts, 2 blocks |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 2 blocks |
| `testPlans.ts.edits.txt` | src/balance/testPlans.ts, 2 blocks |

Do not copy `S-469.patch`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files.
- `s469_471.test.mts` (in S-471, run after S-471): 9 of 9.
- 37 older levels, 1,196 battles against their saved plans: 0 different.
