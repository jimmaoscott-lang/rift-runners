# S-209: The Balance Lab aims the Harpoon Gun like the game

Written and tested by Claude (December 13, 2026) on a scratch copy of the Studio at 46316dc plus S-208. Nothing was pushed to the Studio.

## What it changes (Lab only; the game is unchanged)
The game starts only the Rail Turret on "Strongest" (`CanvasBattleEngine.ts`: `type === 'rail' ? 'strong' : 'first'`). The Lab tested the tower's behavior instead, and the Harpoon Gun shares the Rail's behavior, so every Lab Harpoon shot at the strongest creature while Eel Strikes and Mirror Crabs ran past. Now the Lab tests the tower type, the same as the game.

## Files
| File | What to do |
|---|---|
| `sim.ts.edits.txt` | 1 edit: the default target in `simulateBattle`'s tower setup |
| `bot.ts.edits.txt` | 5 edits: the robot's default target (two plan builders), two mutation lines, one added-tower line |
| `S-209.patch` | reference diff |

## Tests (scratch copy)
- Lint and build pass.
- Mr. Scott's Expert plan on W4-L5 (8 seeds): at 0.17, 0 of 8 wins before, 8 of 8 after; at 0.20, 0 of 8 before, 5 of 8 after. That matches his real wins.
- W4-L5 Expert winning plans at 0.115: 30% (Test 101) to 44%, best plan 100 / 99.
- Only levels that offer the Harpoon Gun (World 4) move. Locked cells stay locked.
