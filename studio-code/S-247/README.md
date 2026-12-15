# S-247: Lava Steps battle orders and scout reports

Written and tested by Claude (December 15, 2026) on a scratch copy of the Studio at ddc9d71 with S-246 applied. Nothing was pushed to the Studio.

## What it adds
- 48 battle orders for `w5-l2` (battleOrders.ts).
- Six scout reports, one for each of Waves 2 to 7 (new file `src/data/scoutReports.ts`). The card that shows them is S-250.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `battleOrders.ts.edits.txt` | 3 FIND and REPLACE blocks |
| `scoutReports.ts` | New file: copy whole to `src/data/scoutReports.ts` |

## Tests (scratch copy)
- Lint passes. `s247.test.mts` 4 of 4: every order holds its hidden word, and all six reports match the traced waves on Normal and Easy.
