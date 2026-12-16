# S-257: Obsidian Hall battle orders and scout reports

Written and tested by Claude (December 16, 2026) on a scratch copy of the Studio at d79e5bf with S-253, S-255 and S-256 applied. Nothing was pushed to the Studio.

## What it adds
- 48 battle orders (w5c01 to w5c48) and six scout reports (w5t02 to w5t07). Text source: `docs/W5-L3-ORDERS.md`.
- The scout card knows the knight and the shade.
- No new recordings beyond S-254.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `battleOrders.ts.edits.txt` | 2 FIND and REPLACE blocks |
| `scoutReports.ts.edits.txt` | 2 FIND and REPLACE blocks |

## Tests (scratch copy)
- Lint passes. `s257.test.mts` 5 of 5 (run with CLIPS=1 after S-254).
- Browser play: scout card before Wave 3, Battle Order before Wave 4, console clean.
