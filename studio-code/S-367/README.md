# S-367: the Overlord's shell ring brightens at most once a second

Written and tested by Claude (Dec 22, 2026). Base: Studio 68072c6 (S-362 to S-366). Drawing only.

## Why
S-365 lets the ring start a new brightening as soon as the last one ends. With 10 Archers and 4 Harpoon Guns on the Overlord that is 2 a second, and 4.2 a second at 2x battle speed. That reads as flicker. It also happened in calm motion.

## What it changes
- The ring brightens softly at most once a second of real time, at any battle speed, however many towers hit it.
- In calm motion the ring stays steady.
- No damage, health, timing or target changes.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `CanvasBattleEngine.ts.edits.txt` | src/game/CanvasBattleEngine.ts, 2 blocks |

## Tests (scratch copy)
Lint and build pass. `tools/studio-tests/w6l5/s365_looks.py` part r: 1.0 a second at 1x and at 2x, 0 in calm motion. `w6l5_play.py` part b (the boss) 7 of 7 at 1366 x 768 and 1093 x 614.
