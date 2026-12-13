# S-210: Mr. Scott's Expert win as the Lab's saved plan, and one east Lens for the robot

Written and tested by Claude (December 13, 2026) on a scratch copy of the Studio at 46316dc plus S-208 and S-209. Nothing was pushed to the Studio.

## What it changes (Lab only)
1. **Saved plan** (`src/balance/bestKnownPlans.ts`, whole file): the list was empty. It now holds Mr. Scott's Expert win on The Leviathan Deep. Test Plans check 21 ("Best known plan") runs it on 8 seeds and prints its wins and Anchor beside the robot's best plan. Ten towers: two Harpoons west and a Laser, two Harpoons and one Sentinel Lens east at Wave 1; a west Laser at Wave 2; upgrades with the Harpoons nearest the Anchor first; two Frost Totems before Wave 7 and a Tide Mortar before Wave 8 (he bought them before Waves 9 and 11; the Lab's game ends sooner). Every spot passes the Lab's placement check.
2. **One Lens per hidden road** (`src/balance/bot.ts`): on roads that never meet, the robot bought one Lens per road. It now buys one per road that hidden creatures walk (on W4-L5 the Pirate Wraiths use only the east road, so one Lens), and places it on that road's side. Only levels with `separateRoads` (W4-L5 today) are affected.

## Files
| File | What to do |
|---|---|
| `bestKnownPlans.ts` | copy over `src/balance/bestKnownPlans.ts` whole |
| `bot.ts.edits.txt` | 5 edits: a new `camoRoadSides` function above `detectorTypes`, the two detector counts, the Lens side |
| `S-210.patch` | reference diff |

## Tests (scratch copy)
- Lint and build pass.
- The saved plan at Expert 0.20: 5 of 8 wins, Anchor 4.6 of 20 on average. At 0.17: 8 of 8, Anchor 16.
- Robot best plan on W4-L5 Expert, seed 101: 2 Lenses (one each side) before, 1 Lens on the east side after.
