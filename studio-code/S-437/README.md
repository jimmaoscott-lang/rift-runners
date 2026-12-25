# S-437: Phase Sniper, Vault Drake and the Vault Keeper

Written and tested by Claude (Dec 25, 2026) on a scratch copy of the Studio. Base: Studio 28b7d43 with S-434 and S-435.

## What it adds
- The Phase Sniper: one strong shot about every 1.8 seconds, very long reach, ground or air, true damage. It sees hidden creatures by itself and lights no ring for other towers. At most 3. Void Round is open; Ghost Round opens in World 8.
- The Vault Drake: a flier made of sand, health 300. It follows the Sand Wraith rule.
- The Vault Keeper: health 4,400, thick coat, shell. Sand Form: under two thirds and under one third of its health it is sand for 3 seconds. The numbers are in `KEEPER_RULES`, which the game and the Lab both read.
- Intel cards, tower card, Spanish, the Lab and the Test Plans know all three.
- **The three pictures are stand-ins.** The three lines in `sprites.ts` marked "S-437 stand-in" must point at Mr. Scott's pictures; the prompt says how.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `BattleHUD.tsx.edits.txt` | src/components/BattleHUD.tsx, 1 block |
| `CanvasBattleEngine.ts.edits.txt` | src/game/CanvasBattleEngine.ts, 31 blocks |
| `ellSpanish.ts.edits.txt` | src/data/ellSpanish.ts, 1 block |
| `intel.ts.edits.txt` | src/data/intel.ts, 1 block |
| `level1.ts.edits.txt` | src/data/level1.ts, 8 blocks |
| `plannedLevels.ts.edits.txt` | src/balance/planned/plannedLevels.ts, 1 block |
| `sim.ts.edits.txt` | src/balance/sim.ts, 7 blocks |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 2 blocks |
| `testPlans.ts.edits.txt` | src/balance/testPlans.ts, 2 blocks |

Do not copy `S-437.patch`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files.
- `s437_439.test.mts` (in S-439, run after S-439): 8 of 8. Older towers, creatures, levels and Test Plans are unchanged.
- Saved plans of the older levels, 704 battles on the old and the new build: 0 different.
- The built level against the Lab draft it came from: 64 battles, 0 different.
- Headless Chrome, `w7l5_play.py` part b: 20 of 20 at 1366 x 768 and 1093 x 614 (the sand rule, the sniper on a hidden twin, both Sand Forms, the Ion Beam, calm motion).
- Not tested: the real pictures, sound by ear, a Chromebook.
