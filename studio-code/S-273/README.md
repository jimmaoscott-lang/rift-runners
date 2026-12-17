# S-273: Charger Ridge Expert health 0.17

Written and tested by Claude (Dec 17, 2026) on a scratch copy of the Studio at 3540788. Nothing was pushed to the Studio.

## Why
Mr. Scott played Charger Ridge on Expert and kept the Anchor at 20/20 into the bonus waves. With the Expert health dial at 130% it felt right (Dec 17). 0.13 x 1.30 = 0.17.

## Files
| File | What to do |
|---|---|
| `level1.ts.edits.txt` | 1 FIND and REPLACE block (W5-L4 Expert health only) |

## Tests
Lint and build pass with S-274. Lab on the built level (robot, 2 seeds, with S-274): Expert 0.17, the best plan wins 100% with about half the Anchor left; winning plans 1% (0.13: 23%). Easy, Normal and Hard unchanged.
