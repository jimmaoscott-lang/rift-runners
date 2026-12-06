# Lab reading extras (S-124, December 6, 2026)

Scratch test of the Balance Lab rule that counts battle orders, scout reports and Rift Seals as word reads (crystals only). Design and results: `docs/LAB-READING-EXTRAS.md`. These scripts only read the Studio clone; every change goes into a scratch copy.

## Files

- `readingExtras.ts`: the rule (word-equivalents per world, which levels, cards a level by world, the even spread over the wave gaps, master switch `LAB_READING_EXTRAS_ON`). Card schedule (Mr. Scott, Dec 6): 3 cards a level in World 3, 4 in World 4, 5 in World 5, every gap from Wave 2 in Worlds 6 to 8. The S-124 prompt asks AI Studio to add this exact file as `src/balance/readingExtras.ts`.
- `extras_patch.py SIM_TS`: copies `readingExtras.ts` next to a scratch `sim.ts` and patches `sim.ts` (import, extras rule and random stream, `runReadingExtras`, pay after the gap's words, optional `crystalsFromExtras` on wave snapshots). After S-124 is synced, the Studio's sim.ts should match a patched copy line for line.
- `measure_patch.py POWERPLANRUNNER_TS`: exports `buildContext` so `pp_extras.mts` can replay best plans. Changes no number. Apply it to every copy you compare.
- `lab_extras_cells.mts`: Lab target cells (built levels) with random plans win, best, good, Lab W / A, ramp target, fresh rolls, reading share of crystals, crystals from extras per battle, and `sha` (same hash as `tools/lab-speed/lab_cells.mts`). `PLANOUT` saves best plans; `PLANIN` replays saved plans on the same 20 fresh rolls (`samePlan`), which shows the crystal effect without search noise.
- `pp_extras.mts LEVEL DIFF MODE [SCALE]`: one Power Plan run (awaits the async `runPowerPlan` from S-111) plus the reading share for each seed's best plan.
- `schedule_check.mts`: prints the card slots for sample levels (W3-L5, World 4, W5-L1, W5-L2, World 6, W8-L5).
- `sim_ts.diff`: the sim.ts change on Studio 82d82d1, for reading.
- `results/`: raw output of the December 6 runs. `*_base` is unchanged Studio 82d82d1; `*_ext2` is the current rule (card ramp); `id_base`, `id_off2`, `id_ext2` and `pp_off2_*` are the same-numbers check (switch off must equal base). `old-schedule/` holds the first test (one card every gap from Wave 2), including `ns_*` with the Seal switched off.

## Setup and rerun

```bash
W=/tmp/agentD                                   # any scratch folder outside the Studio clone
R=/path/to/rift-runners-studio                  # read only clone with node_modules
T=<this repo>/tools/lab-extras; LS=<this repo>/tools/lab-speed
mkdir -p $W/out $W/res && cd $W && ln -sfn $R/node_modules node_modules
git clone -q $R base && ln -sfn $R/node_modules base/node_modules
git clone -q $R extras && ln -sfn $R/node_modules extras/node_modules
python3 -I $T/extras_patch.py extras/src/balance/sim.ts
python3 -I $T/measure_patch.py base/src/balance/powerPlanRunner.ts
python3 -I $T/measure_patch.py extras/src/balance/powerPlanRunner.ts
for c in base extras; do
  $LS/bundle.sh $W/$c $T/lab_extras_cells.mts out/lec_$c.mjs
  $LS/bundle.sh $W/$c $T/pp_extras.mts out/ppx_$c.mjs
  $LS/bundle.sh $W/$c $LS/lab_cells.mts out/lc_$c.mjs
done
# W3-L5, all four difficulties (about 1.5 minutes a seed per copy)
LABSEED=101 LEVELS=w3-l5 PLANOUT=res/plans101.json node out/lec_base.mjs > res/w3l5_base_101.txt
LABSEED=101 LEVELS=w3-l5 PLANIN=res/plans101.json node out/lec_extras.mjs > res/w3l5_ext_101.txt
# Power Plan cells (about 35 seconds each with 2 seeds; tune about 1 to 4 minutes)
SEEDS=101,202 node out/ppx_base.mjs w4-l5 expert all
SEEDS=101,202 node out/ppx_extras.mjs w4-l5 expert all
SEEDS=101,202 node out/ppx_extras.mjs w5-l2 hard tune
```

Same-numbers check: make a third copy with `LAB_READING_EXTRAS_ON = false` in its `readingExtras.ts`. Every Lab cell and every Power Plan cell must give the same `sha` as the unchanged copy. With the switch on, every built level except W3-L5 must still give the same `sha` (W1-L1 to W3-L4 have no extras).

Run at most 2 jobs at a time on a shared 4-core machine.
