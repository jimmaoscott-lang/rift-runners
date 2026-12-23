# S-387: Rune Hall map, waves and health

Written and tested by Claude (Dec 23, 2026) on a scratch copy of the Studio. Base: Studio 0c465c4 with the Rune Hall code prompts before this one (S-381, S-382, S-386, S-387, S-388, in that order; S-383 to S-385 are audio only).

## What it adds
- The traced map: a west door and a north door, two roads that cross once and join for the end. No tower on the roads, the seven rune stones or the sunken floor.
- Seven waves, and a separate list for Easy. 760 start crystals. Health Easy 0.22, Normal 0.26, Hard 0.30, Expert 0.40, with 10% more creatures on Expert.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `buildGround.ts.edits.txt` | src/data/buildGround.ts, 1 block |
| `level1.ts.edits.txt` | src/data/level1.ts, 2 blocks |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 1 block |

Do not copy `S-387.patch`.

## Tests (scratch copy)
- Lint and build pass. The edit files of all five folders applied in order to 0c465c4 give exactly the tested files.
- Balance Lab on the built level: plan A wins 8 of 8 on Easy, Normal and Hard and 6 of 8 on Expert (32 of 40 on fresh rolls); plan C, with no Arc Lance, wins Expert 8 of 8 (38 of 40).
- `tools/studio-tests/w7l2/w7l2_play.py` part a, 18 of 18 at both screen sizes.
- Not tested: a real mic, audio by ear, a Chromebook.
