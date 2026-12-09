# Fix round 4 tools (December 7 and 8, 2026, Opus director)

Mr. Scott's choice (Dec 7): fix the Rail stack by making the Rail Turret hit less hard. Not a field limit or a price change. No change to the Lab's targets either (Dec 8: "lets try it just lowering the rail damage"). Claude picks the amount from these runs.

One edit reaches everything: `DEFENDERS.rail` in the Studio's `src/data/level1.ts`. The real game (W2-L2 on) and the Lab both read it, and the Power Plan copy for Worlds 4 to 8 derives from it (`plannedLevels.ts`, fix D). The Lab's other rail-behavior towers (Harpoon, Missile, Arc Lance, Phase Sniper) do not change.

## Scripts

- `rail_patch.py ROOT FACTOR [PARTS]`: multiplies the Rail's damage (levels 1 to 3 and both specialties by default) in a scratch copy. Rounds to 0.1.
- `run_world.sh WORLD [FACTORS] [COMMIT]`: clones the Studio (read only) into `$SCRATCH` (default /tmp/r4), makes one copy per factor, bundles `../round3/pp_par.mts`, then runs Tune plus no_newest, no_rail, no_flame and control on Hard and Expert for the world's five levels at each factor. Defaults: factors `1.0 0.9 0.85 0.8`, Studio 897dc1a. Env `CELLS_OVERRIDE=w4-l4:hard,...` and `MODES` for small runs. Output `$SCRATCH/res/w#_r<factor>.jsonl` and `.log`, times in `w#_times.txt`.
- `rail_stack.mts`: real levels. `search` runs the Lab robot (Mr. Scott mode) and saves its top 20 plans, its best 3-Rail plans and its best no-Rail plans; `play` replays those fixed plans on a Rail-cut copy over 8 word-roll seeds.
- Grading: `python3 -I ../round3/summarize.py FILE.jsonl` (Hard fails at 15 or more under control on the 75th plan; Expert fails when the best plan without the tower is under 60).

Setup cost (measured Dec 7): npm install 14 s; one cell (tune plus 2 alarm runs) about 80 s on 4 cores; tune plus 4 alarm runs about 2 to 4 minutes. One world at 4 factors: about 1.5 to 2.5 hours.

## First results (Dec 7, Opus, Studio 897dc1a)

- W3-L4 Mistveil Gorge Expert, robot best plans (all three Piercing Rails, Rail 86% of damage): x1.0 win 100, Anchor 84 to 89 (matches Test 69). x0.85 Anchor 32 to 73. x0.8 Anchor 1 to 47. x0.7 nearly always lose. Best no-Rail plans lose at every factor. The level is very sensitive to the Rail.
- W4-L4 Hard (open since Dec 5): x1.0 health 0.299, without Rail 65 against control 90 (gap 25, fail). x0.8 retunes to 0.264, without Rail 93 against 95 (gap 2, pass).

## Helper sessions (one per world, Worlds 4 to 8)

Each helper works only on its own branch `claude/round4-w#` and writes only under `tools/power-plan/round4/results/w#/`. The director (Opus, main session) reads the branches, decides the factor and the per-cell fixes, and is the only one that writes to main.

Helper steps:
1. `SCRATCH=/tmp/r4 tools/power-plan/round4/run_world.sh N` in the background (it takes 1.5 to 2.5 hours). Do not edit the Studio clone except through the scripts' scratch copies.
2. When it finishes, rerun on 8 more seeds (`ALARMSEEDS=909,1111,1313,1515,1717,1919,2121,2323`, `SCALES=cell=<tuned health>`, MODES as needed) every Hard cell at x0.9 and x0.85 whose gap is between 10 and 20, so near-line calls rest on 16 seeds.
3. Copy the jsonl, log and times files into `tools/power-plan/round4/results/wN/`, and write `results/wN/SUMMARY.md`:
   - per factor, the `summarize.py` table;
   - per cell, a row: factor, tuned health, health change against x1.0 (percent), Rail damage share in the tune run, the no_rail gap (Hard) or best without Rail (Expert);
   - which factor first makes every Hard cell pass rule 3 for the Rail, and anything that fails for another tower (newest, Flamethrower);
   - plain language, no em dashes, no "not X, it's Y" sentences.
4. Commit (end the message with `Session-run-by: Mr. Scott` above the co-author lines) and push to `claude/round4-wN`. Never push to main. Never push, open pull requests or edit files in rift-runners-studio.

## After the helpers (Dec 9, Opus): Power Plan health and leftovers (S-141)

- `wave_count_patch.py ROOT LEVEL type=factor[,...]`: adds or replaces a level's row in `S98_WAVE_COUNT_FACTORS`.
- `first_wave_patch.py ROOT 'LEVEL:type=wave'`: experiment only (not shipped): holds a creature back until a wave number.
- `waves_dump.mts`: bundle with `../../lab-speed/bundle.sh`, then `ROOT=... node out.mjs w7-l1` prints each planned wave and creature traits.
- `leftovers_q2.sh` to `leftovers_q5.sh`: the run queues (16-seed alarms for the leftovers, then the final retunes).
- Results: `results/leftovers/` (`h085.json` helper healths at x0.85, `healths_final.json` the shipped table, `q2_*` to `q5_*`, `diag*.jsonl`, `w4l5_lens.*`, `fin_check.jsonl` hashes).
- Report: `docs/balance-sweeps/2026-12-09-power-plan-after-round4.md`.
