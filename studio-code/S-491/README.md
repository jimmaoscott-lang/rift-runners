# S-491: the hydra's three small beasts, its card and its picture

Written and tested by Claude (Dec 27, 2026) on a scratch copy of the Studio. Base: Studio a655d2b (S-490 is in).

## What it adds
- When a Rift Hydra falls, its three small beasts come out one behind the other along the road. Before, they stood on top of each other and looked like one.
- The Rift Hydra card tells the student what to do: slow the three down and blast them. English and Spanish.
- The white background left between the hydra's necks and behind its front leg is cut out.
- The Balance Lab follows the first two.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `CanvasBattleEngine.ts.edits.txt` | src/game/CanvasBattleEngine.ts, 1 block |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 1 block |
| `intel.ts.edits.txt` | src/data/intel.ts, 1 block |
| `sim.ts.edits.txt` | src/balance/sim.ts, 1 block |
| `testPlans.ts.edits.txt` | src/balance/testPlans.ts, 1 block |

Do not copy `S-491.patch`.

## Tests (scratch copy)
- Type check and build pass. The edit files give exactly the tested files. S-487 still fits after it.
- `s483_485.test.mts` 8 of 8. Headless Chrome: `w8l3_world_play.py` 42 of 42 at 1366 x 768 and 36 of 36 (parts a and b) at 1093 x 614; `s486_looks.py` part h 10 of 10.
- Health does not change. Wins of 40 before and after: Expert A 36 and 36, C 25 and 23, E 19 and 17; Hard A 40 and 40, C 40 and 40, E 37 and 37; careless plan on Easy 37 and 37.
- Older levels: 598 battles, 0 different. Reading check on the card: 0 flags.
