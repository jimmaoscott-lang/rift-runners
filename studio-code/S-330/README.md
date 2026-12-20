# S-330: Missile Silo, Airship and Hornet Drone

Written and tested by Claude (Dec 20, 2026) on a scratch copy of the Studio. Base: Studio 8e2a4af with S-326 and S-327.

## What it adds
- **The Missile Silo** (World 6 tower, planned numbers): cost 200, upgrades 135 and 200, damage 72 / 103.7 / 144, reach 30 (the whole map), 0.3 shots a second, blast 2.4. Ground and air, plain damage (a metal coat cuts it, a blast passes a shell). Cluster Missiles (damage 144, blast 3.6) and Bunker Missiles (damage 271.1, 0.27 shots a second, blast 1.8) both open with the tower. In the game it fires the Rocket Launcher's code with its own numbers, a higher arc and its own colors; its kills are booked to the Silo. The Balance Lab fights it as an Ember Cannon shot, as it does the Rocket Launcher.
- **Airship:** 1,300 health, speed 0.6, size 1.2, flies, metal coat 30%. When it is shot down, 3 Jet Troopers drop out where it was (the split rule already in the game).
- **Hornet Drone** (id `gundrone`; Mr. Scott named it Dec 20): 220 health, speed 1.6, flies. **The jam** (new, `jam: { range: 3.5, every: 6, seconds: 2 }`): every 6 seconds it jams the closest tower within 3.5 of it for 2 seconds. A jammed tower does nothing. It never jams a road defender (Spike Pit, Stone Golem, Gravity Snare, Poison Fog, Shock Trap, Sonic Cannon), and it skips a tower that is already jammed or frozen. If no tower is in reach it tries again at once. The same rule runs in the game (`jamTimer`) and the Lab (`frozenUntil`, the Frostfang Wyrm's stop).
- **The jammed tower's sign:** dimmed, with a small yellow badge and the word "Jam", so color is never the only signal; a short pale yellow ring when the jam lands. No flashing; calm motion keeps the ring still. Its look (S-334) is AI Studio's.
- Intel cards, Spanish names and lines (for the Spanish teacher review), the banked pictures, Test Plan counters (Airship: Silo, Rocket Launcher, Drone Bay; Hornet Drone: Spike Pit, Poison Fog, Shock Trap).

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `level1.ts.edits.txt` | src/data/level1.ts, 6 blocks |
| `CanvasBattleEngine.ts.edits.txt` | src/game/CanvasBattleEngine.ts, 9 blocks |
| `sim.ts.edits.txt` | src/balance/sim.ts, 1 block |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 2 blocks |
| `intel.ts.edits.txt` | src/data/intel.ts, 1 block |
| `ellSpanish.ts.edits.txt` | src/data/ellSpanish.ts, 1 block |
| `BattleHUD.tsx.edits.txt` | src/components/BattleHUD.tsx, 1 block |
| `testPlans.ts.edits.txt` | src/balance/testPlans.ts, 2 blocks |
| `plannedLevels.ts.edits.txt` | src/balance/planned/plannedLevels.ts, 1 block |

Do not copy `S-330.patch` or `s330_332.test.mts`.

## Tests (scratch copy, after S-332)
- Lint and build pass. The edit files of S-326, S-327, S-330, S-331 and S-332 applied in order to 8e2a4af give exactly the tested files.
- `s330_332.test.mts` 7 of 7 (the jam changes a Lab battle: plan A on Hard with and without it). Browser `tools/studio-tests/w6l4/w6l4_play.py` 31 of 31 at 1366 x 768 and 1093 x 614: a Silo 755 px away hits two flying jets with one blast; an Airship takes 70 from a plain hit of 100 and drops 3 jets; a Hornet Drone jams the Archer Tower beside it, never the Spike Pit under it or the Rocket Launcher 200 px away, and the tower fires again after 2 seconds.
- Golden plans (Cloud Deck, Hangar Nine, Skyport Docks, Titan Forge): 0 plans moved.
