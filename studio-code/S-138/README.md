# S-138: stop the bonus-wave stutter (creature tint drawn once, not every frame)

Tested on Studio eee5484. Full findings: `docs/perf/2026-12-07-bonus-wave-stutter.md` (Sonnet helper, checked by Claude).

## What it does, in plain words
A frozen, just-hit, corroded or slowed creature is drawn with a color tint. The game recolored the picture again on every frame for every such creature, which cost about 2.4 ms per creature per frame. With Frost Totems freezing most of a wave and Rails hitting three creatures a shot, a bonus wave spent most of each frame recoloring. Now each creature picture is recolored once per tint and the copy is reused. The player sees the same colors.

## Files
| File here | Goes to | Edits |
|---|---|---|
| `CanvasBattleEngine.ts.edits.txt` | `src/game/CanvasBattleEngine.ts` | 2: the tint cache above `drawCreatureSprite`, and its use inside it |

## Tested
- Lint and build pass on eee5484 with the edits applied.
- Speed (headless Chrome, W3-L4 Expert, 2x, strong Rail and Frost defense; software drawing, so trust the before/after ratio): bonus 3 at full speed went from 95th-percentile frame 183 ms to 16.7 ms, frames over 50 ms from 292 to 1; the last regular wave from 67 ms to 16.8 ms. With the CPU slowed 4x and 6x (Chromebook-like) it is 4 to 7 times better but still about 10 to 15 frames a second in bonus 3.
- Look: each of the four tints drawn the old way and the new way on the Mist Stalker sprite: average difference under 1 on a 0 to 255 scale (largest on outline edge pixels).

## Not done yet (next steps if Chromebooks still stutter)
- Lightning arcs use shadowBlur (replace with a wider see-through stroke; no visible change).
- Particles save and restore the canvas each (drop that; no visible change).
- A "Low graphics" setting (fewer explosions and particles) for slow devices.
