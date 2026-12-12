# S-188: Barnacle Wreck battle orders

Written and tested by Claude (December 12, 2026) on 19b5501 plus S-186.

## What it adds
- 48 battle orders for W4-L4 (`W4_L4_BATTLE_ORDERS`, ids `w4d01` to `w4d48`), text exactly as in `docs/W4-L4-ORDERS.md`, and the level's entry in `BATTLE_ORDER_BANKS`. Four order cards on a 7-wave level (before Waves 3, 4, 6 and 7), the same rule as Siren Reef.
- Keys and choices from `tools/battle-orders/w4l4_orders.py`. `tools/word_plan/check_passages.py`: 0 flags on the orders (135 distinct words) and on the keys and choices (105 words). No order says crab, lurker, siren, runner, jelly, drifter, stalker, barnacle, poison or gun.
- Order clips needed beyond the level's word list (18): an, bell, by, crack, drag, drop, eye, fled, glow, has, hook, hull, kept, mast, melt, shift, treat, what.

## Files
| File | Edits |
|---|---|
| `battleOrders.ts.edits.txt` | 1 |
| `S-188.patch` | reference diff |
| `s188.test.ts` | Claude's test (run with `ORDERS_DOC=docs/W4-L4-ORDERS.md`; add `CLIPS=1` after the clips to require a clip for every order word) |

## Tests
- Lint and build pass; `s188.test.ts` 5 of 5; earlier banks unchanged.
