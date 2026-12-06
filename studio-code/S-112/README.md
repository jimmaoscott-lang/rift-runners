# S-112: Power Plan uses every processor core (prewritten and tested code)

Made and tested against **Studio commit 82d82d1** (the commit with S-111 built). Lab only: nothing in the game changes.

This folder holds the finished code for prompt S-112. AI Studio copies it exactly. Do not retype it. If your Studio files have changed since 82d82d1 in a way `S-112.patch` does not expect, make the same changes by hand, following the patch, and tell Mr. Scott.

## What it does, in plain words

Today one worker does a Power Plan run's seeds one after another. After S-112 a small team of workers (one per processor core, 1 to 8) does the seeds at the same time. Each seed's answer comes back as a plain object, and the answers are put back in the order of the seeds list before they are combined. That is why every number is the same to the last digit. Only the time changes.

## Files

| File here | Goes to (in the Studio) | What it is |
|---|---|---|
| `powerPlanPool.ts` | `src/balance/powerPlanPool.ts` | NEW file, whole file. The worker team. |
| `labTypes.ts` | `src/balance/labTypes.ts` | Complete patched file (from 82d82d1). Adds the `run_power_plan_seed` request and the `power_plan_seed_done` message, and imports the two S-111 types. |
| `labWorker.ts` | `src/balance/labWorker.ts` | Complete patched file (from 82d82d1). Adds the `run_power_plan_seed` handler. The old `run_power_plan` handler stays. |
| `PowerPlanPanel.tsx` | `src/components/PowerPlanPanel.tsx` | Complete patched file (from 82d82d1). Single runs and Run all Worlds 5 to 8 use the pool; Stop, errors and closing end it; "Using N cores". |
| `S-112.patch` | (reference only) | Unified diff against 82d82d1, made with `git diff`. `git apply` works on a clean 82d82d1. |

These four are the only Studio files that change. `powerPlanRunner.ts`, `sim.ts`, `bot.ts`, `labRunner.ts` and `BalanceLabScreen.tsx` are not touched.

## How the pieces fit

- `powerPlanPool.ts`: `createPowerPlanSeedPool(size)` returns `{ size, getParts, terminate }`. `getParts` has the `SeedPartsFn` type S-111 made, so `runPowerPlan(options, pool.getParts)` just works. Workers start when a job needs one, up to `size`. Each worker gets one job at a time. A worker that finishes a seed calls `onSeedDone()` (this moves the progress bar) and the next waiting seed goes to it. `Promise.all` over the seeds list keeps seed order. `terminate()` stops all workers and rejects waiting jobs with `Error("stopped")`. An `error` message or a worker `onerror` rejects that call, and seeds of that call that have not started yet are dropped.
- `labWorker.ts`: one extra branch that calls `computePowerPlanSeedPart(req.job, req.baseSeed)` and posts the part untouched.
- `PowerPlanPanel.tsx`: the tune loop and the combining of results (`runPowerPlan`) now run on the page, which is light work (it adds up numbers; the battles all happen in the workers). A run number (`runIdRef`) marks every run. Stop, a new run and closing the Lab bump it, so a stopped run's late results are ignored and saved nowhere. The old single worker and `batchCancelledRef` are gone. Run all Worlds 5 to 8 makes one pool and runs its steps in a loop, saving the result and the batch state after each step, so Resume works as before.

## What was tested (headless Chrome with real Web Workers, 4 core machine shared with other jobs)

Script: `tools/lab-speed/browser/s112_s113_panel_test.py`. The reference numbers come from the unpatched 82d82d1 code in Node (`tools/studio-tests/pp_cell_await.mts`) and from the unpatched built Studio in the same headless Chrome (one worker).

| Run | Result (same everywhere) | Whole-result hash (Node, old build in Chrome, new build at 1, 2 and 4 cores) |
|---|---|---|
| W8-L1 Hard, Tune to ramp (4 seeds) | health 0.448, Lab 100 / 85.1 | `cc7cef7fe009f12e` identical in all 5 |
| W4-L1 Expert, Tune to ramp (3 tries) | health 0.296, Lab 100 / 85.5 | `cba226883c51b08b` identical in all 5 |
| W8-L1 Hard, "Without" newest tower (8 seeds, the alarm) | Lab 77.5 / 58.0 | `7ae08d5d8a98c4ce` identical in all 5 |

The "Copy results" text from the saved results was also identical (same hash) between the old build and the new build at 1, 2 and 4 cores.

Other checks that passed:
- Stop during a Tune run: 4 workers were alive, 0 after Stop, the Run button came back, no result saved, and nothing saved 8 seconds later.
- Closing the Lab (Close button) during a run: 4 workers created, 4 ended, 0 alive, nothing saved.
- Run all Worlds 5 to 8: step 1 (W5-L1 Hard tune, health 0.206) saved, then Stop (0 workers alive, "Resume Worlds 5 to 8" shown), Resume ran step 2 (W5-L1 Hard alarm) from the saved health 0.206, saved it, and Stop again left 0 workers.
- "Using 4 cores" (also "Using 2 cores", "Using 1 core") shows during a run.
- No page errors; the only console errors are the expected missing favicon and blocked speech worker on this computer.
- `npm run lint` and `VITE_BASE_PATH=/rift-runners-studio/ npm run build` pass.
- The diff against 82d82d1 touches only the four files above.

## Speed (rough: other agents were using the same 4 cores)

| Run | Old, one worker | 4 workers |
|---|---|---|
| W8-L1 Hard, Tune (4 seeds) | 31.5 s | 18.4 s (1.7x) |
| W4-L1 Expert, Tune (3 tries) | 80.5 s | 32.3 s (2.5x) |
| W8-L1 Hard, 8-seed alarm | 57.9 s | 26.6 s (2.2x) |

Two cores gave about 36 s, 74 s and 36 s on the same three runs. Timings moved by 20 to 30 percent between repeats because of the shared machine. The gain is largest for 8-seed runs and for Tune runs with several tries, and smaller for a one-try Tune of 4 seeds, because the slowest seed sets the pace.

## What differs from the first version of the S-112 prompt

- Workers start when a job needs one, up to the pool size, instead of all at once. "Using N cores" shows the pool size.
- The worker's `error` message carries no job number, so the pool ties an error to the job that worker is running.
- The panel uses a run number (`runIdRef`) instead of `batchCancelledRef`, and a pool instead of `workerRef`. The panel's `LabWorkerMessage` import is gone because the panel no longer listens to worker messages itself.
- The Lab's Power Plan panel stays mounted (just hidden) when you switch tabs, so "closing the panel" means the Lab's Close button. That is what ends the pool.
- The old `run_power_plan` worker handler is kept but the panel no longer uses it.
