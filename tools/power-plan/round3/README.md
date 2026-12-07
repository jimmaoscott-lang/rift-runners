> Note (Dec 7): this README describes the second pass of fix round 3 (archived in `docs/archive/fix-round-3-second-pass/`). The scripts for S-127 are `queue.sh`, `summarize.py` and `make_s127.py` in this folder.

# Power Plan fix round 3 tools (December 7, 2026, Opus)

Scripts and raw results behind `docs/balance-sweeps/2026-12-07-fix-round-3.md` and the prewritten code in `studio-code/S-FR3a/` and `studio-code/S-FR3b/`. They only read the Studio clone (8eddb92); every change goes into scratch copies.

## Setup

```bash
W=/path/to/scratch; R=$W/studio                      # read only clone of rift-runners-studio at 8eddb92, npm install done
T=<this repo>/tools/power-plan/round3; LS=<this repo>/tools/lab-speed
cd $W && ln -sfn $R/node_modules node_modules && mkdir -p out res
mk() { git clone -q $R $1 && ln -sfn ../studio/node_modules $1/node_modules; }
mk base                                                   # unchanged
mk fr3a && python3 -I $T/tuner_patch.py fr3a/src/balance/powerPlanRunner.ts B && python3 -I $T/panel_patch.py fr3a a
mk fr3b && cp fr3a/src/balance/powerPlanRunner.ts fr3b/src/balance/ && cp fr3a/src/components/PowerPlanPanel.tsx fr3b/src/components/
python3 -I $T/ion_patch.py fr3b && python3 -I $T/drone_patch.py fr3b && python3 -I $T/bot_air_patch.py fr3b
python3 -I $T/tower_dmg_patch.py fr3b nova 0.8 && python3 -I $T/tower_dmg_patch.py fr3b starfall 0.95
python3 -I $T/panel_patch.py fr3b b && python3 -I $T/balance_patch.py fr3b $T/results/new_default_balance.json
$LS/bundle.sh $W/fr3b $T/pp_par.mts out/pp_fr3b.mjs
```

The full rerun used a copy called `final`: fr3b without `panel_patch.py b` and `balance_patch.py` (text, storage keys and starting healths only; no number in a run with a given health changes).

## Scripts

- `pp_par.mts`: Power Plan runs over worker threads for the S-112 `runPowerPlan(options, getParts)`. `one LEVEL DIFF MODE [SCALE]` or `batch LEVEL:DIFF,...` (tune, then the alarm modes at the tuned health; env MODES, TUNESEEDS, ALARMSEEDS, SCALES). One JSON line per run with headline numbers, tune tries, per-seed plans, damage shares, leaks and a sha of the whole result.
- `tuner_patch.py RUNNER VARIANT`: Tune to ramp changes. A = 8 seeds only; B = 8 seeds, stop within 2.5, fitted aim, no repeated health (chosen, S-FR3a); B4 = B on 4 seeds.
- `ion_patch.py ROOT [SECONDS] [BOTVALUE]`: Ion Beam Phase Break (sim.ts, bot.ts, plannedDefs.ts).
- `drone_patch.py ROOT [BONUS] [BOT]`: Drone Bay air bonus x1.6, and the robot's damage table counts air bonuses.
- `bot_air_patch.py ROOT`: the robot's air answer must do half damage or more to each flier (Power Plan rules only).
- `tower_dmg_patch.py ROOT TOWER FACTOR`: multiply one planned tower's damage.
- `w8l4_patch.py`: experiments not adopted (Prism Drake count, Nova alone).
- `panel_patch.py ROOT a|b`: Lab text, header comment and saved-results keys.
- `balance_patch.py ROOT FILE.json`: writes the new Hard and Expert starting healths into PLANNED_DEFAULT_BALANCE.
- `make_edits.py BASE NEW STUDIO_PATH COMMIT OUT`: writes a FIND and REPLACE edits file and proves it rebuilds the new file exactly.
- `apply_edits.py FILE EDITS`: applies an edits file to a copy of a Studio file (used to check that the S-FR3a then S-FR3b edits rebuild the files in `studio-code/S-FR3b/HASHES.txt`).
- `diag_good.mts LEVEL DIFF SCALE EXCLUDE`: what the 75th-percentile plan builds and what gets past it, per seed.
- `waves_dump.mts`: planned waves per level.
- `grade.py FILES`: grades batch results against the Power Plan rules (markdown tables).

## Results (`results/`)

- `repro_lab4.*`: today's code (8eddb92, S-124 in), Lab procedure (4-seed tune, 8-seed alarms), must-fix and watch cells.
- `tune_base4.*`, `tune_B.*`, `holdout.*`: tuner test (old tuner vs tuner B, each chosen health checked on 8 held-out seeds).
- `ion3_fixed.*`, `fix1_must.*`, `fix2.*`, `fix3.*`, `f3drakes.*`, `f3nova.*`, `v1.*` to `v5.*`, `fix3_w8l3.*`, `base_w8l3.*`: fix experiments (see the report, section 3).
- `diag_*.jsonl`: 75th-plan diagnostics.
- `full_w78.*`, `full_w56.*`, `full_w4.*`, `full_w4_control.*`: the full rerun on the final code. `full_times.txt`: wall clock.
- `confirm_ho.*`: must-fix and watch cells on 8 more seeds (909 to 2323).
- `lc_base.txt`, `lc_fr3b.txt`, `lc_fr3b_final.txt`, `lc_diff.txt`: Balance Lab same-numbers check (`tools/lab-speed/lab_cells.mts`, Lab seed 101, W1-L1, W2-L5, W3-L4, W3-L5, W3-L6, all difficulties). `lc_fr3b_final.txt` is the final S-FR3b files, new starting health included: identical to 8eddb92.
- `grade_w5_w8.md`, `grade_w4.md`: `grade.py` output for the full rerun.
- `new_default_balance.json`, `sheet_changes.md`: the numbers for the power sheet and PLANNED_DEFAULT_BALANCE.
