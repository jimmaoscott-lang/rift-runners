# S-318: Cloud Deck battle orders and scout reports

Written and tested by Claude (Dec 20, 2026) on a scratch copy of the Studio. Base: Studio db307c4 with S-312 to S-317.

## What it adds
- **48 battle orders** from `docs/W6-L3-ORDERS.md` (checked decodable for W6-L3; keys and tap choices from `tools/battle-orders/w6l3_orders.py`). Names on the cards: the Cloud Ray is "the ray", the Storm Mech "the storm brute", the Radar Tower "the radar", the level "the base" (never "deck"), the Rift Anchor "the beacon".
- **Six scout reports** with their own questions, World 6 rules: no two in a row ask the same kind, the cards a student sees (before Waves 2, 4 and 6) ask three different kinds, 4 to 6 creatures in 2 to 4 sentences. The scout report bonus is on.
- The answer word "ray" joins the answer list. "brute" already names the World 4 Barnacle Brute there; nothing reads that list (the pictures come from each report's own list), so it is left as it is.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `battleOrders.ts.edits.txt` | src/data/battleOrders.ts, 2 blocks |
| `scoutReports.ts.edits.txt` | src/data/scoutReports.ts, 2 blocks |

Do not copy `S-318.patch`.

## Tests (scratch copy)
- `s316_318.test.mts`: every key in its order and no choice in it; each scout answer is right for its own question on the main and Easy waves.
- Browser `w6l3_play.py`: the Wave 2 report, Hide, a miss, Look back, the pay, then a Battle Order before Wave 3.
