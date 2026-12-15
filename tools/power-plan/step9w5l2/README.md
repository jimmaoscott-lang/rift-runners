# W5-L2 Lava Steps brief: Lab tools and results (Dec 15, 2026)

Used for `docs/BRIEF-W5-L2.md`. Everything runs on a scratch copy of the Studio code (Studio a10568b, with `bot.ts` returning `allEvaluated`), never on the Studio repo. Scratch at `/home/claude/tests/scratch` (env `ROOT`); tsx from a Studio clone's node_modules.

## Setup

- `setup.mts`: builds a scratch `w5-l2` from the built W5-L1 (Cinder Gate): World 5, locks er ir ur, rune share 0.28, start 640, the planned Rocket Launcher (Swarm Rockets locked), Lava Drake and Cinder Swarm, words from `docs/word-plan.json`. Env: `MAP` (default `./map.json`), `EXCLUDE`, `DRAKE_JSON`, `SWARM_JSON`, `ROCKET_JSON`. A waves file's `wavesEasy` goes to `wavesByDifficulty.easy`, `balance` and `start` override the plan.
- `dump_plan.mts`, `dump_waves.mts`: print or save the locked Power Plan's W5-L2 (`waves_plan.json`).
- `wordcheck_w5l2.py`: word check of the W5-L2 pool (0 flags). Never run `tools/word_plan/build.py` (older source).

## Map

- `mkmaps.py` (`m1.json`, long zigzags, one and two rifts), `mkmaps2.py` (`m2.json`, stair maps: V and Z families), `mkmap_final.py` (the chosen sketch `map.json`, plus pool tries `map_r70.json`, `map_r110.json`; env `PX`, `PY` move the pool; the chosen pool is `PX=0.68 PY=0.53`).
- `mapcand.mts FILE [i]` and `runc.sh FILE`: coverage scores (`m1.out`, `m2.out`). `draw.py` drew `docs/W5-L2-map-sketch.png`.

## Waves and health

- `mkwaves.py` (env `VARIANT`): `waves_v1.json` (wraiths cut), `waves_v2.json`, `waves_v3.json` (each wave leads with a different creature, for the scout reports), `waves_v3s.json` (v3 with the swarm at 85%). **`waves_draft.json` is v3s with the draft health** (Easy 0.18, Normal 0.22, Hard 0.32, Expert 0.30).
- `score.mts`, `coarse.sh WAVES OUT` (2 processes; env `EH NH HH XH LS`), `r3.sh WAVES H OUT towers...` (rule 3 on Hard, 4 Lab seeds).
- `diag.mts DIFF H WAVES` (`PLAN=1` prints, `PLANOUT=f` saves the robot's best plan).
- `plan.mts PLAN DIFF h1,h2 [WAVES]` (smart plans; `ACC`, `FIX`, `SEEDS`, `V`), `smartopt.mts` (moves towers to better spots), `tp.mts WAVES` (Test Plans).
- `smart/`: `A.json` (best style; `A2_opt.json` is the same), `B.json` (careless), `robot_x036.json` and `A_opt.json` (the robot plan it came from), `A1.json` (a hand plan that lost; kept for the record).
- `results/`: `v1`, `v3`, `draft` (robot sweeps), `v1r3`, `v3r3`, `v3sr3` (rule 3); `results_tp_draft.out` (Test Plans at Hard 0.34) and `results_tp_final.out` (at the draft health).

## Next (stage 1b)

Trace the painted map (`tools/placement/README.md`), write `map_traced.json`, add the tower ground to the scratch `buildGround.ts`, and rerun with `MAP=./map_traced.json`: `coarse.sh`, `r3.sh ... tesla rocket harpoon`, `plan.mts smart/A.json expert ...` (after `smartopt.mts` re-places it), `plan.mts smart/B.json normal ...`, `tp.mts`.

## Stage 1b: the traced map (Dec 15)

- `map_traced.json`: the traced Lava Steps (written by `tools/placement/w5l2/make_map.py`). Run anything with `MAP=./map_traced.json`, and paste `tools/placement/w5l2/buildGround_w5l2.ts` into the scratch `src/data/buildGround.ts` as `BUILD_GROUND['w5-l2'] = [...]`.
- `smartopt.mts` now reads `WAVES` (default `./waves_v3.json`); stage 1b used `WAVES=./waves_draft.json`.
- `smart/A_fixed_traced.json` (plan A with illegal towers moved, `plan.mts FIX=1`), `smart/A_traced.json` (then re-placed, Expert 0.30, 95% reader; log `results_smartopt_traced.log`), `smart/B_traced.json` (plan B, illegal towers moved).
- **`waves_traced.json` is the draft waves with the new draft health** (Easy 0.16, Normal 0.22, Hard 0.34, Expert 0.34).
- Raw output in `results/traced/`: `A_x.out` (Expert sweep, report and fresh seeds), `AB_enh.out` (both plans, Easy to Hard), `robot/` (coarse sweep), `r3/` and `r3.log` (rule 3, Hard 0.34), `tp.out` (Test Plans, Easy 0.18) and `tp_e16.out` (Easy 0.16).
