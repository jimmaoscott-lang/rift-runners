# S-362: Orbital Laser, Escort Gunship and the Skyport Overlord

Written and tested by Claude (Dec 22, 2026) on a scratch copy of the Studio. Base: Studio d98aaf4 with S-359 and S-360 (S-361 is audio only).

## What it adds
- **Orbital Laser** (World 6 tower, planned numbers): cost 230, upgrades 155 and 230; damage 11.9 / 17.1 / 23.7, reach 30 (the whole map), 1 hit a second, ground and air, laser damage (it passes a shell; a metal coat cuts it). The beam holds one creature and burns harder with each hit; a new target starts cold. It starts on "strong", so it aims at the boss. Sweeping Orbit (300): the beam jumps to up to three creatures close together. Focused Orbit (300): damage 31.6 and a faster burn. Both open with the tower.
- **Escort Gunship:** 600 health, speed 1.0, flies, metal coat 40%.
- **The Skyport Overlord:** 3,600 health, speed 0.45, metal coat 40%, a shell, never held in place. **Escort Call** (`OVERLORD_RULES`): below 66% and again below 33% of its health it sends out 2 Escort Gunships. The game and the Balance Lab read the same rule.
- The sky beam is drawn steady (`drawSkyBeams`): no flash, one width in calm motion. Its finished look is S-365.
- Intel cards, Spanish names and lines (for the Spanish teacher review), the banked pictures with the gaps in the laser's struts cleared, the aim buttons for the tower, Test Plan counters.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `BattleHUD.tsx.edits.txt` | src/components/BattleHUD.tsx, 1 block |
| `CanvasBattleEngine.ts.edits.txt` | src/game/CanvasBattleEngine.ts, 22 blocks |
| `ellSpanish.ts.edits.txt` | src/data/ellSpanish.ts, 1 block |
| `intel.ts.edits.txt` | src/data/intel.ts, 1 block |
| `level1.ts.edits.txt` | src/data/level1.ts, 6 blocks |
| `plannedLevels.ts.edits.txt` | src/balance/planned/plannedLevels.ts, 1 block |
| `sim.ts.edits.txt` | src/balance/sim.ts, 5 blocks |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 3 blocks |
| `testPlans.ts.edits.txt` | src/balance/testPlans.ts, 2 blocks |

Do not copy `S-362.patch` or `s362_364.test.mts`.

## Tests (scratch copy)
- Lint and build pass after each prompt. The edit files of S-359, S-360, S-362, S-363 and S-364 applied in order to d98aaf4 give exactly the tested files.
- `s362_364.test.mts` 6 of 6 (after S-364). Browser `tools/studio-tests/w6l5/w6l5_play.py` 36 of 36 at 1366 x 768 and at 1093 x 614, console clean.
- Golden plans (Storm Gantry, Cloud Deck, Hangar Nine, Titan Forge): 0 plans moved.
