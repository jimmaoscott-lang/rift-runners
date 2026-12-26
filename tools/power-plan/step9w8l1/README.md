# W8-L1 Rift Edge: stage 1 Lab tools (Dec 25, 2026)

Everything the brief (`docs/BRIEF-W8-L1.md`) ran. The Studio repo is never changed; all runs use a scratch copy.

## Set up

1. Clone the Studio, run `npm install --legacy-peer-deps`. Copy its `src` to a scratch folder and link `node_modules`.
2. Set `ROOT=<scratch> TSX=<Studio>/node_modules/.bin/tsx` and a `TMPDIR`. `MAP` defaults to `./map.json`.
3. For the Intel cards plan, add two lines to `INTEL` in the scratch `src/balance/testPlans.ts`: `riftwraith: ['ion', 'photon', 'prism'], voidhulk: ['photon', 'phasesniper', 'ion'],`. Stage 2 puts them in the game file.

## Files

| File | What it is |
|---|---|
| `setup.mts` | Builds the scratch w8-l1 from the built w7-l5 with the planned Photon Cannon, Rift Wraith and Void Hulk. Env: MAP, EXCLUDE, PHOTON_JSON, WRAITH_JSON, HULK_JSON, PHOTON_LIM, BUILT |
| `mkmaps.py`, `m1.json`, `m2.json`, `mapcand.mts` | Road sketches and their scores. E of `m2.json` was picked (0.97) |
| `map.json`, `draw.py` | Sketch E and the picture `docs/W8-L1-map-sketch.png` |
| `mkwaves.py`, `waves_draft.json` | **The draft waves in the brief** (mix v2, `EASY=0.5 XC=1.1 CHRONO=0.4 H=0.12,0.28,0.32,0.36`). `tries/` holds the earlier ones |
| `mkpool.py`, `wordcheck_w8l1.py` | Writes the pool into `docs/word-plan.json` and checks it. Do not run `tools/word_plan/build.py` |
| `mkplans.py`, `fixp.sh`, `planopt.mts` | Hand start plans, moving them to legal ground, the plan search |
| `sw.sh`, `r3.sh`, `p40.sh`, `tp_one.mts`, `tp_plan.mts`, `plandump.mts` | Robot sweeps, Rule 3 rows, one plan on 40 fresh rolls, Test Plans |
| `mkwalls.py`, `wrap.mts` | The 30 wall plans; `WAVES=./waves_draft.json tsx wrap.mts groundhold w8-l1 smart/A_draft.json results/gh/walls/*.json` |
| `smart/` | `A_draft` (Photon and Ion Beam), `C_draft` (no Photon), `E_draft` (no Ion Beam), `B_draft` (careless) |
| `results/` | `r3/`, `gh/`, `tp.txt`, `plans40.txt`; `final/`, `final2/` and `mix/` (robot); `c1` to `c3`, `easy/` and `r3_v1/` (first mix) |

A 2-seed robot cell takes about a minute on one core; run four side by side.

## Stage 1b (Dec 25): the traced map

Set `MAP=./map_traced.json` for every tool. `map_traced.json` is written by `tools/placement/w8l1/make_map.py`.

| File | What it is |
|---|---|
| `waves_traced.json` | **The waves and health after stage 1b:** the draft waves, health 0.12 / 0.30 / 0.36 / 0.38 |
| `smart/*_traced.json` | The smart plans on the painting. A and E were improved with `planopt.mts` (ITER=150, SEED=7, Expert 0.38); B and C are the sketch plans moved to legal ground with `fixp.sh` |
| `results/traced/` | `s1.txt`, `s1` to `s3` (robot sweeps), `p40_*.txt` (40 rolls; `_firstfit` is the sketch plan before the search), `r3h36/` and `r3h36.txt` (Rule 3 at Hard 0.36), `r3/` and `r3_ion.txt` (the same at 0.38), `gh_traced.txt` and `walls/` (ground-hold check), `search/` (2,000 tries on each of eight walls), `tp_*.txt` (Test Plans), `smart_enh.txt` (plans on Easy, Normal, Hard), `opt/` (plan search logs) |

## Dec 26 (Test 205): Mr. Scott's Hard win

| File | What it is |
|---|---|
| `smart/scott_hard_guess.json` | Claude's guess at his build from his screen picture (2 Sonic Cannons and 2 Poison Fogs at the first corners, 3 Drone Bays, Radar, Gamma Ray, Ion Beam). The buy order is a guess and it loses in the Lab |
| `planopt_types.mts` | `planopt.mts` with env TYPES=a,b,c: the search may only add those towers |
| `smart/six_towers_80.json`, `smart/six_towers_100.json` | The best builds the search found from his six towers (80% and 100% reader). Both win Hard 0.36 with the Anchor at 19 or more |
| `plan_cr.mts` | `plan.mts` with env CR (start crystals) and XW (extra words a wave) |
| `results/hard040/` | Hard at 0.40: the robot's Rule 3 rows for the Ion Beam and the Photon Cannon, and plans A, C, E, B on 40 rolls |
