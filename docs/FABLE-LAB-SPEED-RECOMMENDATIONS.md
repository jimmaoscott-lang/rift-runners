# Fable Review 2: Speeding Up the Balance Lab With the Same Numbers

Written by Claude Fable, December 6, 2026, following `docs/FABLE-LAB-SPEED.md`. Studio code read at commit 280360f (robot v2.8). No Studio code was changed. Every test ran on scratch copies. Scripts are in `tools/lab-speed/`.

## 1. Summary for Mr. Scott

1. The Lab can run about 3.5 times faster on a 4-core computer and give exactly the same numbers. I measured 72.7 seconds down to 20.3 for one 8-seed alarm run in Chrome.
2. Two changes do it. Small fixes inside the battle code give about 1.5 times. Letting each Lab seed run on its own processor core gives the rest.
3. I am sure about "same numbers". Every built level at two Lab seeds, two Power Plan cells with Tune to ramp, and the golden plans all matched to the last digit.
4. I am less sure about the exact speed on your computer. A 2-core Chromebook would gain about 2.5 times. I did not test a real Chromebook.
5. Your last Worlds 5 to 8 run did 1,696 robot searches. That is about 4.5 to 6 hours on my test machine today and about 1.5 hours with both changes.

## 2. Where the time goes

Measured in Node 22 on a 4-core 2.3 GHz Xeon. One "robot search" is one `runBalanceBot` call: one Lab cell, or one seed of a Power Plan run.

| | W3-L3 Expert, Lab seed 101 (with S-80 extras) | W8-L1 Hard, Power Plan seed 101 |
|---|---|---|
| Total time | 11.8 s | 12.9 s |
| Battles played | 889 | 780 |
| Share of time inside battles | 95% | 96% |
| Battle steps (0.05 s each) | 1.73 million | 1.81 million |
| Time per battle, average | 11 ms | 16 ms |
| Exact repeat battles | 9 (1%) | 16 (2%) |
| Building plans, search bookkeeping, copying data | under 3% | under 3% |

Battles by purpose (count, share of battle time):

| Purpose | W3-L3 Expert | W8-L1 Hard |
|---|---|---|
| 200 random plans on the shared roll | 200, 18% | 200, 21% |
| The same 200 plans on their own rolls | 200, 17% | 200, 25% |
| Rail openings and test plan starts | 150, 21% | 148, 5% |
| Refine rounds (3 x 20 x 3) | 180, 26% | 180, 38% |
| Final checks on 5 rolls | 47, 5% | 47, 10% |
| Fresh rolls (S-80) | 40, 3% | not run in Power Plan |
| Break-even health (S-80) | 72, 9% | not run in Power Plan |
| Damage report replays (S-96) | not run in the Lab | 5, 1% |

Inside the battle step (W3-L3 Expert profile, share of all time):

| Where | Share | What it is |
|---|---|---|
| `stepWaveTick` body and its call | 57% | The step itself: creature loop, defender loop, range checks |
| `getDefenderStats` | 9 to 10% | Copies a tower's stats object for every tower on every step |
| `getCreatureDef` and `isCreatureFlying` | 2% (W3), 12% (W8) | Looks up a creature's data by name many times per step. Worse on planned levels, which check two tables |
| `Math.hypot` range checks | about 12% | "Is this creature in range" for every tower and creature |
| `SmoothPath.pointAt` | 3.5% | Finds each creature's spot on the trail every step |
| Garbage collection | 5% | Cleaning up the small objects made every step |
| Robot plan building (`bot.ts`) | under 2% | Fast already |

One Tune to ramp step is up to 6 tries, and each try is 4 robot searches. All of its time is robot searches, so the tables above describe it too. W4-L1 Expert took 3 tries (120 s under load); W8-L1 Hard took 1 try (35.8 s in Chrome).

What I looked for and did not find:
- **Level data copied per plan:** no. The level is copied once per pass, shallowly. Trail paths are cached.
- **Placement spots recomputed per battle:** no. Once per robot search.
- **Plans scored twice:** rare. 1 to 2% of battles are exact repeats (see 3.5).
- **Battles that run on after the result is settled:** no. A lost battle stops the moment the Anchor falls. A won battle needs the final wave cleared.

## 3. Ranked speedups that keep the numbers

