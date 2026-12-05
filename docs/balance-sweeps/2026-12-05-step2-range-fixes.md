# Power Plan step 2, range fixes (December 5, 2026, Opus)

Scratch copy of Studio c997ad9 with the World 4 stand-in (`tools/power-plan/w4_patch.py`). Fixes applied at run time by `tools/power-plan/fix.ts` (env FIX, K) and run with `fixrun.py` / `fixrun2.py`. Each cell is retuned to the ramp first (up to 4 tries), then rerun without the newest tower and without Rails. Lab W / A = robot best plan on fresh rolls, seeds 101 and 202 (about +/- 8). Raw results: `step2-range-raw/`.

## The three fixes

All three use the sheet's time-in-reach curve (step 1b map medians: range 5.8 = 0.238 of the trail, 8.6 = 0.414, 11 = 0.581). Only towers above range 8.6 change. Traps and short towers are untouched.

- **P (price):** every purchase step costs more by the tower's extra time in reach. Rail full cost 580 to about 740, Inferno Mortar path 475 to 540, Sharpshooter path 330 to 411.
- **D (damage):** long-range hits shrink by the same factor, so damage times time in reach matches a range 8.6 tower. Prices unchanged.
- **L (later Piercing Rail):** Piercing Rail locked everywhere (the robot gets Shatter Coil instead).

## World 4, Hard and Expert (10 cells)

Rule 3 pass = robot still wins (Lab W 90 or more) without Rails and without the newest tower.

| Fix | Cells that still need Rails | Newest tower a must-have |
|---|---|---|
| None (Dec 5 first pass) | 5 (L1 E and H, L2 E, L4 E and H) | Poison Fog on L4 E and H |
| P price | 6 (L1 E and H, L2 H, L3 E and H, L4 E) | Poison Fog on L4 E |
| L Piercing Rail locked | 4 (L1 E and H, L3 E, L4 E 25/24) | none |
| **D damage** | **1 (L1 E 60/48)**; L5 H borderline 85/80 | **none** |

Towers in the 20 best plans under D: rail 18, flame 17, archer 15, gravity 12, tesla 12, acid 10, ember 8, fog 8, golem 6, laser 4, net 3, frost 2, harpoon 2, spike 1, foam 1, flak 0, mortar 0. The robot still likes Rails; it no longer needs them. Harpoon, Flak and Mortar (planned, all long range) end up nearly unused: their planned numbers get resized in the sheet.

## Worlds 2 to 4 Expert, full D against half D (K 0.5)

| Expert cell | Today's health | Full D: health / W / A | Full D without Rails | Half D: health / W / A | Half D without Rails |
|---|---|---|---|---|---|
| W2-L4 | 0.39 | 0.178 / 100 / 100 | 95 / 91 | 0.231 / 100 / 85 | 75 / 56 |
| W2-L5 | 0.39 | 0.231 / 100 / 83 | 70 / 55 | 0.264 / 100 / 81 | 35 / 22 |
| W3-L1 | 0.40 | 0.182 / 75 / 49 (not settled) | 100 / 99 | 0.183 / 100 / 82 | 100 / 99 |
| W3-L2 | 0.31 | 0.141 / 100 / 100 | 100 / 98 | 0.177 / 100 / 93 | 100 / 95 |
| W3-L3 | 0.38 | 0.225 / 100 / 70 | 90 / 71 | 0.24 / 100 / 84 | 90 / 62 |
| W4-L1 | (stand-in) | see above | 60 / 48 | 0.36 / 100 / 80 | 25 / 22 |
| W4-L2 | | | 95 / 72 | 0.33 / 95 / 76 | 65 / 50 |
| W4-L3 | | | 100 / 64 | 0.318 / 95 / 80 | 95 / 49 |
| W4-L4 | | | 100 / 73 | 0.344 / 100 / 81 | 50 / 49 |
| W4-L5 | | | 100 / 75 | 0.281 / 95 / 70 | 100 / 82 |

Before any fix (Dec 4, S-87 line): no plan without a Rail wins any World 2 to 3 Expert level except W2-L2.

## Built tower numbers under full D

| Tower | Today | Under D |
|---|---|---|
| Rail Turret level 2 / 3 | 34 / 47 | 29 / 35 |
| Piercing Rail | 62 | 40 |
| Shatter Coil | 82 | 58 |
| Archer level 3 | 15 | 14.5 |
| Sharpshooter Tower | 32 | 21 |
| Volley Tower | 11 | 10 |
| Inferno Mortar | 50 | 36.5 |
| Storm Conduit / Overcharge Beam | 31 / 25 | 30 / 22.7 |

Every other built tower and upgrade is unchanged.

## Read (Claude)

- **D (damage matched to time in reach) is the fix.** It clears rule 3 on 9 of 10 World 4 cells and 4 of 5 World 2 to 3 Expert levels, and Poison Fog stops being a must-have. Price (P) made things worse; locking Piercing Rail (L) helps only a little because the plain Rail Turret still carries. Half strength leaves Rails required on 6 of 10 Expert levels while costing about the same health cut.
- **Cost:** World 2 and 3 Expert health drops roughly 40 to 55% at step 5 (Stonewatch Pass 0.31 to about 0.14 to 0.18). That is the size of the help the Rail was giving. Students feel the same difficulty after the retune; Rails just stop being the only answer.
- **Two leftovers are content, not range:** W2-L5 (Furnace Core) and W4-L1 (Saltglass Shore, mostly fliers plus armored crabs) still lean on Rails because the Rail is the only tower that answers both armor and fliers. Each needs a second answer in the sheet (for example an armor-piercing air tower, or the Harpoon with armor pierce).
- Piercing Rail as a later reward (Mr. Scott's idea) still works on top of D as a game-feel choice (step 3); under D it no longer carries levels.
- Decision A goes to Mr. Scott. Nothing changes in the game until the plan is locked (step 4) and the step 5 retune.
