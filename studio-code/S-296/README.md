# S-296: Swarm Rockets fire three rockets

Written and tested by Claude (Dec 18, 2026) on a scratch copy of Studio e88f2d6. Nothing was pushed to the Studio.

## What it fixes
Mr. Scott found that the Rocket Launcher's Swarm Rockets (specialty A) sent one rocket per shot. Its stats say multi 3, but the Rocket Launcher's firing code ignored them, in the game and in the Balance Lab. Now one shot sends one rocket at each of up to three different creatures (the Drone Bay's rule: with two creatures in range, two rockets; with one, one). Damage per rocket, range, rate and splash are the planned numbers and do not change. The base Rocket Launcher and Bunker Buster still fire one rocket. Rockets in a volley arc a little apart (drawing only).

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `CanvasBattleEngine.ts.edits.txt` | src/game/CanvasBattleEngine.ts, 1 block (the `def.type === 'rocket'` branch) |
| `sim.ts.edits.txt` | src/balance/sim.ts, 1 block (the Ember Cannon branch, which the Lab uses for the Rocket Launcher) |

## Tests (scratch copy)
- Lint and build pass; the edit files applied to e88f2d6 give exactly the tested files (`tools/studio-tests/apply_edits_check.py`).
- Browser `tools/studio-tests/w6l1/s296_rocket.py`: 6 of 6 at 1366 x 768 and at 1093 x 614 (5 creatures give 3 rockets at 3 different creatures, 2 give 2, 1 gives 1, base Rocket and Bunker Buster give 1, console clean).
- Lab: plan A on Skyport Docks Expert 0.22 is identical before and after (8 of 8, Anchor 19.4; it uses no Rocket Launcher). Robot floor, seed 101: Easy 80 to 81, Normal 66 to 69, Hard 14 to 13, Expert 22 to 26 (inside the noise). No level before World 6 can use Swarm Rockets (it opens in W6-L1), so no earlier golden plan can move.
