# S-454: Rift Edge scout reports

Written and tested by Claude (Dec 25, 2026) on a scratch copy of the Studio. Base: Studio 02faa1d with S-453.

## What it adds
- A scout report before Waves 2 to 7. Each leaves one thing unsaid, and its question asks the student to work it out from the clues.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `scoutReports.ts.edits.txt` | src/data/scoutReports.ts, 2 blocks |

Do not copy `S-454.patch` or `s452_454.test.mts`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files.
- `s452_454.test.mts`: 7 of 7. The pictures match the waves on both wave lists, and every "one or two" is true on every difficulty.
- Headless Chrome, `w8l1_world_play.py` part c: 6 of 6 at 1366 x 768 and 1093 x 614.
