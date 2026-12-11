# S-167: The Mirror Shoals battle orders

Written and tested by Claude (December 11, 2026) on c5ed3b8 plus S-166.

## What it adds
- 48 battle orders for W4-L2 (`W4_L2_BATTLE_ORDERS`, ids `w4b01` to `w4b48`), text exactly as in `docs/W4-L2-ORDERS.md`, and the level's entry in `BATTLE_ORDER_BANKS`. Four order cards on a 7-wave level (before Waves 3, 4, 6 and 7), the same rule as Saltglass Shore.
- `tools/check_passages.py`: 0 flags on the orders (115 words) and on the keys and choices (72 words). No order says crab or lurker.
- New clips the orders need: all, be, come, crow, flock, glass, hound, I, or, shine, soak, they (12).

## Files
| File | Edits |
|---|---|
| `battleOrders.ts.edits.txt` | 1 |
| `S-167.patch` | reference diff |
| `s167.test.ts` | Claude's test (run with `ORDERS_DOC=docs/W4-L2-ORDERS.md`) |

## Tests
- Lint and build pass; `s167.test.ts` 4 of 4; earlier banks unchanged.
