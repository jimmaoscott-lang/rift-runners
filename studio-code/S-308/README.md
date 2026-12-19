# S-308: Hangar Nine battle orders and scout reports

Written and tested by Claude (Dec 19, 2026) on a scratch copy of the Studio. Base: Studio a0a78ae with S-302, S-303, S-306 and S-307.

## What it adds
- 48 battle orders from [docs/W6-L2-ORDERS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W6-L2-ORDERS.md), keys from `tools/battle-orders/w6l2_orders.py`.
- Six scout reports (Waves 2 to 7), each with its own question; the cards a student sees (before Waves 2, 4 and 6) ask three different kinds. Answer words jet (Jet Trooper) and tank (Riot Mech) join the list. With S-302 these are the first cards with the bonus.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `battleOrders.ts.edits.txt` | src/data/battleOrders.ts, 2 blocks |
| `scoutReports.ts.edits.txt` | src/data/scoutReports.ts, 2 blocks |

Do not copy `S-308.patch`.

## Tests (scratch copy)
- `s306_308.test.mts`: 48 orders, key in the text and choices not; each report's answer right for its own question on the main and Easy waves. Browser `w6l2_play.py`: the bonus card at both sizes (dare, Keep, Hide, Look back, one more chance, pay).
