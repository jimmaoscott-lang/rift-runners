# S-374: Vault Gate map, waves and health

Written and tested by Claude (Dec 22, 2026) on a scratch copy of the Studio. Base: Studio 8f84675 with the Vault Gate code prompts before this one (S-368, S-369, S-373, S-374, S-375, in that order; S-370 to S-372 are audio only).

## What it adds
- The traced map with a west road and an east road that join, 738 tower spots, no tower on water.
- Seven waves; Easy has its own list. Health 0.20 / 0.30 / 0.36 / 0.32, 760 start crystals. Drone Swarm opens.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `buildGround.ts.edits.txt` | src/data/buildGround.ts, 1 block |
| `level1.ts.edits.txt` | src/data/level1.ts, 2 blocks |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 1 block |

Do not copy `S-374.patch`.

## Tests (scratch copy)
- Lint and build pass. The edit files of all five folders applied in order to 8f84675 give exactly the tested files.
- Lab on the built level: plan A wins 8 of 8 on every difficulty (Expert Anchor 19.5 of 20); a plan with no Chrono Tower wins Expert 8 of 8; the ground-hold check passes on all 13 walls. All equal stage 1b.
- Browser `tools/studio-tests/w7l1/w7l1_play.py` 29 of 29 at both sizes, console clean (parts a, b, c, after S-375). Overlord Spire 36 of 36, Storm Gantry 31 of 31.
- Not tested: a real mic, audio by ear, a Chromebook.
