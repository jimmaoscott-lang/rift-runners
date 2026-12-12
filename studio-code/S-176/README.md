# S-176: Siren Reef battle orders

Written and tested by Claude (December 12, 2026) on f1bfa47 plus S-175.

## What it adds
- 48 battle orders for W4-L3 (`W4_L3_BATTLE_ORDERS`, ids `w4c01` to `w4c48`), text exactly as in `docs/W4-L3-ORDERS.md`, and the level's entry in `BATTLE_ORDER_BANKS`. Four order cards on a 7-wave level (before Waves 3, 4, 6 and 7), the same rule as The Mirror Shoals.
- Keys and choices from `tools/battle-orders/w4l3_orders.py`. `tools/word_plan/check_passages.py`: 0 flags on the orders (122 words) and on the keys and choices (82 words). No order says crab, lurker, siren, runner or gun.
- New clips the orders need beyond the word list: bunch, came, flag, from, go, hunt, lob, many, my, once, quick, weak (12).

## Files
| File | Edits |
|---|---|
| `battleOrders.ts.edits.txt` | 1 |
| `S-176.patch` | reference diff |
| `s176.test.ts` | Claude's test (run with `ORDERS_DOC=docs/W4-L3-ORDERS.md`) |

## Tests
- Lint and build pass; `s176.test.ts` 5 of 5; earlier banks unchanged.
