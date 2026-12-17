# S-272: Anchor count above the Anchor on Charger Ridge

Written and tested by Claude (Dec 17, 2026) on a scratch copy of the Studio at ad7dbb9. Nothing was pushed to the Studio.

## What it fixes
On W5-L4 the Rift Locks bar covers the "Rift Anchor 20/20" badge (hidden at 1093 x 614, half hidden at 1366 x 768). The badge now sits above the Anchor on this level only.

## Files
| File | What to do |
|---|---|
| `CanvasBattleEngine.ts.edits.txt` | 1 FIND and REPLACE block |

## Tests
Lint and build pass. Headless screenshots at 1093 x 614, 1366 x 768 and 1920 x 1080 show the whole badge.
