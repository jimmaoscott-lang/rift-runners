# S-332: Storm Gantry battle orders and scout reports

Written and tested by Claude (Dec 20, 2026) on a scratch copy of the Studio. Base: Studio 8e2a4af with S-326, S-327, S-330 and S-331.

## What it adds
- **48 battle orders** from `docs/W6-L4-ORDERS.md` (made by `tools/battle-orders/w6l4_orders.py --ts`), checked decodable for W6-L4. Cards call the Airship "the airship", the Hornet Drone "the hornet", the Missile Silo "the silo", the Rift Anchor "the storm rod" or "the rod", the level "the gantry" or "the base". No card says gun, tower, mech or missile.
- **Six scout reports** (Waves 2 to 7), each with its own question; the cards before Waves 2, 4 and 6 ask three different kinds. Answer words: jet, bot, tank, ray, brute, airship, hornet. `airship` and `hornet` join the answer-word list.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `battleOrders.ts.edits.txt` | src/data/battleOrders.ts, 2 blocks |
| `scoutReports.ts.edits.txt` | src/data/scoutReports.ts, 2 blocks |

Do not copy `S-332.patch`.

## Tests (scratch copy)
- `s330_332.test.mts`: 48 orders, the key in each text and the choices not, no id shared with another level; each report's answer is right on the main and Easy waves, no question kind twice in a row; reports before Waves 2, 4 and 6 with the bonus on.
- Browser `w6l4_play.py`: the Wave 2 report, Hide (+27 bonus), "What will the storm brute follow?" with airship, hornet and jet, a miss shows Look back, right on the second chance pays 62 (mic); a Battle Order before Wave 3.