Timing is the median of three runs. "Lab cell" is W3-L3 Expert, Lab seed 101, with extras. "PP seed" is W8-L1 Hard, seed 101, mode all.

### 3.1 Run each seed in its own worker (biggest gain)

**Why it keeps the numbers.** Random numbers are already independent per job. Each robot search gets its own seed from `getPowerPlanCellSeed` or `getLabCellSeed`, and each battle gets its own seed worked out from that. No random stream runs from one seed's search into the next. Nothing in `bot.ts` or `sim.ts` has to change, and today's numbers are kept.

**What to change (Power Plan first).**
- `src/balance/powerPlanRunner.ts`, `evaluateSinglePass`: split the loop body in two. A new exported function (my scratch name: `computePowerPlanSeedPart`) takes level, difficulty, health, excluded towers and one base seed. It runs `runBalanceBot` and the five damage report replays, and returns the fields the loop reads. The rest of the loop stays as it is and reads from those returned parts.
- Add an async twin of `runPowerPlan` that asks for the parts of all seeds at once and then calls the same combining code.
- `src/balance/labWorker.ts`: accept a "one seed" request and post the part back.
- `src/components/PowerPlanPanel.tsx`: keep a pool of workers, as many as `navigator.hardwareConcurrency` (at least 1, at most the number of seeds). The Tune loop and the batch list stay in order. Only the seeds inside one pass run side by side.

`tools/lab-speed/par_patch.py` makes exactly this split on a scratch copy, and `tools/lab-speed/browser/page.ts` is a working pool. Claude can lift both into the prompt.

**Time saved (headless Chrome, real Web Workers, W8-L1 Hard):**

| Run | Today | 4 workers | With 3.2 as well |
|---|---|---|---|
| Alarm, 8 seeds (no newest tower) | 72.7 s | 32.2 s (2.3x) | 20.3 s (3.6x) |
| Same, 2 workers | | | 28.3 s (2.6x) |
| Tune to ramp, 4 seeds | 35.8 s | | 12.8 s (2.8x) |

**Proof it matched.** The whole result object (every field Copy results uses, plus tune history, seed summaries and damage report) was hashed. Hashes were identical for one worker and for 2 and 4 workers, in Node and in Chrome:
- W8-L1 Hard, mode all, seeds 101 to 404
- W8-L1 Hard, no newest tower, seeds 101 to 808
- Tune to ramp on W4-L1 Expert (3 tries, health 0.296 chosen) and W8-L1 Hard (1 try, 0.448), seeds 101 to 404

**Size for AI Studio.** Medium. Three files. Split it into two prompts: first the split of `evaluateSinglePass` with no workers (Claude checks numbers are unchanged), then the pool.

**What could go wrong if built carelessly.**
- Combining seeds in the order they finish. The averages are sums in seed order (`anySum += vAny / seeds.length`), and the weapon table keeps the order weapons were first seen. Results must be put back in seed order before combining, or last digits and row order can move.
- Rounding or reformatting numbers on the way back from a worker. Post the raw objects. Do not use `toFixed` or JSON text with rounding.
- Sending the health before it is rounded. The worker must get the same `roundedB` the Tune loop uses today.
- Changing `bot.ts` or `sim.ts` "to help". They do not need to change for this.
- Starting more workers than cores on a Chromebook. It gets slower and hotter.
- Forgetting to stop the pool on Stop, on error and when the panel closes.

**Main Lab (built levels).** The same idea works one level up: each of a level's 16 cells is a separate robot search with its own seed, so cells can go to a pool and be shown in the usual order. I proved the pool runs robot searches with matching hashes, but I did not rebuild `runBalanceLab` (it also does live calibration and red-cell suggestions, which depend on earlier cells). Treat it as a second, later prompt.

### 3.2 Six small fixes in the battle step (`src/balance/sim.ts`)

Together: Lab cell 11.8 s to 7.6 s (1.54x). PP seed 12.9 s to 8.2 s (1.57x). All 56 built target cells: 1,135 s to 611 s at seed 101 and 1,099 s to 590 s at seed 202 (1.86x, four runs sharing the machine). Golden plans check: 61 s to 33 s.

Each is a separate small prompt. `tools/lab-speed/fast_patch.py` holds the exact edits, lettered the same way.

