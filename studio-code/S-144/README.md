# S-144: Flak Cannon, Storm Flak lock, Storm Hawk, Ice Gargoyle

Written and tested by Claude (December 10, 2026) on a scratch copy of the Studio at commit e7e0fa2. Nothing was pushed to the Studio. The edits avoid every line S-143 changes (W3-L5 and W3-L6 map fields, the 'w3-l5' and 'w3-l6' map pictures), so they apply before or after S-143: Claude applied all of them to e7e0fa2 with a stand-in S-143 change and every FIND was found once and lint passed.

## What it does
- New tower `flak` (Flak Cannon) in W3-L5. W3-L6 copies W3-L5's list, so Stormspire Keep has it too. Numbers are copied exactly from the Lab's planned data (Power Plan, locked Dec 9): cost 120, upgrades 85 and 125, damage 16.3 / 23.5 / 32.7, range 10, rate 0.9, splash 2.6. Storm Flak (180): 38.4, range 10.5, rate 0.95, splash 3.4. Seeker Flak (180): 69.2, range 11, rate 0.8, one target.
- Air only: the Flak aims only at flying creatures, and its splash hurts flying creatures only. A ground creature under the burst takes nothing. Physical damage, so armor counts (Ice Gargoyle armor 0.4). Camo rule: it aims only at targets every tower can see (same `canTarget` as the rest).
- Reward lock: `LevelConfig.lockedSpecs` (new optional field). W3-L5 sets `{ flak: 'a' }`. `specOpensLabel(level, type, spec)` in level1.ts gives "Opens in World 4". The popup shows that text in place of Storm Flak's price and disables the button; the engine refuses it too (toast "Storm Flak: Opens in World 4."). World 4 levels simply leave `lockedSpecs` off.
- New creatures `stormhawk` (55 health, speed 2.8, flying) and `icegargoyle` (260, speed 1.1, flying, armor 0.4), from the planned data with the `first` field left out.
- Banked sprites wired in sprites.ts. Intel cards (English and Spanish), Spanish tower text, Target buttons for the Flak.
- Placeholder look marked `// S-144 look: AI Studio may restyle`: a small bright shell, a short ring and burst where it pops.

## The Lab
- The Lab reads the new fields on DEFENDERS.flak (`behavior: 'ember'`, `damageType: 'physical'`, `airOnly: true`), the same way it read the planned Flak in the W3-L5 brief.
- `sim.ts`: a locked specialty is honored on real levels too (before, only with Power Plan rules), so the robot buys Seeker Flak in World 3. An air-only cannon with no splash (Seeker Flak) now hits one target, as in the game; before, the Lab gave it a 2.3 splash.
- `bot.ts`: `beh()` reads a built tower's `behavior` on real levels too, so the robot knows the Flak is a splash cannon. No other built tower has a `behavior`, so nothing else changes.
- `plannedLevels.ts` and `sizeCheck.ts`: `BUILT_AT_PLAN_LOCK` (every built tower except the Flak) keeps the Power Plan's tower order exactly as locked, and the Power Plan keeps using the planned Flak.

## Files (FIND and REPLACE edit files; each FIND appears once)
| Studio file | Edits |
|---|---|
| src/data/level1.ts | 8 |
| src/game/CanvasBattleEngine.ts | 9 |
| src/game/sprites.ts | 4 |
| src/components/BattleHUD.tsx | 4 |
| src/data/intel.ts | 1 |
| src/data/ellSpanish.ts | 1 |
| src/balance/sim.ts | 2 |
| src/balance/bot.ts | 1 |
| src/balance/planned/plannedLevels.ts | 3 |
| src/balance/sizeCheck.ts | 2 |
| src/balance/testPlans.ts | 1 |

`S-144.patch` is the full diff for reference. `flak-engine.test.ts` is Claude's test; it is not copied into the Studio.

## Tests (scratch copy)
- `npm run lint` and `VITE_BASE_PATH=/rift-runners-studio/ npm run build` pass.
- `flak-engine.test.ts` (real BattleEngine with a stubbed page; `BASE=<base copy> tsx tools/flak-engine.test.ts`): 13 of 13. W3-L5 and W3-L6 list the Flak with Storm Flak locked, W3-L4 does not; numbers equal the planned data field for field; intel and Spanish text present; Flak never fires at a ground creature; splash hits a second hawk and not the Ram under it; range 260 px; Seeker hits exactly one hawk for 69; Gargoyle armor cuts 16.3 to 10; Storm Flak refused with no crystals spent, Seeker bought for 180; every other defender, creature and level deep-equals e7e0fa2. Two deliberate breaks (no flier filter on aim, no flier filter on splash) each fail the test.
- Real levels in the Lab unchanged: `lab-speed/lab_cells.mts` on W3-L4, W2-L3 and W1-L4, Hard and Expert, gives byte-identical results to e7e0fa2.
- Power Plan: W6-L1 Hard control at 0.287 now gives fe76028788ade972 (was b9fed53516430346); W5-L2 Hard control at 0.378 gives a560360abb1fd223 (was 302d3df5a4630a0c). The only cause is Seeker Flak losing the splash it never had in the game (with that one line reverted, both hashes match e7e0fa2). Best plans do not move (W5-L2 100/98 to 100/99; W6-L1 100/97 both); random and typical plans move within seed noise. Each World 4 level is retuned at its own brief anyway.
- Headless Chrome (`tools/studio-tests/s144_flak.py`), 1366 x 768 and 1093 x 614: 9 of 9 each. W3-L5 tower bar shows "Flak Cannon 120"; a Flak places by a click; the popup shows Storm Flak with "Opens in World 4" and a disabled button, Seeker Flak 180 buys; hawks and a gargoyle spawn and get shot; W3-L4 has no Flak. Console: only the speech worker and test-computer messages seen on the base build.

## Not tested
- Audio, mic and a real Chromebook. The look of the shell and burst beyond two screenshots. Waves do not contain the new creatures yet (S-145).
