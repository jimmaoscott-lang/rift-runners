# S-316: Radar Tower, Cloud Ray and Storm Mech

Written and tested by Claude (Dec 20, 2026) on a scratch copy of the Studio. Base: Studio db307c4 with S-312 and S-313.

## What it adds
- **The Radar Tower** (World 6 tower, planned numbers): cost 120, upgrades 80 and 120, damage 9 / 13 / 18, reach 11, one shot a second. Its ring is a seeing ring (`detects: true`, the Sentinel Lens's rule): while a hidden creature is inside it, every tower can aim at it. It also shoots, ground and air, plain damage. Wide Radar (reach 14) and Target Lock (damage 60, reach 12, 0.9 shots a second) both open with the tower. No field limit.
- In the game it runs the Archer Tower's code (as the Sentinel Lens does) with a green bolt. Its look (S-320) is AI Studio's.
- **Cloud Ray:** 240 health, speed 1.5, flies, hidden. Plainly visible on Easy (Mr. Scott, Dec 20), hidden on Normal and up.
- **Storm Mech:** 480 health, speed 1.0, size 1.2, metal coat 35%, and a zap does nothing to it.
- Intel cards, Spanish names and lines (for the Spanish teacher review), the banked pictures, Test Plan counters.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `level1.ts.edits.txt` | src/data/level1.ts, 5 blocks |
| `CanvasBattleEngine.ts.edits.txt` | src/game/CanvasBattleEngine.ts, 6 blocks |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 2 blocks |
| `intel.ts.edits.txt` | src/data/intel.ts, 1 block |
| `ellSpanish.ts.edits.txt` | src/data/ellSpanish.ts, 1 block |
| `BattleHUD.tsx.edits.txt` | src/components/BattleHUD.tsx, 1 block |
| `testPlans.ts.edits.txt` | src/balance/testPlans.ts, 2 blocks |
| `plannedLevels.ts.edits.txt` | src/balance/planned/plannedLevels.ts, 1 block |

Do not copy `S-316.patch` or `s316_318.test.mts`.

## Tests (scratch copy, after S-318)
- Lint and build pass. The edit files of S-312, S-313, S-316, S-317 and S-318 applied in order to db307c4 give exactly the tested files.
- `tools/studio-tests/w6l3/s316_318.test.mts` 6 of 6. Browser `tools/studio-tests/w6l3/w6l3_play.py` 32 of 32 at 1366 x 768 and 1093 x 614.
- Golden plans (Hangar Nine, Skyport Docks, Titan Forge): 0 plans moved.
