# S-453: Rift Edge map, waves and health

Written and tested by Claude (Dec 25, 2026) on a scratch copy of the Studio. Base: Studio 02faa1d with S-452.

## What it adds
- Rift Edge's own map: two rifts, two roads, and the ground where towers may stand (1,381 spots).
- Seven waves (Easy has its own list), 820 start crystals, health, and every tower up to the Photon Cannon. No specialty is locked.
- The Rift label sits to the right of the first road. The Rift Anchor badge sits up and to the left of the lamp.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `buildGround.ts.edits.txt` | src/data/buildGround.ts, 1 block |
| `CanvasBattleEngine.ts.edits.txt` | src/game/CanvasBattleEngine.ts, 2 blocks |
| `level1.ts.edits.txt` | src/data/level1.ts, 2 blocks |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 1 block |

Do not copy `S-453.patch`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files.
- The built level against the Lab draft it came from: 64 battles, 0 different.
- The game, the Lab and the map tool allow the same 1,381 tower spots: 0 differ.
- Smart plans on Expert, 40 fresh rolls: A 39, C (no Photon Cannon) 36, E (no Ion Beam) 38. The careless plan wins Normal 1 of 40.
- Headless Chrome, `w8l1_world_play.py` part a: 19 of 19. Both labels are clear at all four window sizes.
- Not tested: a Chromebook.
