# S-484: Hydra Pools map, waves and health

Written and tested by Claude (Dec 27, 2026) on a scratch copy of the Studio. Base: Studio 7ba812d with S-483.

## What it adds
- The painted map, the traced road round the pool, the ground where towers may stand, seven waves with an Easy list of their own, and health 0.28 / 0.42 / 0.56 / 0.56.
- The Rift label sits on the rock beside the rift, so it covers no creature.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `CanvasBattleEngine.ts.edits.txt` | src/game/CanvasBattleEngine.ts, 1 block |
| `buildGround.ts.edits.txt` | src/data/buildGround.ts, 1 block |
| `level1.ts.edits.txt` | src/data/level1.ts, 2 blocks |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 1 block |

Do not copy `S-484.patch`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files.
- Built level against the level the health was set on: 64 battles, 0 different. With the hydra's three small ones side by side (S-483) the wins are the same in every cell, also on 40 fresh rolls for six cells.
- The game and the ground map agree on all 1,348 tower spots.
- Ground-hold check on the built level passes: all 30 walls lose 10 of 10. The robot wins 61.9% on Normal (8 seeds; band 60 to 70).
- Headless Chrome, `tools/studio-tests/w8l3/w8l3_world_play.py` part a: 19 of 19 at 1366 x 768 and 1093 x 614. Both labels clear of the road at 1366 x 650 and 1093 x 500 too.
