# W4-L5 The Leviathan Deep brief tools (December 13, 2026, Opus)

Scratch copy of the Studio at 7722e98 in `/home/claude/tests/scratch` (`node_modules` linked from `/home/claude/tests/studio`), with `lab_patch_sim.diff` and `lab_patch_bot.diff` applied. Lab only; nothing here is game code.

Lab patches (scratch only):
- sim: Eel Strike (`leapsTraps`) is never held by a Golem and takes no Spike Pit damage; the Leviathan (`noHold`) is never held; Deep Call (3 Eel Strikes at 2/3 and 1/3 health, `globalThis.__LEV`); deep water (`level.waterPolys`): only a `waterOnly` tower (the Net Boat) may stand there.
- bot: no tower spots on deep water; on `level.separateRoads` maps the kill box always has a second centre more than 500 px away and splits towers 50/50, and the robot owns one Lens per road; each Lens moves to the free spot nearest its side's air towers (`globalThis.__LENS_FIX`, on unless `NO_LENS_FIX=1`). The robot has no water spots, so it never builds the Net Boat.

Files:
- `setup.mts`: scratch `LEVELS['w4-l5']` from the built Barnacle Wreck plus the Net Boat, Leviathan (draft 1,600), Pirate Wraith and the Eel Strike, the `w4-boss` pool from `docs/word-plan.json`, `map.json` (env `MAP`; `MAP=./none.json` keeps Barnacle Wreck's roads) and a wave file. Env `EXCLUDE`, `EEL_JSON`, `LEV_JSON`, `WRAITH_JSON`, `NET_JSON`, `LEV_CALL`, `NO_LEAP=1`, `LENS_RANGE`.
- `mkmaps.py`, `m1.json`, `mapcand.mts`, `runc.sh`: map sketches and the coverage score (`results/m1.out`). `m2.json`: the chosen road with a trench or no water. `map.json` = `map_bays.json`: the chosen sketch with two deep bays and `separateRoads`. `draw.py OUT.png` draws `docs/W4-L5-map-sketch.png`.
- `mkwaves.py`: `waves_plan.json` (planned waves, two roads) and `waves_v1.json` (with Eel Strikes). `waves_v2` to `v4`: wraiths halved and/or east road only. `v5` = v2. `v6`: halved, east road (the draft). `waves_v7easy.json`: a lighter Easy list (not used). `waves_draft.json`: v6 plus the draft health. `waves_wreckhealth.json`: v6 at Barnacle-like health for the Golem test on Barnacle Wreck's roads.
- `score.mts LEVEL DIFF h1,h2 WAVES`: winning plans (tools/difficulty/score.mts) on the scratch level. `diag.mts DIFF H WAVES`: one seed, best plan's leaks and damage, random plans' leaks. `tp.mts WAVES`: Test Plans. `coarse.sh`, `batch1.sh`: the runs below. `hpshare.py WAVES`: wave health, flier and eel share.
- `results/`: `coarse/` (2-seed sweep, v5), `draft/` (8-seed Hard and Expert, 4-seed Easy and Normal, rule 3, Golem with and without leap), `tp/` (Test Plans: this map and Barnacle Wreck's roads, leap and no leap, camo on and off).
