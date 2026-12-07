# S-127: Fix round 3 (Lab only)

Tested on Studio commit e723970 (December 7, 2026; the same code as 8eddb92, with art added after). Lab only. The live game never loads this code and no student sees a change.

| File here | Goes to | How |
|---|---|---|
| `S-127.patch` | seven files in `src/` (list below) | Apply every hunk exactly. It is a plain unified diff against e723970 (14 hunks, 252 lines) |
| `healths.json` | reference only | The 50 starting health numbers (also inside the patch) |

## What the patch changes

1. `src/balance/powerPlanRunner.ts` (3 hunks): Tune to ramp. Same 8 seeds as the alarm runs; stops only within 2.5 points of the ramp; aims with a straight line fitted through nearby tries; stays between the last too-easy and last too-hard health; never reruns a health already tried.
2. `src/balance/sim.ts` (4 hunks), `src/balance/bot.ts` (1 hunk), `src/balance/planned/plannedDefs.ts` (2 hunks): Ion Beam "Phase Break". A phase creature hit by an Ion Beam is solid for 3 seconds. The robot values a phase breaker twice as high against phase creatures. Power Plan rules only.
3. `src/balance/planned/plannedCreatures.ts` (1 hunk): Jet Trooper speed 2.4 to 2.0.
4. `src/balance/planned/plannedLevels.ts` (2 hunks): the 50 new starting health numbers (`PLANNED_DEFAULT_BALANCE`, Hard and Expert for W4-L1 to W8-L5) and three wave count changes in `S98_WAVE_COUNT_FACTORS` (W7-L4 Sand Wraith x0.25, W8-L3 Rift Wraith x0.35, Null Swarm x0.4, Shadelord x0.7, Mirror Knight x0.7, W8-L4 Prism Drake x0.5).
5. `src/components/PowerPlanPanel.tsx` (1 hunk): the two saved-result keys end in `_fr3` instead of `_s100`, so old results do not mix with new ones.

## What Claude tested (scratch copy of e723970)

- The patch applies with no offsets; the patched `src` is identical to the tested copy; `npm run lint` passes.
- Lab cells for W1-L2, W2-L5, W3-L4 and W3-L5 (Normal and Expert, seed 101): result hashes identical before and after.
- The patched copy at its default health reproduces the tune result: W8-L4 Hard 95/78 and its control 90/71.
- Full Hard and Expert run of Worlds 4 to 8 with the alarm runs: `docs/balance-sweeps/2026-12-07-fix-round-3.md`. Scripts: `tools/power-plan/round3/`.
- Not tested: the Lab screen itself (buttons, storage, the batch tab). Claude checks that after the sync.
