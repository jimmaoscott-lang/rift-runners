# S-470: Null Field map, waves and health

Written and tested by Claude (Dec 26, 2026) on a scratch copy of the Studio. Base: Studio 9656c90 with S-469.

## What it adds
- The painted map, the traced road that crosses itself, the ground where towers may stand, seven waves with an Easy list of their own, and health 0.16 / 0.40 / 0.52 / 0.56.
- A road trap may stand on the crossing. The first pass over it is too close to the rift for traps, so without this the game refused most of the crossing. The trap belongs to the second pass and hurts creatures on both. No other level changes.
- The Rift label sits on the rock beside the rift. The Rift Anchor badge sits under the lamp.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `CanvasBattleEngine.ts.edits.txt` | src/game/CanvasBattleEngine.ts, 4 blocks |
| `buildGround.ts.edits.txt` | src/data/buildGround.ts, 1 block |
| `level1.ts.edits.txt` | src/data/level1.ts, 2 blocks |
| `sim.ts.edits.txt` | src/balance/sim.ts, 2 blocks |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 1 block |

Do not copy `S-470.patch`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files.
- Built level against the level the health was set on: 64 battles, 0 different.
- Headless Chrome, `tools/studio-tests/w8l2/w8l2_world_play.py`: a 19 of 19, b 17 of 17, c 6 of 6 at 1366 x 768 and 1093 x 614. Both badges clear of the road at 1366 x 650 and 1093 x 500 too.
- `later_pass.mts`: the crossing rule changes where a trap may go on Null Field only, of 38 levels.
- Ground-hold check on the built level: 56 of 56 lines pass.
