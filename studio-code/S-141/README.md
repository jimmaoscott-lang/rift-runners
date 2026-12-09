# S-141: Power Plan after fix round 4 (Lab only)

Tested on Studio 897dc1a with the S-139 edits applied (December 9, 2026). Lab only: the two files are read only by the Balance Lab (`BalanceLabScreen.tsx`, `PowerPlanPanel.tsx`). No student sees a change. Report: `docs/balance-sweeps/2026-12-09-power-plan-after-round4.md`. Tools and raw results: `tools/power-plan/round4/` (results in `results/leftovers/`).

Run it after S-139. S-139 does not touch these two files, so the edits also fit 897dc1a, but the numbers assume the Rail at x0.85 from S-139.

| File here | Goes to | Edits |
|---|---|---|
| `plannedLevels.ts.edits.txt` | `src/balance/planned/plannedLevels.ts` | 3: the 50 Hard and Expert starting healths (Worlds 4 to 8), the Sentinel Lens in World 4's tower list, three wave count fixes |
| `PowerPlanPanel.tsx.edits.txt` | `src/components/PowerPlanPanel.tsx` | 1: saved-result keys end in `_fr4` (was `_fr3`) so old Lab results do not mix with new ones |
| `healths.json` | reference only | The 50 numbers (also inside the edits) |

## What it changes, in plain words
1. **Starting health at Rail x0.85.** Every World 4 to 8 Hard and Expert cell gets the health the Lab tuned with the Rail cut (helper runs, Dec 8), or the retune below for the cells that changed.
2. **World 4 gets the Sentinel Lens.** The Lens unlocks at W3-L4, but World 4's stand-in tower list was written before it existed. W4-L5 sends Pirate Wraiths, which are camo, so nothing could aim at them; the tuner dropped W4-L5 Hard to 0.088 and the Rail carried the level. With the Lens: Hard 0.243, Expert 0.257, no tower is a must-have. W4-L1 to W4-L4 have no camo creatures and barely move.
3. **W5-L2 Lava Steps: Lava Drakes x0.6.** Without the Rocket the level lost to armored flying Lava Drakes (gap 17 on 16 seeds). Now 12.
4. **W7-L1 Vault Gate: Gunships x0.5.** Without the Chrono Tower the level lost (gap 26 to 30). Now 3. Cutting Gun Drones or holding the Airship back to Wave 3 or 4 did not fix it (gaps 15 to 30).
5. **W8-L4 Leech Hollow: Prism Drakes 0.5 to 0.35.** Without the Nova the gap swung 11 to 40 between factors and seeds. Now 6 on 16 seeds.

## Starting health (before is S-127)
| Level | Hard before | Hard after | Expert before | Expert after |
|---|---|---|---|---|
| W4-L1 | 0.306 | 0.287 | 0.323 | 0.287 |
| W4-L2 | 0.321 | 0.301 | 0.325 | 0.333 |
| W4-L3 | 0.292 | 0.282 | 0.296 | 0.296 |
| W4-L4 | 0.299 | 0.28 | 0.308 | 0.289 |
| W4-L5 | 0.284 | 0.243 | 0.303 | 0.257 |
| W5-L1 | 0.243 | 0.149 | 0.24 | 0.185 |
| W5-L2 | 0.388 | 0.378 | 0.358 | 0.366 |
| W5-L3 | 0.289 | 0.279 | 0.295 | 0.281 |
| W5-L4 | 0.308 | 0.282 | 0.308 | 0.291 |
| W5-L5 | 0.42 | 0.387 | 0.415 | 0.371 |
| W6-L1 | 0.321 | 0.287 | 0.296 | 0.276 |
| W6-L2 | 0.314 | 0.314 | 0.321 | 0.321 |
| W6-L3 | 0.516 | 0.488 | 0.479 | 0.454 |
| W6-L4 | 0.382 | 0.369 | 0.377 | 0.346 |
| W6-L5 | 0.327 | 0.299 | 0.358 | 0.325 |
| W7-L1 | 0.423 | 0.423 | 0.418 | 0.451 |
| W7-L2 | 0.581 | 0.525 | 0.531 | 0.531 |
| W7-L3 | 0.551 | 0.559 | 0.542 | 0.529 |
| W7-L4 | 0.225 | 0.225 | 0.263 | 0.263 |
| W7-L5 | 0.288 | 0.259 | 0.278 | 0.276 |
| W8-L1 | 0.523 | 0.503 | 0.516 | 0.516 |
| W8-L2 | 0.36 | 0.342 | 0.358 | 0.344 |
| W8-L3 | 0.534 | 0.475 | 0.494 | 0.494 |
| W8-L4 | 0.526 | 0.501 | 0.506 | 0.521 |
| W8-L5 | 0.29 | 0.292 | 0.325 | 0.325 |

## What Claude tested (scratch copy of 897dc1a plus S-139)
- The S-139 copy gives byte-identical Power Plan results to the helpers' x0.85 runs (W5-L2 Hard control: same result hash), so their tuned healths carry over.
- With the S-141 files, an unchanged cell still matches the helper run exactly (W6-L1 Hard control, same hash).
- Changed cells: tune plus no_newest, no_rail, (no_flame) and control. Hard rechecks on 16 seeds for W5-L2, W7-L1, W8-L4 and W6-L2. Every Hard cell passes rule 3; every Expert cell's best plan without the tower is 100.
- `npm run lint` and `npm run build` pass. Each edits file rebuilds the tested file byte for byte.
- Not tested: the Lab screen itself (buttons, the batch tab). Claude checks that after the sync.
