# S-506: Blackout Hollow map, waves and health

Written and tested by Claude (Dec 27, 2026) on a scratch copy of the Studio. Base: Studio 0f2983e with S-505.

## What it adds
- The traced map, its tower ground, seven waves and Easy's own list, health 0.30 / 0.40 / 0.56 / 0.58, 820 crystals.
- The Rift label sits on the rock beside the rift.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `CanvasBattleEngine.ts.edits.txt` | src/game/CanvasBattleEngine.ts, 1 block |
| `buildGround.ts.edits.txt` | src/data/buildGround.ts, 1 block |
| `level1.ts.edits.txt` | src/data/level1.ts, 2 blocks |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 1 block |

Do not copy `S-506.patch`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files.
- 64 battles the same as the Lab copy the health was set on.
- The game and the ground check agree on every one of 849 spots.
- Headless Chrome parts a and e: 19 of 19 at both sizes.
