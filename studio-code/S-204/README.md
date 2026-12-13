# S-204: the Eel Strike, the Pirate Wraith and the Leviathan (W4-L5 creatures)

Written and tested by Claude (December 13, 2026) on a scratch copy of the Studio at ae13bf5 (S-201 and S-202 synced). Nothing was pushed to the Studio. Scripts: `tools/studio-tests/w4l5/s204_patch.py` (makes the change), `s204_game.py` (browser test).

## What it adds
- **Eel Strike** (150 health, speed 2.2, slow resist 0.3, anchor 2, shards 5, hit 10, size 1.0). It **leaps a Stone Golem** (never held) and **a Spike Pit** (no damage). It does not leap the Poison Fog or a Gravity Snare. Flag: `leapsTraps`.
- **Pirate Wraith** (the planned numbers: 190 health, speed 1.6, flies, arrow resist 0.4, camo, anchor 2, shards 6, hit 18). **On Easy it is visible and shootable with no Lens** (a faint shimmer in the game); Normal and up it is camo as usual. Flag: `camoEasyVisible` (Mr. Scott, Dec 13).
- **The Leviathan** (boss: 1,600 health (plan 3,200), speed 0.5, armor 0.5, fire resist 0.3, slow resist 0.6, gravity resist 0.95, anchor 14, shards 90, hit 18, size 1.6). **A Golem can never hold it** (`noHold`). **Deep Call:** under 66% and under 33% of its health it calls 3 Eel Strikes beside it, on its own road (`LEVIATHAN_RULES` in level1.ts, read by the game and the Balance Lab).
- Intel cards in English and Spanish for all three; Test Plan Intel entries; the boss title ("THE LEVIATHAN FALLS!") and a "DEEP CALL!" pop-up; drawn sizes (Eel Strike 70 tall, Pirate Wraith 84, Leviathan 144 like the Wyrm).
- Nothing uses them yet: no level lists them until S-206 (the waves).

## Sprites (the one step AI Studio finishes)
`sprites.ts.edits.txt` points the keys `eelstrike`, `piratewraith` and `leviathan` at **stand-in pictures** (the Tide Runner, the Gale Wraith, the Frostfang Wyrm) so the code builds and tests. AI Studio copies the edits, then points the three keys at the banked art from `docs/ART-LIST-W4.md` (Level 5).

## Files (copy exactly; each FIND appears once)
| File | Edits |
|---|---|
| `level1.ts.edits.txt` | 4 |
| `CanvasBattleEngine.ts.edits.txt` | 9 |
| `sim.ts.edits.txt` | 5 |
| `sprites.ts.edits.txt` | 2 (stand-in paths, see above) |
| `intel.ts.edits.txt`, `testPlans.ts.edits.txt` | 1 each |
| `S-204.patch` | reference diff |
| `s204.test.ts` | Claude's test, not copied into the Studio |

## Tests (scratch copy)
- Lint and build pass. `s204.test.ts` 7 of 7 (numbers equal the plan except the Leviathan's health; Intel; Spike Pit and Golem in the Lab; Easy and Normal camo in the Lab; Deep Call gives 1 boss + 6 eel kills; no earlier level lists the new creatures).
- Browser (`s204_game.py`) at 1366 x 768 and 1093 x 614: 10 of 10. In the real engine: the Spike Pit hurts a Tide Runner (16 in 2 s) and an Eel Strike takes 0; a Golem holds a Reef Crab and not an Eel Strike or the Leviathan; Deep Call 0, 3 (once), 3, 6 (once) eels on the Leviathan's road; camo on Normal, a Lens ring reveals it, Easy shoots it with no Lens; no console errors apart from the speech worker.
- The applied edits equal the tested copy (`apply_edits_check.py`).

## Not tested
- The banked pictures, the Easy shimmer look and the Deep Call pop-up on a real screen (Claude checks at stage 6).
