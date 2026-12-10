# S-149: Stormspire Keep's battle orders and the Rift Seal text and rules

Written and tested by Claude (December 10, 2026) on a scratch copy of the Studio at 7f01bb1. Nothing was pushed to the Studio. Data and rules only: nothing a student sees changes until S-153 builds the Seal screen, except that Stormspire Keep's battle orders now come from its own bank.

## Files
| File | Goes to | What it is |
|---|---|---|
| `battleOrders.ts` | `src/data/battleOrders.ts` (replace the whole file) | Everything S-146 had, plus Stormspire Keep's own bank of 47 orders: 34 boss orders (`W3_BOSS_ORDERS`) and 13 reused Silver Crown orders. `BATTLE_ORDER_BANKS['w3-l6']` now points at it. The Silver Crown's bank and every rule are unchanged |
| `riftSeal.ts` | `src/data/riftSeal.ts` (new, copy whole) | "The Rift Froze" in three lengths (short 19 words, normal 40, long 59), the tap check for each length, the pay (90 read aloud, 60 tapped, 18 with help), the 75% line and `riftSealDue` |
| `s149.test.ts` | not copied into the Studio | Claude's test |

## Changes from the brief (Claude's reading call)
- Reused Silver Crown orders: the brief's list held two that name a bridge (34 and 41). This map has no bridge, so 27 and 38 took their place. The 13 are 2, 3, 9, 11, 13, 14, 20, 26, 27, 28, 36, 38, 44 of `docs/W3-ORDERS-AND-SEAL.md` section 1.
- The Seal's gate in the battle engine (the Final Wave waits for the Seal) moved to S-153, so the game can never wait for a Seal screen that is not built yet.

## Tests (scratch copy of 7f01bb1)
- Lint passes. `s149.test.ts`: 9 of 9. Every order's key is a word in the order and its two wrong choices are not; the boss orders equal the doc in order; the 47 ids are unique; the Silver Crown's bank is unchanged (48 orders); every word has a clip or is one of the 10 new ones; order timing and pay are unchanged; the Seal's three lengths have 3, 5 and 6 sentences and 19, 40 and 59 words; each tap check's key is in its sentence; pay is 90, 60 and 18; `riftSealDue` is true only between waves with locks full and 6 waves done, on W3-L6 only.
- `tools/check_passages.py` on the orders and the Seal: 0 flags.
- New clips the chosen text needs: boss, pass, ran, shrank, was, we, went, where, white, witch (S-150).

## Not tested
- The orders on a real card in the game (the card is S-146's and is unchanged).
