# S-518: see the Nova Bomb load, and a ring you can see in calm motion

Written and tested by Claude (Dec 28, 2026) on a scratch copy of the Studio. Base: Studio a7ee3c8. Look only: no damage, range, timing or number changes.

## What it adds
- After a shot, a dark shade lies over the Nova Bomb's glass ball. It lifts as the bomb loads, and the glow grows wider. Before, the painted ball was bright all the time, so the glow could not be seen.
- The ring is wider in calm motion, and its dark edge is wider in both modes, so it shows on the pale road.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `CanvasBattleEngine.ts.edits.txt` | src/game/CanvasBattleEngine.ts, 3 blocks |

Do not copy `S-518.patch`.

## Tests (scratch copy)
- Type check and build pass. The edit file gives exactly the tested file.
- Brightness of the ball right after a shot, half loaded, loaded (0 to 255): 55, 83, 130. Before: 95, 97, 102.
- `s508_looks.py` part n: 20 of 20 at 1366 x 768 and 1093 x 614; no flash. The ring on the pale road stands out by 2.5 to 3.9 (goal 2.4); in calm motion it was 1.8 to 2.3 before.
- `w8l4_world_play.py` parts m, n and r: 13 of 13.
