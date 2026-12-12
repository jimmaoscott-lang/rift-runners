# S-183: The Tide Mortar, the Siren and the Tide Runner

Written and tested by Claude (December 12, 2026) on Studio 54f782c. Nothing was pushed to the Studio. The FIND texts also fit after S-182 (the map prompt), which only adds map lines to W4_LEVEL3 and changes the 'w4-l3' MAP_URLS line (checked on a mock of S-182).

## What it adds
- **Tide Mortar** (`mortar`; name: Mr. Scott, Dec 12), the planned numbers (locked): cost 135, upgrades 95 and 140, damage 42.5 / 61.1 / 84.9, range 12.5 (the longest in the game), rate 0.45, splash 3.0, **ground only**, physical damage (armor counts). It lobs a heavy shell; every ground creature within the splash where it lands is hit. Siege Mortar (200): 161, range 13.5, rate 0.4, splash 2.3. Cluster Mortar (200) shows **"Opens in World 5"**. Card: "Lobs a heavy shell a long way. The blast hits a whole group. Cannot hit fliers."
- **Healer rule** (`HEALER_RULES`, `isHealer()` in `level1.ts`): any creature with `healer` pulses the way the Forge Weaver does (first pulse 2.4 s after it appears, then every 3.4 s; heals the 3 most hurt creatures within 2.9 by 14% of their health, at least 8, and shields them 3 s). The Weaver's numbers are unchanged; the game engine and the Balance Lab both read the shared numbers. The Lab already healed for any `healer`; the one Lab change is the first pulse at 2.4 s for every healer (it was 0 s for planned healers, 2.4 s for the Weaver).
- **Siren** (170 health, speed 1.2, `healer`, drawn 82 tall, like a Gale Wraith) and **Tide Runner** (100 health, speed 2.6, slow resist 0.5, drawn 74 tall), the planned numbers.
- **Siren look** (Claude's pick, Mr. Scott Dec 12): a soft teal ring pulses out and the healed creatures flash teal (the Weaver stays gold). No sound.
- Intel cards in English and Spanish. Siren: "Its song heals the creatures near it and shields them for a moment." / "Hit it first, or hit the whole group with a Tide Mortar." Tide Runner: "Very fast. Frost slows it only half as much." / "Catch it with Tesla, flame or a wide blast."
- Siren Reef offers the Tide Mortar (tower list adds `mortar`; locks Chain Harpoon, Twin Laser and Cluster Mortar).
- Balance Lab: Mortar in the Damage list, the wide-blast list and the target-mode list; Intel entries (Siren: Mortar, Rail; Tide Runner: Tesla, Flame, Mortar); the Power Plan keeps the planned Mortar (`BUILT_AT_PLAN_LOCK`).
- Looks marked `S-183 look: AI Studio may restyle`: the shell (dark round shell on a high arc), the gray splash ring, the Siren's teal ring and flash. Drawn in code, so they need no art.

## Sprites (the one step AI Studio finishes)
`sprites.ts.edits.txt` adds the keys `mortar`, `siren` and `tiderunner` pointing at **stand-in pictures** (the Harpoon Gun, the Mirror Crab and the Reef Crab) so the code builds and tests. AI Studio copies the edits, then points the three keys at the banked art from `docs/ART-LIST-W4.md` instead.

## Files (copy exactly; each FIND appears once)
| File | Edits |
|---|---|
| `level1.ts.edits.txt` | 9 |
| `CanvasBattleEngine.ts.edits.txt` | 12 |
| `sprites.ts.edits.txt` | 4 (stand-in paths, see above) |
| `sim.ts.edits.txt` | 4 |
| `testPlans.ts.edits.txt` | 3 |
| `BattleHUD.tsx.edits.txt`, `ellSpanish.ts.edits.txt`, `intel.ts.edits.txt`, `plannedLevels.ts.edits.txt` | 1 each |
| `S-183.patch` | reference diff |
| `s183_184.test.ts` | Claude's test for S-183 and S-184, not copied into the Studio |

Made with `tools/studio-tests/w4l3/s183_patch.py` and `tools/studio-tests/w4l2/mkedits_all.py`.

## Tests (scratch copy: S-183 with stand-in sprites, then S-184, on The Mirror Shoals' roads)
- Lint and build pass. `s183_184.test.ts` 6 of 6 (with `WAVES=tools/power-plan/step8w4l3/waves_draft.json`).
- Browser (`tools/studio-tests/s183_siren.py`) 10 of 10 at 1366 x 768 and 1093 x 614: the Mortar lobs a shell that hurts a Reef Crab and not a Gull Swarm above it; the Siren's first pulse waits 2.4 s, then heals a hurt creature by exactly 14% with a teal ring and a shield; a Frost Tower slows a Reef Crab 35% and a Tide Runner 17.5%; Intel shows both cards; console clean.
- Golden plans: 0 moved on the W4-L2, W4-L1, W3-L4/W3-L6 and W3-L5 sets.

## Not tested
- The banked sprites and the look on a Chromebook. Claude checks both at stage 6.
