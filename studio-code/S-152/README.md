# S-152: the Flamethrower (Stormspire Keep's new tower)

Written and tested by Claude (December 10, 2026) on a scratch copy of the Studio at 7f01bb1 plus S-149. Nothing was pushed to the Studio. S-152B (the Frost Witch and the Frostfang Wyrm) goes on top of this.

## What it adds
- **Flamethrower**: cost 125, upgrades 85 and 130. Damage 12 / 17.3 / 24, range 4.2 (the shortest in the game), 3 shots a second, splash 2.0. Ground only. Fire (a fire hit stops troll healing for 2 seconds).
- **Blue Flame** (specialty B, 185): damage 37.8, range 4.4, rate 3.2, splash 1.6. **Firestorm** (specialty A) is locked: "Opens in World 4".
- Numbers equal the locked planned data (`plannedDefs.ts`). Only Stormspire Keep lists the tower.
- How it hits: each shot is a short fire shot that lands on its target and hits every ground creature within the splash. Fliers are never aimed at and never burned. The Lab already fights this way (`behavior: 'ember'`), so the game and the Lab agree.
- One helper, `isFlying(creature)`, now answers "is this creature in the air" at all 16 places the engine asked. In S-152 it gives the same answer as before for every creature. S-152B changes it for the Wyrm.

## Files (34 edits; apply in order, copy exactly)
| File | Edits | What |
|---|---|---|
| `level1.ts.edits.txt` | 5 | the tower type, `groundOnly`, the tower order, `DEFENDERS.flame`, Stormspire Keep's tower list and locked specialty |
| `CanvasBattleEngine.ts.edits.txt` | 23 | the `isFlying` helper and its 16 uses, the fire shot (aim, flight, hit, drawing), heights |
| `sprites.ts.edits.txt` | 2 | the banked picture `sprite_flamethrower_1796667916928.jpg` |
| `ellSpanish.ts.edits.txt` | 1 | Spanish name and card text (new lines for the Spanish teacher review) |
| `BattleHUD.tsx.edits.txt` | 1 | the Flamethrower gets the same target-priority buttons as the other shooting towers |
| `testPlans.ts.edits.txt` | 1 | the Lab's default specialty (Blue Flame) |
| `plannedLevels.ts.edits.txt` | 1 | the Power Plan's locked list leaves the Flamethrower out, like the Flak Cannon |
| `S-152.patch` | | the same changes as one patch, for reference |
| `s152-flame.test.ts` | | Claude's test, not copied into the Studio |

Looks marked `S-152 look: AI Studio may restyle` in the engine are placeholders (the flame shot's drawing). AI Studio may restyle them. The rules beside them stay.

## Tests
- Every FIND found once; applying the edits gives the tested files byte for byte. Lint passes.
- `s152-flame.test.ts`: 9 of 9 (run with `BASE=` a copy of 7f01bb1): the tower list and locks; numbers equal the planned data; never aims at a flier; 12 damage, splash 2.0 hits a second ground creature and no flier; 3 shots a second, range 4.2; Blue Flame 37.8 and splash 1.6; Firestorm cannot be bought; other towers unchanged; nothing else in the level data changed.
- Deliberate breaks fail the test: splash burning fliers.
- Balance Lab on W3-L5, W3-L4, W2-L5 and W1-L4 (Hard and Expert): byte-identical to 7f01bb1.
- Browser (`tools/studio-tests/s152_keep.py`, both sizes): the tower is in Stormspire Keep's list, can be placed, burns a ground creature, leaves a flier alone; console clean.

## Not tested
- The look and sound of the flame (AI Studio's), a Chromebook.
