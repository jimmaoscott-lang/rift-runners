# S-198: The Poison Fog, the Barnacle Brute and the Jelly Drifter

Written and tested by Claude (December 13, 2026) on Studio 8993f1e. Nothing was pushed to the Studio. The FIND texts also fit after S-197 (the map prompt, which adds map lines to W4_LEVEL4, changes the 'w4-l4' MAP_URLS line and removes the ground stand-in): checked by applying every edit file after a mock of S-197; the result equals the tested files byte for byte.

## What it adds
- **Poison Fog** (`fog`), a trail tower that sits on the road like the Spike Pit. Cost 110, upgrades 75 and 115, radius 3.0, at most 2 on the field. Damage a second 23.9 / 34.4 / 47.7; Dense Fog (175) 53.7 at radius 3.8; Corrosive Fog (175) 75.5 with 5 s armor off. Damage is the Power Plan's x0.7 (W4-L4 brief, rule 3); cost, radius and armor time are the planned numbers. Both specialties open with the tower.
  - Creatures in the fog take **acid** damage (armor and resists do not count), **cannot regrow** health while in it and for 1 s after, and **lose their armor** while in it and for 3 s after (5 s Corrosive). Ground only; fliers pass over it.
  - Card: "Sits on the road. Creatures in the fog take damage, lose their armor and cannot heal. At most 2." Dense Fog "A wider cloud." Corrosive Fog "Eats armor longer and hits harder."
  - The Balance Lab fights it as a Spike Pit with acid damage (it already did); new in the Lab: the armor stays off for the Fog's armor time after the creature leaves, as in the game (before, 1 s).
- **Barnacle Brute** (360 health, speed 0.85, armor 0.5, regrows 5% of its health a second, size 1.2, drawn 110 tall) and **Jelly Drifter** (140 health, speed 1.3, flies, electricResist 1, drawn 82 tall): the planned numbers.
- **Zap rule** (`zapCannotHurt` in `level1.ts`): zap does nothing to a creature with electricResist 1. A Tesla never aims at it and its chain never jumps to it; with only Jelly Drifters in range it holds fire. Game and Lab both. Before this, the Lab let a Tesla do 22% damage to such a creature (the 0.22 floor).
- Intel in English and Spanish. Barnacle Brute: "A thick shell, and it heals itself fast." / "Fire, acid or Poison Fog stop the healing. Fog also takes off its shell." Jelly Drifter: "It floats over the road. Zap does nothing to it." / "Use Flak, a Harpoon or arrows."
- Barnacle Wreck offers the Fog (`defenders: [...W4_LEVEL3.defenders, 'fog']`); Chain Harpoon, Twin Laser and Cluster Mortar stay locked (inherited).
- Balance Lab: Fog in the field limits (`DEFENDER_FIELD_LIMITS.fog = 2`, which the game reads too), Test Plan specialty b, Intel entries (Brute: Fog, Flame, Acid; Jelly: Flak, Harpoon, Archer); the Power Plan keeps the planned Fog (`BUILT_AT_PLAN_LOCK`).
- Looks marked `S-198 look: AI Studio may restyle`: the fog cloud (five slow-drifting yellow-green puffs over the Fog's exact damage radius, with seven slow bubbles; still in reduced motion), drawn over the creatures so they look inside it. Creatures in the fog take the game's existing corrode tint (yellow-green). The Fog lies flat on the road like the Spike Pit. No sound (Mr. Scott, Dec 12). The Brute's regrowth shows the existing green plus.

## Sprites (the one step AI Studio finishes)
`sprites.ts.edits.txt` adds the keys `fog`, `barnaclebrute` and `jellydrifter` pointing at **stand-in pictures** (the Spike Pit, the Reef Crab and the Gale Wraith) so the code builds and tests. AI Studio copies the edits, then points the three keys at the banked art from `docs/ART-LIST-W4.md` (Level 4).

## Files (copy exactly; each FIND appears once)
| File | Edits |
|---|---|
| `CanvasBattleEngine.ts.edits.txt` | 13 |
| `sim.ts.edits.txt` | 8 |
| `level1.ts.edits.txt` | 7 |
| `sprites.ts.edits.txt` | 4 (stand-in paths, see above) |
| `testPlans.ts.edits.txt` | 2 |
| `ellSpanish.ts.edits.txt`, `intel.ts.edits.txt`, `plannedLevels.ts.edits.txt` | 1 each |
| `S-198.patch` | reference diff |
| `s198_199.test.ts` | Claude's test for S-198 and S-199, not copied into the Studio |

Made with `tools/studio-tests/w4l4/s198_patch.py` and `tools/studio-tests/w4l2/mkedits_all.py`.

## Tests (scratch copy: S-198 with stand-in sprites, a mock of S-197 on the brief's sketched roads, then S-199)
- Lint and build pass. `s198_199.test.ts` 6 of 6.
- Browser (`tools/studio-tests/s198_barnacle.py`) 14 of 14 at 1366 x 768 and 1093 x 614: the Fog places on the road; a Brute in it loses 23.8 a second through its shell, its armor is off and it cannot regrow; a Jelly Drifter over it takes nothing; 2 s after leaving, its armor is still off and regrowth is back; after 3 s the armor is back and it regrows 5% a second; a third Fog is refused; a Tesla holds fire with only a Jelly in range and zaps the Reef Crabs next to one, never the Jelly; Intel shows both cards; console clean.
- Earlier levels: no Lab or game number moves. The zap rule only touches electricResist 1 (no earlier creature has it), the armor time only touches trail towers with an armor time (only the Fog), and the test checks that no earlier level has the Fog or the new creatures.

## Not tested
- The banked sprites and the look on a Chromebook. Claude checks both at stage 6.
