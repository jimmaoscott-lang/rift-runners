# S-527: Heart of the Rift map, waves and health

Written and tested by Claude (Dec 29, 2026) on a scratch copy of the Studio. Base: Studio 95635ad with S-526.

## What it adds
- The traced map with three roads (west rift, east rift, the Heart's way out of the pit), its tower ground, seven waves and Easy's own list, health 0.22 / 0.32 / 0.42 / 0.45, 940 crystals.
- Rifts that take turns (`riftsTakeTurns`): only the rift that sends creatures in this wave glows. One label says which one is open. A soft light swells slowly at the bottom of the pit.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `CanvasBattleEngine.ts.edits.txt` | src/game/CanvasBattleEngine.ts, 8 blocks |
| `buildGround.ts.edits.txt` | src/data/buildGround.ts, 1 block |
| `level1.ts.edits.txt` | src/data/level1.ts, 3 blocks |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 1 block |

Do not copy `S-527.patch`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files.
- `built_vs_draft.mts`: 80 battles, 0 different from the Lab level its health was set on. `engine_grid.py`: 1,477 tower spots, 0 differ.
- Headless Chrome, parts a, e, g and v: all pass at 1366 x 768, 1366 x 650, 1093 x 614 and 1093 x 500.
- A smart plan in the real game wins Normal and Hard, two of two each, Anchor 20 of 20.
