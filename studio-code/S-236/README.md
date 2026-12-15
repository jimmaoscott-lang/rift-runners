# S-236: Magma Slug, Ash Imp, and the two World 5 rules

Written and tested by Claude (December 15, 2026) on a scratch copy of the Studio at d8e5568 with S-233 to S-235 applied. Nothing was pushed to the Studio. Script: `tools/studio-tests/w5l1/s236_patch.py`. Apply S-233 to S-235 first.

## What it adds
- **Creature data (level1.ts, 4 edits):** `magmaslug` (health 380, speed 0.8, Anchor damage 3, heals 5% a second, fireproof, frost stops the healing) and `ashimp` (health 70, speed 2.7, flies, fireproof), the Power Plan numbers; `fireCannotHurt(creature)`; `MAGMA_RULES = { coolSeconds: 2 }`; `CreatureConfig.frostStopsRegen`.
- **Rule 1, fireproof (game and Lab):** a creature with fire resist 1 takes no fire damage and no burn, from the Ember Mortar, the Flamethrower, a burning patch or a Meteor. In the game a gray puff and the words NO HARM show at most once every 1.6 s per creature.
- **Rule 2, frost stops the healing (game and Lab):** any frost hit (Cryo Cannon, Frost Shard) on a Magma Slug stops its healing for 2 seconds. In the game the slug draws dark and cooled for those 2 seconds. Poison Fog and Acid already stop healing; that is unchanged.
- **Intel and Lab lists:** Intel cards in English and Spanish (intel.ts), the banked pictures (sprites.ts), the Lab's "what beats it" lists (testPlans.ts).

No level sends these creatures until S-238.

## Student text (Intel cards, from the brief; apart from tower names, plain words on the World 5 list)
- Magma Slug: "A slug of hot rock. Flame can not harm it. It heals fast." / "Frost or fog will stop the heal."
- Ash Imp: "A small imp with wings of ash. It is quick and comes in a flock." / "Flame can not harm it. Use Flak, a Harpoon or a Tesla."

## Files (copy exactly; each FIND appears once)
| File | Edits |
|---|---|
| `level1.ts.edits.txt` | 4 |
| `CanvasBattleEngine.ts.edits.txt` | 7 |
| `sim.ts.edits.txt` | 3 |
| `sprites.ts.edits.txt` | 2 |
| `intel.ts.edits.txt`, `testPlans.ts.edits.txt` | 1 each |
| `S-236.patch` | reference diff |
| `s235_238.test.ts` | Claude's test, not copied into the Studio |

## Tests (scratch copy)
- Lint and build pass. `s235_238.test.ts` with `UPTO=236`: 5 of 5 (numbers equal the Power Plan; no older creature is fireproof; fire does nothing to either creature and still burns Tide Runners; with the frost rule the same slugs die to less damage).
- Game in headless Chrome at both sizes (`s235_237_game.py`, 14 of 14 with S-235 and the bridge rule): a slug heals about 5% a second; fire does nothing to it and it keeps healing; a frost hit stops the healing for 2 s and then it heals again; fire does nothing to an Ash Imp and arrows hurt it. Console clean.
- The applied edits equal the tested copy.

## Not tested
- The look of the puff, the NO HARM text and the cooled slug. All three are marked in the code as AI Studio's to restyle.
