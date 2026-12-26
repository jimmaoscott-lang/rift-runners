# S-471: Null Field scout reports

Written and tested by Claude (Dec 26, 2026) on a scratch copy of the Studio. Base: Studio 9656c90 with S-470.

## What it adds
- Six scout reports with an inference question each. A level with seven waves opens a report before Waves 2, 4 and 6 (battle orders open before 3, 5 and 7), so the three reports about a new creature or tower's weakness sit there. The others wait in the list.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `scoutReports.ts.edits.txt` | src/data/scoutReports.ts, 1 block |

Do not copy `S-471.patch` or `s469_471.test.mts`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files.
- `s469_471.test.mts`: 9 of 9. The pictures match the waves on both wave lists, and the creature a report names is in its wave on Easy too.
