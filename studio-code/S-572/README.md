# S-572: battle minutes stop while the tab is hidden

Written and tested by Claude (December 29, 2026) on a scratch copy of the Studio at d1d4f74. Nothing was pushed to the Studio.

**Why:** a battle left open in another tab counted as play. One of Mr. Scott's records shows 180 minutes, the cap (Test 218, problem 5). A teacher page that shows minutes would be wrong.

| File | What it does |
|---|---|
| `teacherReport.ts.edits.txt` | Five edits in `src/lib/teacherReport.ts`. The clock leaves out time when the tab is hidden, and time when the computer slept. Nothing else in the record changes |
| `s572.test.mts` | The unit check: 8 of 8 with the edits in, 3 of 8 on today's build |

Also checked: the older record tests (S-217, S-221, S-264, S-265, S-302) give the same results before and after; lint; build. A battle left open on a tab that is showing still counts.
