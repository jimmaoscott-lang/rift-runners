# W5-L5 Titan Forge brief: Lab tools (Dec 17, 2026, Opus)

Used for `docs/BRIEF-W5-L5.md`. Runs on a scratch copy of the Studio (3540788), never on the Studio repo. Env `ROOT` = the scratch copy (`/home/claude/tests/scratch`, node_modules linked from a Studio clone); tsx from that clone.

- **Scratch patches** (run once on the scratch copy): `patch_titan.py ROOT` (the Titan's Eruption: 2 Fire Elementals at 2/3 and 1/3 health; env `TITAN_CALL_AT`, `TITAN_CALL_COUNT`, `TITAN_CALL_OFF=1`), `patch_locks.py ROOT` (locks by sound through `globalThis.__LOCK_GROUPS`, set by `setup.mts`). Lab only; stage 2 writes the real code.
- `setup.mts`: scratch `w5-l5` from the built W5-L4 with the planned Plasma Cannon (damage type set to physical, the brief's blast decision; `PLASMA_JSON` to try others), the Ashfall Titan (a Golem cannot hold it) and the Fire Elemental; locks ar, or, er, air by sound; pool from `docs/word-plan.json`. Env `MAP`, `EXCLUDE`, `TITAN_JSON`, `ELEM_JSON`, `ELEM_SLIP=1`, `SEP=1`.
- `mkpool.py`: writes the w5-l5 pool into `docs/word-plan.json` from the W5-L1 to W5-L4 entries. `wordcheck_w5l5.py`: the planned-level word check (0 flags).
- Map: `mkmaps.py` (`m1.json`, round spirals), `mkmaps2.py` (`m2.json`, square spirals), `mapcand.mts FILE i` (coverage score; `m1.out`, `m2.out`, `m3.out`), `map.json` (the sketch), `draw.py MAP OUT CAPTION` (drew `docs/W5-L5-map-sketch.png`).
- Waves: `dump_waves.mts` (`waves_plan.json`, the locked plan), `mkwaves.py` (hand mix scaled to the plan's total; env `H`, `K2`, `FE`, `EASY`, `OUT`). `waves_draft.json` = first order (used for the first sweeps), **`waves_v2.json`** = the brief's waves (each wave starts with a different creature) with the draft health.
- `score.mts`, `coarse.sh WAVES OUT`, `diag.mts DIFF H WAVES`, `plan.mts PLAN DIFF h1,h2 WAVES` (`ACC=0.95` for Expert), `r3.sh WAVES H OUT towers...`, `tp.mts WAVES` as in step9w5l4.
- `smart/A_draft.json`: plan A, the robot's best Expert plan at 0.21 on `waves_v2.json` (seed 101). `smart/robot_h020_101.json`, `robot_x020_101.json`: robot plans on the first waves (fire plasma).
- Slam freeze (Mr. Scott, Dec 17) added by hand to the scratch sim.ts after the spawn line: towers (not traps) within `TITAN_SLAM_R` (default 3) freeze for `TITAN_SLAM_T` (default 2) seconds. `results/v2/A_expert_slam.out`, `hard_slam.out`.
- `results/`: `c1/`, `c2/` (sweeps on `waves_draft.json`, plasma as fire), `draft/` (diag at 0.20, fire), `plasma/` (blast test), `v2/` (Easy 0.11, Expert diag and plan A on `waves_v2.json`), `r3/` (rule 3, Hard 0.19), `tp.out` (Test Plans).
