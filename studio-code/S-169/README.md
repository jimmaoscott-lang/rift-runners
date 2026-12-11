# S-169: The Laser Turret, the Mirror Crab and the Deep Lurker

Written and tested by Claude (December 11, 2026) on c5ed3b8 plus S-166 and S-167. Nothing was pushed to the Studio.

## What it adds
- **Laser Turret** (`laser`), the planned numbers (locked): cost 140, upgrades 95 and 140, damage 10.2 / 14.7 / 20.4, range 9, rate 1.5, one target. The beam stays on one creature and heats up (`beamRamp` 0.4 per stack, the Tesla beam rule). Focus Laser (200): 23.5, range 9.8, rate 1.6, heats faster (0.65). Twin Laser (200, two creatures) shows **"Opens in World 5"**. Card: "Locks a beam on one creature. The longer it holds, the harder it burns. Mirror Crabs reflect it."
- **Laser never aims at a Mirror Crab** (Mr. Scott, Dec 11): shared `laserCannotHurt()` in `level1.ts`, used by the game engine and the Balance Lab, so both skip any creature with `laserResist` 1. If a laser hit one anyway, it does nothing.
- **Mirror Crab** (280 health, speed 1.0, armor 0.35, laser resist 1, size 1.2, drawn 98 tall) and **Deep Lurker** (1100 health, speed 0.55, slow resist 0.4, gravity resist 0.8, armor 0.2, drawn 108 tall), the planned numbers.
- Intel cards in English and Spanish. The Mirror Crab card says why: "A sea beast with a shell like a mirror. Lasers bounce off it, so a Laser will not aim at it." Tip: "Use flame, acid or the Tesla Spire. Acid melts right through the shell." (Card body says "sea beast", following the Reef Crab card.)
- The Mirror Shoals offers the Laser (tower list adds `laser`; locks Chain Harpoon and Twin Laser).
- Balance Lab: Laser in the Damage list and the target-mode list; Intel entries (Mirror Crab: Flame, Acid, Tesla; Deep Lurker: Laser, Tesla, Rail); the Power Plan keeps the planned Laser (`BUILT_AT_PLAN_LOCK`).
- Look marked `S-169 look: AI Studio may restyle`: the beam (a lens point above the tower; pink to orange as it heats; thicker with each stack). Drawn in code, so it needs no art.

## Sprites (the one step AI Studio finishes)
`sprites.ts.edits.txt` adds the keys `laser`, `mirrorcrab` and `deeplurker` pointing at **stand-in pictures** (the Harpoon Gun and the Reef Crab) so the code builds and tests. AI Studio copies the edits, then points the three keys at the banked art from `docs/ART-LIST-W4.md` instead.

## Files (copy exactly; each FIND appears once)
| File | Edits |
|---|---|
| `level1.ts.edits.txt` | 9 |
| `CanvasBattleEngine.ts.edits.txt` | 7 |
| `sprites.ts.edits.txt` | 4 (stand-in paths, see above) |
| `sim.ts.edits.txt` | 3 |
| `testPlans.ts.edits.txt` | 2 |
| `BattleHUD.tsx.edits.txt`, `ellSpanish.ts.edits.txt`, `intel.ts.edits.txt`, `plannedLevels.ts.edits.txt` | 1 each |
| `S-169.patch` | reference diff |
| `s169_170.test.ts` | Claude's test for S-169 and S-170, not copied into the Studio |

## Tests
- Lint and build pass. `s169_170.test.ts` 6 of 6 (run with `WAVES=tools/power-plan/step8w4l2/waves_final.json`).
- Skip rule (`tools/studio-tests/w4l2/skip_check.sh`): in the same battle the Laser does 1270 damage with the rule and 577 without it (it wastes its beam on Mirror Crabs).
- Golden plans: 0 moved on the W4-L1, W3-L4/W3-L6 and W3-L5 sets.

## Not tested
- The beam's look in a browser, a Chromebook. Claude checks both at stage 6.
