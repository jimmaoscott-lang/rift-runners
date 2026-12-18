# W6-L1 Skyport Docks brief: Lab tools (Dec 17, 2026, Opus)

Used for `docs/BRIEF-W6-L1.md`. Runs on a scratch copy of the Studio (b6c337d), never on the Studio repo. Env `ROOT` = the scratch copy (`/home/claude/tests/scratch`, node_modules linked from a Studio clone); tsx from `/home/claude/studio/node_modules/.bin/tsx`.

- `setup.mts`: scratch `w6-l1` from the built W5-L5 with the planned Drone Bay (damage type **electric**, the brief's call: drones zap, so a Hover Bot's shell does not halve them; `DRONE_TYPE` to try others), Sky Glider and Hover Bot, world 6 pay and kill cap (worldId `w6`), Drone Swarm locked (reward at W7-L1), pool and locks from `docs/word-plan.json`, rune share 0.15. Env `MAP` (default `./map.json`), `EXCLUDE`, `DRONE_JSON`, `GLIDER_JSON`, `BOT_JSON`, `SEP`.
- `mkpool.py`: writes the W6-L1 pool into `docs/word-plan.json` (64 real words, 12 runes, all runes noSpeak). `wordcheck_w6l1.py`: the planned-level word check (0 flags).
- Map: `mkmaps.py` (`m1.json`, 16 tries: hub size, sky width, trunk zigzags, dock heights), `runc.sh m1.json` (scores in `m1.out`), `mapcand.mts`. `map.json` = try 6 (score 1.05), Warden moved to (0.42, 0.80). `draw.py` drew `docs/W6-L1-map-sketch.png`.
- Waves: `dump_waves.mts` (`waves_plan.json`, the locked plan), `mkwaves.py` (hand mix scaled to the plan's total; env `K2`, `GL`, `BOT`, `EASY`, `H`, `OUT`). `waves_draft.json` = first sweep (one list). `waves_v1.json` = Easy list at 0.6 counts. **`waves_draft2.json`** = the brief's waves with health Easy 0.12, Normal 0.19, Hard 0.24, Expert 0.22.
- `score.mts`, `coarse.sh WAVES OUT` (env `EH NH HH XH`, `P`), `diag.mts DIFF H WAVES` (`PLANOUT`, `PLAN`), `plan.mts PLAN DIFF h1,h2 WAVES` (`ACC=0.95` for Expert, `FIX=1`, `SEEDS`), `r3.sh WAVES H OUT towers...`, `tp.mts WAVES`, `solo.mts TYPE u,v` (one Level 3 tower alone, Easy, Waves 1 to 3).
- `smart/`: `robot_x023_101.json` (robot's best Expert plan at 0.23, seed 101), **`A_draft.json`** (plan A: that plan with two Teslas swapped for Drone Bays), `B_draft.json` and **`B_fix.json`** (careless plan B, placed legally with `FIX=1`).
- `results/`: `c1/` (sweep with the wrong word pool, all 0: ignore), `c2/` (first real sweep, one wave list), `diag_*` (robot's best plans; `_notesla`, `_nozap` with towers left out), `v1/` (Easy list sweep, plan A and B, the robot plan R, Test Plans `tp.out`), `r3/` (rule 3, Hard 0.24, 2 seeds).

## Stage 1b (Dec 18, 2026, Opus): the traced map
- Scratch rebuilt on Studio 006d90b (c21d8d8 plus the three banked sprites): copy the Studio (no node_modules, .git, dist), link node_modules, and add the `w6-l1` rows from `tools/placement/w6l1/buildGround_w6l1.ts` to the scratch `src/data/buildGround.ts` (before `BUILD_PADS`). No other patch: W5-L5 is built in the Studio now.
- `map_traced.json` (from `tools/placement/w6l1/make_map.py`): run every tool with `MAP=./map_traced.json`.
- `waves_traced.json`: `waves_draft2.json` with Normal 0.20 (was 0.19). Health Easy 0.12, Normal 0.20, Hard 0.24, Expert 0.22.
- `plan.mts` takes `FIXR` (how far FIX may move a tower, default 0.12). The traced docks are small: plan A needed `FIXR=0.3`.
- `smart/A_fix2.json` (plan A on legal ground, 14 of 17 buys moved), `smart/B_traced.json` (careless plan B on legal ground).
- `results/traced/`: `A_*.out`, `B_*.out` (plans), `c1/`, `c2/` (robot sweeps), `r3/` and `r3.txt` (rule 3, Hard 0.24), `tp.out` (Test Plans).

## Stage 2 (Dec 18, 2026, Opus): the new Shock Trap, ground-hold, plan A
- Scratch on Studio fe5bebc (S-284 in), same set-up as stage 1b. `setup.mts` now deletes `trapPower` (it was copying Titan Forge's Spike Pit 0.5 and Fog 0.5); Skyport Docks runs at full trap power. `r3.sh` and `coarse.sh` take env `TSX`.
- `w6wrap.mts TOOL ...`: applies the setup (env `WAVES`, default `./waves_traced.json`), then runs `../trap-retune/<TOOL>.mts` (robot, run, groundhold) on `w6-l1`.
- `legal_spots.mts`: writes `results/s2/legal.json` (134 legal trap points, 64 tower grid spots), used to build the ground-hold walls by hand.
- **`smart/A_s2.json`**: new plan A, the robot's best Expert 0.22 plan on seed 404 (`results/s2/robot_x022_404.json`): 8 of 8, Anchor 19.4 at a 95% reader.
- `results/s2/`: `A_*.out`, `B_*.out` (old plans on the new rules), `robot_x022_*.json` and `R*_x*.out` (robot seeds 101 to 404), `A_v_*` (Drone Bay swaps), `walls/` and `gh_full_*.txt`, `gh_half_*.txt` (ground-hold, full and 0.5 trap power), `robot/` (floor at all four difficulties), `r3/`, `r3.txt`, `r3b/`, `r3b.txt` (rule 3, Hard 0.24, seeds 101 and 202, then 303 and 404).

## World batch (Dec 18, 2026, Opus)
- `plan.mts` takes `BUILT=1`: no setup, fight the level as the game file has it (scratch with S-290 and S-291).
- `dumplevel.mts` (env `ROOT`, `MODE=lab|built`, `OUT`): writes the level's fields (no words, cutscenes or card text) plus the Drone Bay, Sky Glider and Hover Bot, so the Lab level and the built level can be compared. Dec 18: no field differs.
