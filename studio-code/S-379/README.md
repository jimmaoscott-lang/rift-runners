# S-379: the Chrono Tower's specks drift slowly

Written and tested by Claude (Dec 22, 2026). Base: Studio ffe90cd (S-377, S-378 and S-373 to S-376). Drawing only.

## Why
S-376 asked for tiny specks that drift slowly down around a slowed creature. The built specks use the creature's walking clock, so each one fell and faded 3 times a second, and 6 times a second at 2x battle speed. That reads as flicker.

## What it changes
- Gold specks take about 2.4 seconds to fall, and rust flecks about 1.8 seconds, at any battle speed.
- Each creature keeps its own fixed starting point, so a pack does not move in step.
- Nothing else changes. Calm motion still shows no specks.

## Files (copy exactly; the FIND appears once)
| File | What to do |
|---|---|
| `CanvasBattleEngine.ts.edits.txt` | src/game/CanvasBattleEngine.ts, 1 block |

## Tests (scratch copy)
Lint and build pass. `tools/studio-tests/w7l1/s376_looks.py` part s, 4 of 4 at 1366 x 768 and 1093 x 614: 0.4 to 0.6 falls a second at 1x and 2x, 0 in calm motion. `w7l1_play.py` part b 8 of 8.
