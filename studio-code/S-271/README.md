# S-271: Charger Ridge battle orders and scout reports

Written and tested by Claude (Dec 17, 2026) on a scratch copy of the Studio at 0ae08ce with every earlier W5-L4 prompt applied (the S-270 state). Nothing was pushed to the Studio.

## What it adds
- 48 battle orders (w5d01 to w5d48) and six scout reports (w5u02 to w5u07). Text source: `docs/W5-L4-ORDERS.md`. The scout card knows the rock beast and the hound pack.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `battleOrders.ts.edits.txt` | 2 FIND and REPLACE blocks |
| `scoutReports.ts.edits.txt` | 2 FIND and REPLACE blocks |

Do not copy the `.patch` or the test files. They are for Claude's checks.

## Tests (scratch copy)
- Lint passes. `s271.test.mts` 5 of 5 (run with `CLIPS=1` after S-267, when every word has a clip).
- Browser: scout card before Wave 3, Battle Order before Wave 4, console clean.
