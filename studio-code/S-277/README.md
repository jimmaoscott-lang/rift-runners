# S-277: Titan Forge battle orders and the Rift Seal

Written and tested by Claude (Dec 17, 2026) on a scratch copy of the Studio. Nothing was pushed to the Studio. Base: Studio 60ffa0c with S-276 applied.

## What it adds
- 40 battle orders (W5_L5_BATTLE_ORDERS) and the World 5 Seal "The Forge Went Dark" (4, 7 and 10 sentences). Text: docs/W5-L5-ORDERS-AND-SEAL.md.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `battleOrders.ts.edits.txt` | 2 FIND and REPLACE blocks |
| `riftSeal.ts.edits.txt` | 2 FIND and REPLACE blocks |

Do not copy the `.patch` or the test files. They are for Claude's checks.

## Tests (scratch copy)
- Lint and build pass. `s277.test.mts` 8 of 8 (with CLIPS=1 only `heart` is missing until S-278). Word checker on the orders, Seal and choice words: 0 flags.
