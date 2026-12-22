# S-360: Overlord Spire battle orders and Rift Seal

Written and tested by Claude (Dec 22, 2026) on a scratch copy of the Studio. Base: Studio d98aaf4 with S-359.

## What it adds
- **48 battle orders** (`W6_L5_BATTLE_ORDERS`, ids w6e01 to w6e48), each with a key word and two tap choices, 5 drawn a battle.
- **The World 6 Rift Seal, "The Fortress Went Dark"**, in three lengths (40, 78 and 111 words) with its tap checks.
- Source text: `docs/W6-L5-ORDERS-AND-SEAL.md`; the orders come from `tools/battle-orders/w6l5_orders.py`.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `battleOrders.ts.edits.txt` | src/data/battleOrders.ts, 2 blocks |
| `riftSeal.ts.edits.txt` | src/data/riftSeal.ts, 1 block |

Do not copy `S-360.patch` or `s359_360.test.mts`.

## Tests (scratch copy)
- Lint and build pass after each prompt. The edit files of S-359, S-360, S-362, S-363 and S-364 applied in order to d98aaf4 give exactly the tested files.
- `s359_360.test.mts` 8 of 9; the ninth (`CLIPS=1`, every card word has a clip) names exactly the 5 words S-361 records. The word checker shows 0 flags.
