# S-528: Heart of the Rift scout reports

Written and tested by Claude (Dec 29, 2026) on a scratch copy of the Studio. Base: Studio 95635ad with S-527.

## What it adds
- Seven scout report texts (Wave 7 has two). Each says which rift is next, or leaves the clue that tells it.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `scoutReports.ts.edits.txt` | src/data/scoutReports.ts, 1 block |

Do not copy `S-528.patch` or `s526_528.test.mts`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files.
- `s526_528.test.mts`: 7 of 7. Every report names the rift its wave really comes from, on every difficulty.
- Headless Chrome part c: pass at 1366 x 768, 1093 x 614 and 1093 x 500.
