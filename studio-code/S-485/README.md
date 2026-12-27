# S-485: Hydra Pools scout reports

Written and tested by Claude (Dec 27, 2026) on a scratch copy of the Studio. Base: Studio 7ba812d with S-484.

## What it adds
- Six scout reports with an inference question each. Each holds a spoken line. A level with seven waves opens a report before Waves 2, 4 and 6, so the three a student needs most sit there.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `scoutReports.ts.edits.txt` | src/data/scoutReports.ts, 1 block |

Do not copy `S-485.patch` or `s483_485.test.mts`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files.
- `s483_485.test.mts`: 8 of 8. The pictures match the waves on both wave lists, and the creature a report names is in its wave on Easy too. After the new pictures are in, run it with ART=1.
- Headless Chrome, part c: 6 of 6 at 1366 x 768 and 1093 x 614.
