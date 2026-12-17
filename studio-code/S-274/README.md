# S-274: a charging Rock Charger is always zapped by a Shock Trap

Written and tested by Claude (Dec 17, 2026) on a scratch copy of the Studio at 3540788. Nothing was pushed to the Studio.

## Why
Mr. Scott (Dec 17): the Shock Trap does not stop the charge. The stun does end the sprint, but the trap zaps only once every 4 seconds for everything in it. When a hound pack walks in first, the trap spends its zap on the hounds and a Rock Charger sprinting in behind them runs straight through. Now a charging beast that runs onto the trap is zapped at once, even while the trap waits; the wait is not reset, so everything else is zapped on the usual 4 second beat.

## Files
| File | What to do |
|---|---|
| `CanvasBattleEngine.ts.edits.txt` | 1 FIND and REPLACE block (the Shock Trap block) |
| `sim.ts.edits.txt` | 1 FIND and REPLACE block (the Balance Lab does the same) |

## Tests
Lint and build pass. Lab, Charger Ridge Expert, robot, 2 seeds: at 0.17 the best plan keeps 48% of the Anchor with S-274 (41% without); at 0.13 no real change (23% vs 22% winning plans). The trap helps against chargers without making the level easy.
