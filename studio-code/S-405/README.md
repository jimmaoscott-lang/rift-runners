# S-405: Gamma Ray and Crystal Spider clean-up

Written and tested by Claude (Dec 23, 2026) on a scratch copy of the Studio. Base: Studio bd431ac (S-403 built).

## What it changes
- The Gamma Ray's own hit no longer blinks the creature white. The ray and the steady glow show the hit.
- The glow shows one damage number about once a second. Before, Core Ray showed 6 or 7 a second on each creature. The harm is the same.
- A beaten Crystal Spider has no burst of light, so its clear chips can be seen.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `CanvasBattleEngine.ts.edits.txt` | src/game/CanvasBattleEngine.ts, 3 blocks |

Do not copy `S-405.patch`.

## Tests (scratch copy)
- Lint and build pass. The edit file applied to bd431ac gives exactly the tested file.
- `s400_402.test.mts` 7 of 7; `w7l3_play.py` 35 of 35 at 1366 x 768 and part b 13 of 13 at 1093 x 614; Rune Hall part b 14 of 14.
- `tools/studio-tests/w7l3/s403_looks.py`: white blinks from the ray 0 a second (8 before, four Core Rays at 2x).
- Damage a second is unchanged: 14 at Level 1, 42 with Core Ray.
- Not tested: a Chromebook.
