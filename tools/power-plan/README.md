# Power Plan tools (Dec 4-5, 2026, Opus)

Run from `/home/claude/tests` with a `scratch` copy of the Studio repo (node_modules installed) and `node_modules` linked there. Paths inside are hardcoded to that folder.

- `power_dump.ts`: dumps every built level and difficulty (wave health by creature, income by replaying the golden best plans at 40/60/80/100%) to `power_dump.json`.
- `mapscore.ts`: step 1b map measures (trail length, share of trail inside the best 8 tower spots for short/medium/long range, double-reach spots, straight runs, kill zones). Needs `export const __Sim = HeadlessBattleSim;` appended to the scratch sim.ts.
- `power_model.py`, `power_plan_spec.py` (planned defenders, creatures, levels), `power_plan.py` (one row per level and difficulty: power per 100 crystals with time in reach, fair power, carry ratio, without-newest ratio, counters, economy, pressure, target health) writes `power_rows.json`. `tune.py` sizes planned towers on the yardstick (15.5 at W3-L4 since fix D) and writes `scale.json`; run it before `power_plan.py`. `power_plan.py` applies fix D to built towers (env FIX_D=0 turns it off) and never to planned ones, which are already sized with time in reach. `fix.ts` (robot) skips planned stand-ins for D for the same reason.
- `build_sheet.py`: writes the xlsx imported into the Sheets artifact (Rift Runners Power Plan).
- `w4_patch.py`: patches the scratch copy for the World 4 robot test (stand-in defenders reuse built code through `behavior`, new creatures, W4-L1..L5 on today's maps, new economy; env ECON=0 turns the economy off). `w4x.ts LEVEL DIFF BAL SEEDS` (env EXCLUDE=type,type) runs one cell. `tune_w4.py` searches balance to the ramp; `alarm.py` runs the leave-one-out alarm.
