# S-507: Blackout Hollow scout reports

Written and tested by Claude (Dec 27, 2026) on a scratch copy of the Studio. Base: Studio 0f2983e with S-506.

## What it adds
- Six reports with inference questions, for Waves 2 to 7. The ones before Waves 2, 4 and 6 open.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `scoutReports.ts.edits.txt` | src/data/scoutReports.ts, 1 block |

Do not copy `S-507.patch` or `s505_507.test.mts`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files.
- `s505_507.test.mts`: 8 of 8.
- Headless Chrome part c: 6 of 6 at both sizes.
