# S-476: the Photon Spire's chain shows on the pale road

Written and tested by Claude (Dec 27, 2026) on a scratch copy of the Studio. Base: Studio 2cacff6 (S-472 built). It does not matter whether S-473 is on yet.

## What it changes
- A dark brown edge under the center line of the Photon Spire's light, and a center line that fades evenly. Drawing only, in the two "photonspire" parts of one file (normal and calm motion).
- No damage, range, timing, target, sound or word changes.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `CanvasBattleEngine.ts.edits.txt` | src/game/CanvasBattleEngine.ts, 2 blocks |

Do not copy `S-476.patch`.

## Tests (scratch copy, with S-473 on too)
- Lint and build pass. The edit file gives exactly the tested file.
- How well the line stands out on the pale road (contrast, 1 is invisible): 1.5 before, 2.4 to 2.6 after. Calm motion: 1.3 before, 3.3 or more after. On the rock it stays about the same (2.5 to 3.9).
- `s472_looks.py` part p: 14 of 14 at 1366 x 768 and 1093 x 614 (no flash, no shake, a quarter second).
- `w8l2_world_play.py` part b: 17 of 17 at both sizes.