| | Change | Alone, Lab cell | Alone, PP seed | Risk if careless |
|---|---|---|---|---|
| A | `getDefenderStats`: return the stats object from the tower data. Today it returns a copy (`{ ...stats }`) on every call | 23% less | 9% less | Safe only while nothing writes to the returned object. I checked: no code writes to `st`. A later prompt that edits `st` in place would silently change the tower data for the rest of the run |
| C | Range checks: replace `Math.hypot(dx, dy) <= r` with a helper that compares squared distances first and falls back to the old `Math.hypot` test only in a one-in-a-million band around the edge (23 places inside `maybeCastHeroPowers` and `stepWaveTick`) | 16% less | 4% less | Dropping the fallback. Plain squared distance can differ from `Math.hypot` in the last digit and flip a creature in or out of range. The helper also needs r to be 0 or more, which is true everywhere today |
| B | Each creature keeps its own data record (`cfg`) from `spawnCreature`. Replace 19 `this.getCreatureDef(x.type)` lookups with `x.cfg` | 8% less | 7% less | None found. Creature data never changes during a battle |
| E | `SmoothPath`: work out each trail piece's direction once in the constructor. `pointAt` then reads it | 9% less | 5% less | Must store the same values worked out the same way (`Math.hypot(dx, dy) \|\| 1`, then `dx / d`). `bot.ts` has its own copy of the path class; leave that one alone |
| D | The two helper functions created inside every step (`tagNewProjectiles`, `mergeSplitChildren`) become ordinary methods | 9% less | 4% less | They must be called at the same two places with the same values |
| F | Each creature remembers which trail piece it was on, so `pointAt` starts looking there (creature movement call only) | 8% less | within noise | The walk must land on the same piece as today's halving search: the last piece that starts at or before the target. The patch shows the exact loop |

Single-run noise here is about 5 to 8%, so read the "alone" columns as rough sizes. A and C are the clear wins. F is the least sure and can be skipped.

**Proof it matched (all six together).**
1. `golden_plans.ts check tools/studio-tests/golden_9fe0712.json`: the 108 output lines are identical before and after. Two plans had already moved on the unchanged copy (W3-L2 Expert best, 16/20 66% to 15/20 58%; W3-L3 Expert best, 99% to 87% Anchor), so later Studio changes moved them. I compared before and after output directly. I did not save a fresh golden set.
2. `s87_cells.ts` with `LABSEED=101` and `LABSEED=202` over W1-L1 to W3-L4, all four difficulties: all 56 lines identical at each seed (seconds column removed before `diff`).
3. Tune to ramp, 4 seeds, W4-L1 Expert and W8-L1 Hard: identical result hashes for unchanged, faster, and faster with workers.
4. Each letter alone, and all six, on W1-L1 Easy and Expert, W3-L3 Easy and Expert, and W8-L1 Hard: identical hashes of the full robot report, which includes every plan and every battle result.

**Size for AI Studio.** Small each. One file, one function or one pattern per prompt. Order: A, C, B, E, D, then F if wanted. Claude reruns the checks after each.

### 3.3 Keep the tab awake and alive (reliability, speed not measured)

The Lab screen holds no wake lock and no Web Lock (I searched the code). Chrome can freeze or discard a background tab, and a Chromebook can sleep. I could not test this headless; it is known Chrome behavior.
- Hold a Web Lock (`navigator.locks.request`) while a run is active. Chrome does not freeze a tab that holds one.
- Ask for a screen wake lock (`navigator.wakeLock.request('screen')`) while a run is active, and ask again when the tab becomes visible.
- Keep the resume feature. It already saves after every batch step.

Small. `PowerPlanPanel.tsx` and `BalanceLabScreen.tsx` only. No numbers can change.

### 3.4 Small browser items

- **Saved results near the storage limit.** One 8-seed result is about 14 KB of text. `MAX_SAVED_RUNS` is 250, so a full list is about 3.5 MB against Chrome's limit of about 5 MB for the whole site. `saveRunsToStorage` ignores a failed save silently, so a run could be lost without a message. Show a warning when a save fails, or keep less text per run.
- **Elapsed timer.** Both panels redraw five times a second while running (`setInterval` at 200 ms). The Power Plan panel redraws its whole results list each time. Once a second is enough. It matters most on a 2-core Chromebook, where the page and the worker share cores.
- **Messages from the worker are fine.** Progress goes out every 20 battles, and Power Plan results are small.

