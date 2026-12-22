# W7-L1 Vault Gate brief: Lab tools (Dec 22, 2026, Opus)

Used for `docs/BRIEF-W7-L1.md`. Runs on a scratch copy of the Studio (cfc7afe), never on the Studio repo. Env `ROOT` = the scratch copy (node_modules linked from a Studio clone), `TSX` = that clone's `node_modules/.bin/tsx`, `TMPDIR` for the map tool. Python needs cmudict, wordfreq and pillow.

- `patch_stone.py ROOT`: run once on the scratch copy. Adds the stone rule to the scratch `src/balance/sim.ts` (a Rail hit does nothing to a creature with `railProof`).
- `setup.mts`: scratch `w7-l1` from the built W6-L5 with the planned Chrono Tower, Vault Guardian (`NO_RAILPROOF=1` turns the stone rule off) and Tomb Swarm. Env `MAP`, `EXCLUDE`, `CHRONO_JSON`, `GUARD_JSON`, `SWARM_JSON`. A waves file may carry `wavesEasy`, `balance`, `start`, `trapPower`.
- `mkpool.py`: writes the W7-L1 pool into `docs/word-plan.json`. `wordcheck_w7l1.py`: the planned-level word check (0 flags).
- Map: `mkmaps.py` (fork family; env `Y1`, `XW`, `Y2`, `T`, `MG`), `mapcand.mts`, `runc.sh`. `m1.json`, `m2.json` and their `.out` scores. **`map.json`** = the chosen sketch (m2 index 12, score 0.99). `draw.py` drew `docs/W7-L1-map-sketch.png`. `legal_spots.mts` errors on this sketch (not fixed).
- Waves: `dump_waves.mts` (`waves_plan.json`), `mkwaves.py` (env `K2`, `GUARD`, `SWARM`, `EASY`, `H`, `OUT`). **`waves_draft.json`** = the brief's waves, health 0.20 / 0.30 / 0.33 / 0.32, Shock Trap power 0.7. `waves_v1.json` = the first sweep.
- Sweeps: `coarse.sh WAVES OUTDIR` (env `EH`, `NH`, `HH`, `XH`), `score.mts`. Results `results/c1`, `c2` (full trap power, Normal 0.33 and others), `c3` (the draft file). Rule 3: `r3.sh` (`results/r3/`). `diag.mts`, `solo.mts`: robot plan detail (`results/diag/`).
- Plans: `plan.mts PLAN DIFF H1,H2 WAVES` (8 seeds; `FIX=1` moves buys to legal ground and prints the plan on line 1), `planopt.mts`. `smart/A_draft.json` (robot seed 404), `smart/B_draft.json` (= `B5.json`, the careless plan), `B_raw` to `B4` (earlier careless tries that lost Normal in Wave 2), `robot_x032_*.json`. Results in `results/v1/`.
- Ground-hold: `WAVES=./waves_draft.json tsx w7wrap.mts groundhold w7-l1 smart/A_draft.json results/gh/walls/*.json` (`TPOW=shocktrap:0.7` tries a trap power). `results/gh/gh1.txt` (full power, fails on share), `gh2.txt` (0.7, passes).
- Test Plans: `tp.mts WAVES` (`results/tp1.txt` at Normal 0.33, `tp_n28.txt` at Normal 0.28).
