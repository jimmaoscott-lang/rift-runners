# S-258: Twin Laser second beam does damage

Written and tested by Claude (December 16, 2026) on a scratch copy of the Studio at 2ab9d36. Nothing was pushed to the Studio.

## What it fixes
The Twin Laser drew a second beam that did no damage, in the game and in the Balance Lab. The second beam now takes the next creature in range for 86% of the main hit (the step a chain takes). With one creature in range nothing changes. Twin Laser is offered only in World 5 today.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `CanvasBattleEngine.ts.edits.txt` | 2 FIND and REPLACE blocks |
| `sim.ts.edits.txt` | 1 FIND and REPLACE block |

## Tests (scratch copy)
- Lint and build pass.
- `tools/studio-tests/s258_play.py` 7 of 7 (two creatures 100% and 86%; a third untouched; Focus and plain Laser still hit one).
- World 5 balance: the three smart plans give the same Hard and Expert results. Hard robot: 40 to 40, 37 to 39, 26 to 26. A plan made only of Twin Lasers is stronger but still loses Expert on Lava Steps and Obsidian Hall.