### 3.5 Exact repeats (tiny)

1 to 2% of battles are exact repeats: the five damage report replays in `evaluateSinglePass` replay the best plan on the same five rolls the robot's final check just used, and a few refine changes produce a plan already played. A lookup of finished battles by plan, roll and settings would skip them and cannot change a number. Worth about 1 to 2%. Lowest priority.

### 3.6 Splitting one robot search across workers (described, not built)

This would help a single Lab cell or a single seed. It can keep the numbers, because the robot's one random stream is used only to build and change plans, never inside a battle:
- In `runBalanceBotInner`, build all 200 random plans first (same `rng` calls in the same order), then send the 400 battles to workers, then store results in plan order.
- Same for the Rail openings (their own stream) and for each refine round: make the 60 changed plans first, play them in parallel, then sort.
- The sorts must see the entries in the same order as today, because equal scores keep their original order.

It is a bigger change to the robot's core file and I did not prototype it. With 3.1 in place it adds little for batch runs. I would leave it.

## 4. Changes that would move numbers (or break "same number of rolls")

- **Stop break-even health early.** `countWinsAtScale` plays 8 rolls and only asks "4 or more wins?". Stopping once the answer is settled prints the same break-even label and ratio. It plays fewer battles, so it breaks the "same number of rolls" wording, and the hidden `simRuns` count and the progress bar change. Break-even is 9% of a Lab target cell; this would save about a third to a half of that. Moves no printed number. Claude's call.
- **Plain squared distance without the fallback (a shorter version of C).** Slightly faster. Could flip a range check when a creature sits within the last digit of a tower's edge. I saw no flips in testing, but it is not guaranteed, so it does not qualify.
- **One shared random stream per worker, or seeds combined in finish order.** Faster to write, and it would change results from run to run. Do not do this.
- **Out of scope by the directions, listed only for completeness:** fewer random plans or rolls, a bigger time step, a different robot, the shared engine. Tune on 8 seeds (planned for fix round 3) doubles Tune time; 3.1 more than pays for it.

## 5. What I ran

Machine: 4-core Intel Xeon 2.3 GHz (cloud container), Node 22.23, Playwright Chromium, Studio 280360f. Setup and script list: `tools/lab-speed/README.md`.

- Profiles: `node --cpu-prof` on bundled copies of `lab_cells.mts` (`LEVELS=w3-l3 DIFFS=expert`, seed 101) and `pp_cell.mts w8-l1 hard all 0` (`SEEDS=101`), read with `prof_summary.py`.
- Counts: `instrument_patch.py` on a scratch copy, same two cells, plus W1-L1 Easy and W4-L1 Expert.
- Same-numbers checks: listed under 3.1 and 3.2. `s87_cells.ts` and `golden_plans.ts` ran through `tsx` in one folder per copy; everything else ran as bundles.
- Timing: three runs each on an otherwise idle machine. Node for the single cell numbers, headless Chrome with real Web Workers (`browser/run_browser.sh`) for the worker numbers. The all-levels totals come from the `s87_cells.ts` seconds column while four runs shared the machine, so only their ratio is meaningful.
- Workload count: `docs/balance-sweeps/r2-raw/lab-w5-8-s100-results.txt` lists 40 Tune runs with 104 tries and 160 alarm runs: 104 x 4 + 160 x 8 = 1,696 robot searches. At 9 to 13 seconds each on this machine that is 4.5 to 6 hours. The file does not record run times, so the real time on Mr. Scott's computer is unknown.

## 6. What I did not get to

- **A real Chromebook or Mr. Scott's computer.** All timing is from one cloud machine. Heat, low-power cores and battery settings were not tested.
- **More than 4 cores.** An 8-core laptop should finish an 8-seed alarm faster still. Not measured.
- **A hidden or background tab.** Section 3.3 rests on known Chrome behavior.
- **The main Lab's cell pool** (`runBalanceLab`) and **splitting one robot search** (3.6). Described only.
- **A fresh golden plan set** for Studio 280360f. The saved set has two plans that moved before this review.
- **Test Plans and Size Check runs.** Not profiled. They use the same battle code, so 3.2 should help them too.
- **The 18% of time charged to the line that calls `stepWaveTick`.** Change D removed part of it. I did not find the rest.
