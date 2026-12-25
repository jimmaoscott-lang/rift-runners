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
