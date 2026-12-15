# S-235: the Cryo Cannon

Written and tested by Claude (December 15, 2026) on a scratch copy of the Studio at d8e5568 with S-233 and S-234 applied. Nothing was pushed to the Studio. Script: `tools/studio-tests/w5l1/s235_patch.py`. Apply S-233 and S-234 first.

## What it adds
- **Tower data (level1.ts, 4 edits):** `'cryo'` joins `DefenderType`; `DEFENDERS.cryo` with the Power Plan numbers (cost 150, upgrades 100 and 150, ground only, lobbed shell, frost damage 40.6 / 58.4 / 81.2, range 9.5, one shot every 1.67 s, splash 2.4, slow 50%); two specialties at 215 (Deep Freeze, Ice Lance); `CRYO_RULES = { slowSeconds: 1.0 }`; "Opens in World 6" for a locked specialty; the tower joins the full tower order. No level offers it until S-238.
- **Game (CanvasBattleEngine.ts, 8 edits):** the shell flies and lands like the Tide Mortar's; where it lands every ground creature in the splash takes frost damage and is slowed 50% for 1 second (less on a creature that resists slows, none on a frost-proof one). Fliers are never hit. Every drawing choice is marked `S-235 look: AI Studio may restyle`.
- **Balance Lab (sim.ts, 5 edits):** the same shell, damage and slow, so the Lab and the game agree.
- **Small files (1 or 2 edits each):** the target buttons (BattleHUD.tsx), the banked picture `sprite_cryo_cannon_1797305271622.jpg` (sprites.ts), Spanish names (ellSpanish.ts), the Lab's tower lists (testPlans.ts, plannedLevels.ts), and the tower card counts kills (metrics.ts).

## Decisions in this code (Claude)
- **The slow lasts 1 second.** The Power Plan gave the slow (50%) and no length. One second on a shot every 1.67 s means a creature is slowed a little over half the time. Stage 2 health was set with this number.
- **The card counts kills.** A tower with a slow would have shown "Slow 0"; the Cryo Cannon is a damage tower first.
- **Deep Freeze's ice lock is not built.** The specialty is locked until World 6; its numbers are in the data and its lock effect comes with the World 6 work.

## Files (copy exactly; each FIND appears once)
| File | Edits |
|---|---|
| `level1.ts.edits.txt` | 4 |
| `CanvasBattleEngine.ts.edits.txt` | 8 |
| `sim.ts.edits.txt` | 5 |
| `sprites.ts.edits.txt` | 2 |
| `BattleHUD.tsx.edits.txt`, `ellSpanish.ts.edits.txt`, `metrics.ts.edits.txt`, `testPlans.ts.edits.txt`, `plannedLevels.ts.edits.txt` | 1 each |
| `S-235.patch` | reference diff |
| `s235_238.test.ts` | Claude's test, not copied into the Studio |

## Tests (scratch copy)
- Lint and build pass. `s235_238.test.ts` with `UPTO=235`: 2 of 2 (numbers equal the Power Plan; every other tower's card unchanged; the Lab slow changes a battle).
- Game in headless Chrome at 1366 x 768 and 1093 x 614 (`tools/studio-tests/w5l1/s235_237_game.py`): the tower places for 150, its shell hurts in steps of about 41, slows a ground creature to half speed for about 1 s, never touches a flier, Ice Lance can be bought. Console clean.
- Older levels: saved plans for W4-L4 and W4-L5 replay with the same results (0 of 16 moved).
- The applied edits equal the tested copy (`apply_edits_check.py`, and the whole chain S-233 to S-238 on a fresh copy).

## Not tested
- How the shot and the slowed creature look and sound. That is AI Studio's and Mr. Scott's to judge.
