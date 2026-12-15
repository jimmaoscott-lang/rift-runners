# W5-L1 Cinder Gate brief: Lab tools and results (Dec 15, 2026)

Used for `docs/BRIEF-W5-L1.md`. Everything runs on a scratch copy of the Studio code (Studio 5a8080d), never on the Studio repo.

## Setup

- `patch_lab.py`: four Lab changes for the scratch copy only (fireproof means zero fire damage; a frost hit stops Magma Slug healing for 2 s; no trail defender on a bridge, in the sim and the robot).
- `setup.mts`: builds a scratch `w5-l1` level from W4-L5 (World 5, locks ar and or, start 640, Cryo Cannon added, Deep Freeze locked, words from `docs/word-plan.json`). Env: `MAP` (default `./map.json`), `EXCLUDE`, `SLUG_JSON`, `IMP_JSON`, `CRYO_JSON`.
- `wordcheck_w5l1.py`: word check of the W5-L1 pool (0 flags). Use this, never `tools/word_plan/build.py` (that rebuilds the word plan from an older source).

## Map

- `mkmaps.py`, `mkmaps2.py`, `mkmaps3.py`: sketch families (`m1.json` one crossing, `m2.json` and `m3.json` braids, `m4.json`).
- `mapcand.mts`, `runc.sh`: coverage scores. `draw.py` drew `docs/W5-L1-map-sketch.png`.
- `map.json`: the chosen braid (score 0.88). `map_r60.json`, `map_r90.json`: pool size tries. `map_nobridge.json`: control with no bridge rule.

## Waves and health

- `waves_plan.json` (planned), `waves_v1` to `waves_v4` (tries), `waves_v4easy.json`, `waves_draft.json` (the draft: v4 waves, half flocks on Easy, draft health). `mkwaves.py` writes them.
- `score.mts`, `coarse.sh`, `batch1.sh`, `batch2.sh`: winning plans by health. `hpshare.py`: health share by creature. `diag.mts`: why plans lose (`PLAN=1` prints the robot's best plan).
- `tp.mts`: Test Plans (Golem trap, Frost ambush, Build only, too strong alone).
- `plan.mts`: runs a smart plan (`smart/A3.json` best style, `smart/B.json` careless). `ACC` sets reader accuracy, `FIX=1` moves spots to the nearest legal one.
- `results/`: raw output of every run quoted in the brief (`final/` holds the draft numbers).

## Stage 1b: the traced map (Dec 15)

- `map_traced.json`: the traced Cinder Gate (written by `tools/placement/w5l1/make_map.py`). Run anything with `MAP=./map_traced.json`. `map_traced_weye.json`: the Warden in the eye (a rule 3 try; no help).
- The scratch copy also needs the traced tower ground: paste `tools/placement/w5l1/buildGround_w5l1.ts` into the scratch `src/data/buildGround.ts` (inside `BUILD_GROUND`).
- `smartopt.mts PLAN DIFF H OUT`: moves a smart plan's towers to better legal spots on the map. `smart/A_traced.json` is plan A re-placed for the traced map (Expert 0.26, 95% reader).
- `plan.mts`: `SEEDS=` runs other seeds (the fresh-seed check used 11,22,...,88).
- `traced1.sh` (draft health), `traced2.sh` (rule 3, Hard 0.24). Raw output in `results/traced/`.

## Stage 2: waves, health and the code that ships (Dec 15)

- The scratch copy now carries the real code (`tools/studio-tests/w5l1/s235_patch.py`, `s236_patch.py`, `s237_patch.py`) in place of `patch_lab.py`. `setup.mts` keeps a built Cryo Cannon and built creatures when it finds them.
- `mkwaves5.py` wrote the rule 3 tries `waves_s2a.json` to `waves_s2g.json` (a: fewer Ash Imps; b: wider imp gap; c: split flocks; d: a and b; e: a, with Gull Swarms spaced 0.8 (not run); f: a plus fewer Gull Swarms; g: fewer still). **`waves_s2.json` is f with the final health and start crystals; it is what S-238 ships.**
- `s2r3.sh NAME...`: rule 3 on the Tesla for each try (Hard 0.24). `s2health.sh`: the robot floor at candidate health. `s2final.sh`: every check at the final health (rule 3 for each tower on Hard 0.26, Test Plans, both smart plans).
- Raw output: `results/s2/` (`*_ctl.out` and `*_notesla.out` are the tries on the Lab before the Cryo slow; `final_*.out` are on the final code). `results_s2_*.log` are run logs.
