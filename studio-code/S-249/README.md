# S-249: Lava Steps map

Written and tested by Claude (December 15, 2026) on a scratch copy of the Studio at ddc9d71 with S-246 to S-248 applied. Nothing was pushed to the Studio.

## What it adds
- The banked painting, the one traced road, the lava fall and pool (no tower), the bridge (no trail defender) and the traced tower ground.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `buildGround.ts.edits.txt` | 1 FIND and REPLACE blocks |
| `level1.ts.edits.txt` | 1 FIND and REPLACE blocks |
| `sprites.ts.edits.txt` | 1 FIND and REPLACE blocks |

## Tests (scratch copy)
- Lint and build pass.
- `tools/studio-tests/w5l2/s248_251_play.py` in headless Chrome: 31 of 31 at 1366 x 768 and at 1093 x 614 (the scout card there was a throwaway stand-in).
