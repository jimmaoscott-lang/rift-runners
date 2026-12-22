# S-375: Vault Gate scout reports

Written and tested by Claude (Dec 22, 2026) on a scratch copy of the Studio. Base: Studio 8f84675 with the Vault Gate code prompts before this one (S-368, S-369, S-373, S-374, S-375, in that order; S-370 to S-372 are audio only).

## What it adds
- Six reports with cause and effect questions. The text is true on every difficulty, also on the shorter Easy waves.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `scoutReports.ts.edits.txt` | src/data/scoutReports.ts, 2 blocks |

Do not copy `S-375.patch`.

## Tests (scratch copy)
- Lint and build pass. The edit files of all five folders applied in order to 8f84675 give exactly the tested files.
- `s373_375.test.mts` 7 of 7 (kept in S-373); a scout report opened and answered in the browser at both sizes.
- Not tested: a real mic, audio by ear, a Chromebook.
