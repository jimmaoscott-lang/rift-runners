# S-490: the Net Boat comes back in Hydra Pools

Written and tested by Claude (Dec 27, 2026) on a scratch copy of the Studio. Base: Studio 174e909 (S-489 and S-486 are in).

## What it adds
- The pool becomes deep water (32 points traced from the painting), so a Net Boat can float there. The stone rim stays no-build.
- The Net Boat joins this level's tower list only. At most 2, as in The Leviathan Deep. No tower number changes.
- Two lines of text that would no longer be true: the level description, and battle order 7.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `level1.ts.edits.txt` | src/data/level1.ts, 2 blocks |
| `battleOrders.ts.edits.txt` | src/data/battleOrders.ts, 1 block |

Do not copy `S-490.patch`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files. S-487 still fits after it.
- Headless Chrome at 1366 x 768 and 1093 x 614: 6 of 6. Boats fit west, middle and east on the pool; land and rim refuse them; other towers are refused in the pool; a third boat is refused; the nets slow a Rift Hydra, a hidden Shade Lord and a flier; console clean.
- Plans with no boat give the same result as before (A 36 of 40, C 25 of 40 on Expert). Health does not change.
- Reading check on the new battle order: 0 flags.

## For the next level
W8-L4 must build its tower list from W8_LEVEL2 plus 'starfall', and set its own `waterPolys`, unless its map has deep water.
