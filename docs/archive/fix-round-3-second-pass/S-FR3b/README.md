# S-FR3b: Ion Beam Phase Break, Drone Bay hunts fliers, robot anti-air, Nova and Starfall, new starting health (Lab only)

Tested on Studio commit 8eddb92 with S-FR3a applied (December 7, 2026, fix round 3). Lab only: every change is in the Balance Lab's planned World 4 to 8 data or behind the Power Plan rules switch. The live game never loads this code, and Worlds 1 to 3 do not change.

Apply S-FR3a first. Then apply these edits files in this order. Each is a list of exact FIND and REPLACE edits; applying them to the files at 8eddb92 (plus S-FR3a for the last two) gives exactly the tested files (sha256 below).

| File here | Goes to | Edits | What it does |
|---|---|---|---|
| `sim.ts.edits.txt` | `src/balance/sim.ts` | 4 | `breaksPhase` on Lab towers; a phasing creature hit by such a tower stays solid (hittable by every tower) for that many seconds. Power Plan rules only |
| `bot.ts.edits.txt` | `src/balance/bot.ts` | 5 | The robot: values a phase breaker against phasing creatures (x2), counts air bonuses against fliers in its damage table, and needs an air answer doing half damage or more to each flier. Power Plan rules only |
| `plannedDefs.ts.edits.txt` | `src/balance/planned/plannedDefs.ts` | 9 | Ion Beam `breaksPhase: 3`; Drone Bay `airBonus: 1.6`; Nova Bomb damage x0.8; Starfall Array damage x0.95 |
| `plannedLevels.ts.edits.txt` | `src/balance/planned/plannedLevels.ts` | see file | New Hard and Expert starting health for W4-L1 to W8-L5 (the fix round 3 tuned numbers) |
| `powerPlanRunner.ts.edits.txt` | `src/balance/powerPlanRunner.ts` | 1 | The "Rules:" line of Copy results names the two new rules |
| `PowerPlanPanel.tsx.edits.txt` | `src/components/PowerPlanPanel.tsx` | 1 | Saved results move to keys ending in `_fr3b` (every Power Plan number moves) |
| `S-FR3b.patch` | (reference only) | | The same changes as one git diff against 8eddb92 with S-FR3a applied |

New numbers (planned towers only):

| Tower | Field | Before | After |
|---|---|---|---|
| Ion Beam | breaksPhase | (none) | 3 seconds |
| Drone Bay | airBonus | (none) | 1.6 |
| Nova Bomb | dmg L1 / L2 / L3 / Supernova / Nova Shell | 193.6 / 278.8 / 387.2 / 424.1 / 645.4 | 154.9 / 223.0 / 309.8 / 339.3 / 516.3 |
| Starfall Array | dmg L1 / L2 / L3 / Meteor Rain / Star Spear | 30.6 / 44.0 / 61.1 / 64.5 / 129.0 | 29.1 / 41.8 / 58.0 / 61.3 / 122.5 |

Same-numbers rule: every Balance Lab cell gives exactly the same result as before. Checked with `tools/lab-speed/lab_cells.mts`, Lab seed 101, W1-L1, W2-L5, W3-L4, W3-L5 and W3-L6 on all four difficulties: all 20 hashes identical to 8eddb92 (`tools/power-plan/round3/results/lc_base.txt` and `lc_fr3b_final.txt`, run on the final files, new starting health included). The changes are reached only with the Power Plan rules on, by phasing creatures (planned only), by towers with `breaksPhase` or `airBonus` (planned only), or through `unansweredFliers`, which returns nothing without the Power Plan context. Power Plan numbers and the Size Check numbers for Nova, Starfall and Drone Bay change on purpose.

What Claude tested: lint (tsc) and build pass; applying the S-FR3a and then the S-FR3b edits files to 8eddb92 gives exactly the hashes in `HASHES.txt`; the full rerun of Worlds 5 to 8 (Hard and Expert, tune plus four alarm runs, 8 seeds) and World 4 on this code; results in `docs/balance-sweeps/2026-12-07-fix-round-3.md` and `tools/power-plan/round3/results/`.

File hashes after the edits (sha256): see `HASHES.txt`.
