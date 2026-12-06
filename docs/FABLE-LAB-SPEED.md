# Fable Review 2: Speed Up the Balance Lab Without Changing Its Results

Written by Claude (the project's director) on December 6, 2026, for a one-time outside look by Claude Fable. The Balance Lab is now the main balancing tool, and a full run of Worlds 5 to 8 took all night in Mr. Scott's browser. Fix round 3 and the World 4 rerun will need more runs like it, at 8 seeds instead of 4. Mr. Scott wants to know if the Lab can run faster **while giving exactly the same answers.**

## The one rule

**Same inputs, same numbers.** For the same level, difficulty, health, Lab seed and settings, a faster Lab must print the same random plans win, the same best plan, the same Lab W / A and the same golden plan results, to the last digit. Same number of random plans, word rolls and seeds; same robot choices; same battle rules; same 0.05 second step. A speedup that moves any number, even slightly, does not count as a speedup here. List it separately under "Changes that would move numbers" so Claude can weigh it, and say how much it would move them.

## Your job

Read, measure and test. Give recommendations only. Change no game code.

- **Read only:** `jimmaoscott-lang/rift-runners-studio` (the game, built by Google AI Studio). Clone it, build it, run the Lab headlessly. No pushes, pull requests or edits there, ever. Every what-if goes in a scratch copy outside the clone.
- **Write one file:** `docs/FABLE-LAB-SPEED-RECOMMENDATIONS.md` in this repo (`jimmaoscott-lang/rift-runners`). You may also add your scripts under `tools/lab-speed/`. Touch nothing else here.
- **Delivering it:** if you can push to this repo, commit only those files to a new branch named `fable-lab-speed` and open a pull request to `main`. If you cannot push, give the whole file to the person running you so they can send it to Mr. Scott.
- **No student data, ever.** Both repos are public.

## Read first

1. `CLAUDE.md` (project rules and the Claude and AI Studio arrangement)
2. `docs/STATUS.md`, then `docs/balance-sweeps/2026-12-06-lab-w5-8-s100-review.md` (the overnight run) and the top of `docs/POWER-PLAN.md`
3. `docs/FABLE-RECOMMENDATIONS.md` (your earlier review; its timings and its `engine_harness.ts` setup may help) and `docs/BOT-FIX-PLAN.md`, idea 58 "Speed and caching"
4. `tools/studio-tests/README.md` (setup and scripts) and `tools/power-plan/README.md`
5. In the Studio repo: `BUILD.md` section "Mr. Scott's decisions" (settled), then `src/balance/sim.ts`, `src/balance/bot.ts`, `src/balance/labRunner.ts`, `src/balance/labTypes.ts`, the Lab worker, `src/balance/planned/`, and `BalanceLabScreen.tsx` (the Power Plan tab, Tune to ramp and Run all Worlds 5 to 8 buttons from S-94 to S-100)

## What to find out, most important first

1. **Where does the time go?** Profile one Lab cell (suggest W8-L1 Hard and W3-L3 Expert, seed 101) and one Power Plan "Tune to ramp" step. Split the time between the battle step, the robot's plan building and search, word rolls, copying level data, and anything else. Count how many battles one cell plays and how long each takes.
2. **Is any work repeated?** For example: the same plan replayed on the same roll more than once, placement spots or trail data recomputed every battle, level data deep-copied for every plan, plans that the search has already scored scored again.
3. **Can it run in parallel and still match?** Chromebooks and home laptops have 2 to 8 cores; the Lab uses one Web Worker. Check how random numbers are drawn. If one random stream runs through plans in order, splitting the work across workers would change the numbers unless each job gets its own stream that does not depend on order. Say exactly what would need to change and whether today's numbers can be kept.
4. **Hot loop fixes inside the sim:** distance checks, target searches, array allocation per step, closures, string keys, sorting. Only changes that give bit-for-bit the same results. Watch for floating point order: reordering a sum can change the last digit and flip a close battle.
5. **Early stops that cannot change a result:** a battle that is already lost or won with nothing left that can change the score. Only if the reported numbers stay identical (Anchor percent, kills, damage report from S-96, unspent crystals, every field Copy results shows).
6. **Browser issues:** anything that slows the worker in Chrome (messages too big or too often, saving progress too often, the tab being throttled when hidden). The first Run all Worlds 5 to 8 was lost when AI Studio paused its preview, so it now runs in a normal Chrome tab.

Out of scope: fewer plans, fewer rolls or seeds, a bigger time step, a different robot, and the "one shared engine" idea from your first review (it changes the rules the Lab uses). Mention any of these only under "Changes that would move numbers."

## How to prove a speedup keeps the numbers

For each speedup you recommend, show on your scratch copy:

1. `golden_plans.ts check tools/studio-tests/golden_9fe0712.json` gives the same results before and after (if golden plans already moved because of later Studio changes, save a fresh set first on the unchanged scratch copy, then check against that).
2. `s87_cells.ts` with `LABSEED=101` and `LABSEED=202` over all built levels prints identical lines before and after (diff the output files).
3. At least two Power Plan cells (for example W4-L1 Expert and W8-L1 Hard, 4 seeds, the Tune to ramp search) print identical results.
4. Time before and after, on the same machine, at least three runs each. Report the median.

## What to write in `docs/FABLE-LAB-SPEED-RECOMMENDATIONS.md`

Plain English. Mr. Scott does not code; Claude reads the technical parts. No em dashes, no "not X, it's Y" sentences, no paragraphs that begin with "On".

1. **Summary for Mr. Scott:** five lines at most. How much faster the Lab could get, how sure you are, and whether the numbers stay the same.
2. **Where the time goes:** the profile, as a short table.
3. **Ranked speedups that keep the numbers.** For each: what to change (file and function names), the time saved on your runs, the proof it matched (which checks, which seeds), how big a change it is for AI Studio, and what could go wrong if AI Studio builds it carelessly. Write each one so Claude can turn it into a small AI Studio prompt with one job.
4. **Changes that would move numbers:** listed apart, with how much they would move them.
5. **What you ran:** commands, settings and machine, so Claude can repeat them.
6. **What you did not get to.**

Claude reads the file in its next session, repeats the identical-results checks, and turns the speedups Mr. Scott approves into AI Studio prompts.
