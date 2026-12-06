# Lab speed tools (Fable review 2, December 6, 2026)

Scripts behind `docs/FABLE-LAB-SPEED-RECOMMENDATIONS.md`. They only read the Studio clone. Every change is applied to a scratch copy of the Studio's `src` folder.

## Setup

```bash
W=/home/claude/tests/lab-speed            # any work folder outside the Studio clone
R=/home/claude/jimmaoscott-lang/rift-runners-studio   # the read only clone, npm install done
T=<this repo>/tools/lab-speed
mkdir -p $W/out $W/res && cd $W && ln -sfn $R/node_modules node_modules
mk() { mkdir -p $1 && cp -r $R/src $R/package.json $R/tsconfig.json $1/ && ln -sfn $R/node_modules $1/node_modules; }
mk base                                                        # unchanged copy
mk fast && python3 -I $T/fast_patch.py fast/src/balance/sim.ts ABCEDF   # the six battle step speedups
mk par && python3 -I $T/par_patch.py par/src/balance/powerPlanRunner.ts # per-seed split only
mk fastpar && python3 -I $T/fast_patch.py fastpar/src/balance/sim.ts ABCEDF && python3 -I $T/par_patch.py fastpar/src/balance/powerPlanRunner.ts
```

## Scripts

- `fast_patch.py SIM_TS [LETTERS]`: applies speedups A to F (described at the top of the file) to a scratch `sim.ts`. Letters let you time one speedup alone.
- `par_patch.py POWERPLANRUNNER_TS`: splits the Power Plan's per-seed work into `computePowerPlanSeedPart` and adds `runPowerPlanParallel`, which takes the seed results from a callback and combines them in seed order.
- `instrument_patch.py SIM_TS`: adds counters (battles, steps, repeats, time by purpose) to a scratch copy. `lab_cells.mts` and `pp_cell.mts` print them when present.
- `bundle.sh ROOT SCRIPT.mts OUT.mjs`: bundles a script against one copy into plain JavaScript. Use it for timing and for `node --cpu-prof`.
- `lab_cells.mts`: every Lab target cell (env `ROOT`, `LABSEED`, `LEVELS`, `DIFFS`, `EXTRAS=0` to skip the S-80 extras). Prints the headline numbers in full plus `sha`, a hash of the whole robot report (every plan and every battle result) and the extras. Two copies agree only if every `sha` agrees. Timing goes to stderr.
- `pp_cell.mts LEVEL DIFF MODE [SCALE]`: one Power Plan run (env `ROOT`, `SEEDS`). MODE is tune, all, no_newest, no_rail, no_flame or control. Prints the numbers in full plus a hash of the whole result.
- `par_run.mts lab` or `par_run.mts pp LEVEL DIFF MODE [SCALE]`: the same output as the two scripts above, with the work spread over worker threads (env `WORKERS`). Needs a copy with `par_patch.py` applied.
- `prof_summary.py FILE.cpuprofile BUNDLE.mjs [TOP]`: self time by function and the hottest lines of a `node --cpu-prof` run of a bundle.
- `browser/run_browser.sh ROOT OUTDIR 'CONFIG_JSON' WORKERS [REPEATS]`: runs one Power Plan run in headless Chromium inside real Web Workers. WORKERS 0 is today's single worker; 1 or more gives each seed its own worker. Needs a copy with `par_patch.py` applied.

## Examples

```bash
cd $W
$T/bundle.sh $W/base $T/lab_cells.mts out/lab_base.mjs
$T/bundle.sh $W/fast $T/lab_cells.mts out/lab_fast.mjs
LABSEED=101 node out/lab_base.mjs > res/lab_base_101.txt
LABSEED=101 node out/lab_fast.mjs > res/lab_fast_101.txt
diff res/lab_base_101.txt res/lab_fast_101.txt && echo identical

$T/bundle.sh $W/base $T/pp_cell.mts out/pp_base.mjs
$T/bundle.sh $W/fastpar $T/par_run.mts out/par_fast.mjs
SEEDS=101,202,303,404 node out/pp_base.mjs w8-l1 hard tune 0
WORKERS=4 SEEDS=101,202,303,404 node out/par_fast.mjs pp w8-l1 hard tune 0     # same line, same sha

LEVELS=w3-l3 DIFFS=expert node --cpu-prof --cpu-prof-dir=prof out/lab_base.mjs
python3 -I $T/prof_summary.py prof/*.cpuprofile out/lab_base.mjs 40
```

For `s87_cells.ts` and `golden_plans.ts` (in `tools/studio-tests/`), make a folder per copy with `studio` and `scratch` links pointing at that copy plus a `node_modules` link, and run them there. Strip the trailing seconds field from `s87_cells.ts` lines before `diff`.
