# S-FR3a: Tune to ramp on 8 seeds with better aiming (Lab only)

Tested on Studio commit 8eddb92 (December 7, 2026, fix round 3). Lab only. The live game never loads this code.

| File here | Goes to | How |
|---|---|---|
| `powerPlanRunner.ts.edits.txt` | `src/balance/powerPlanRunner.ts` | 4 exact FIND and REPLACE edits, in order |
| `PowerPlanPanel.tsx.edits.txt` | `src/components/PowerPlanPanel.tsx` | 3 exact FIND and REPLACE edits, in order (text and saved-results keys only) |
| `S-FR3a.patch` | (reference only) | The same changes as a git diff against 8eddb92 |

What changes:
- Tune to ramp uses the same 8 seeds as the alarm runs (was 4). `POWER_PLAN_SEEDS` now points at `POWER_PLAN_ALARM_SEEDS`, so the panel's progress count is right with no other change.
- A try ends the tune early only within 2.5 points of the ramp target (was 5). New constant `POWER_PLAN_TUNE_STOP_WITHIN`.
- Once a try has read too easy and another too hard, the next health comes from a straight line fitted through every try within 20 points of the target (score against log health), kept strictly inside the easy and hard tries. With fewer than 3 such tries it uses the old two-point step.
- The tune stops if the next health was already tried (the same seeds give the same answer).
- The pick at the end is unchanged: the try closest to the target.
- Saved Power Plan results move to new storage keys (`_fr3a`), so an old batch with 4-seed healths is not resumed by mistake. Old saved runs stay in the browser under the old keys and are no longer shown.

Same-numbers rule: every Power Plan run that is not a tune gives exactly the same result as before (checked: W8-L1 Hard, Without Photon Cannon, health 0.484, 8 seeds: hash 253342a7ab27e0c6 before and after). Tune results change on purpose. The Balance Lab, Size Check and the game do not change.

What Claude tested: lint (tsc) passes; the edits files applied to 8eddb92 give exactly the tested files (sha256 below); tune runs on 8 seeds against a held-out check (scripts and raw results in `tools/power-plan/round3/`).

- `src/balance/powerPlanRunner.ts` after the edits: sha256 ef1878dd2ed1fa8e7f79d4ac75dcc6893329a62c81e47ffd3e75abe22ec023ce
- `src/components/PowerPlanPanel.tsx` after the edits: sha256 d36a026f2438db589b73a1ab7c5e430e2692fa12e26ec524908d63ba342e5124
