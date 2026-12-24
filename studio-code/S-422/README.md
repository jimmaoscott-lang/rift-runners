# S-422: Shifting Sands scout reports

Written and tested by Claude (Dec 24, 2026) on a scratch copy of the Studio. Base: Studio 1e670fa with S-415, S-416, S-420 and S-421.

## What it adds
- Six scout reports with a cause and effect question each. They are true on all three wave lists.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `scoutReports.ts.edits.txt` | src/data/scoutReports.ts, 2 blocks |

Do not copy `S-422.patch`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files. They apply on Studio 1e670fa in every order with S-404, S-412 and S-414. S-413 must be built before S-416.
- See S-420. The test checks each report against the waves of every difficulty.
- Not tested: a real mic, audio by ear, a Chromebook.
