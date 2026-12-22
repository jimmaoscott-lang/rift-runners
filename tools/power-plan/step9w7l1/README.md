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

## Stage 1b (Dec 22, 2026, Opus): the traced map
- Scratch copy of Studio 8f84675 with the rows of `tools/placement/w7l1/buildGround_w7l1.ts` added to its `src/data/buildGround.ts` as `BUILD_GROUND['w7-l1'] = [...]` (before `BUILD_PADS`), then `patch_stone.py`. Every tool runs with `MAP=./map_traced.json` (from `tools/placement/w7l1/make_map.py`).
- **`setup.mts` now holds the final Chrono:** at most 2 on the field, slow 50 / 55 / 45. `CHRONO_LIM=9` lifts the limit, `CHRONO_PLAN=1` brings back the plan's slow, `NOCAMO=1` puts the Cloud Rays in sight. Stage 1 results in `results/` were made with the plan's Chrono.
- **`waves_traced.json`**: the draft waves, health 0.20 / 0.30 / 0.36 / 0.32, no trap power setting.
- `tp_one.mts WAVES DIFF HEALTH`: Test Plans for one difficulty, so several can run side by side (alarms need `tp.mts`).
- Plans in `smart/`: **`A_traced.json`** (the sketch plan A on legal ground), `B_traced.json` (careless), `N_nochrono_traced.json` (robot seed 101 with `EXCLUDE=chrono`).
- `results/traced/`: plans (`A_*`, `B_*`, `N_x`; `_fresh` = seeds 2101 to 2808), `c1/` (robot sweep), `r3/` (Hard 0.36; `none_*` and `chrono_*` are seeds 101,202 and 303,404), `gh/` (13 walls and `gh_full.txt`), `tp*.out`. `tp.out` was run with Expert at 0.34; `tp_expert_032.out` is Expert at the final health.
- `results/traced/tries/`: the road to the fix. `gh_search/` (walls against the unlimited Chrono), `c1_decay20_nolimit/`, `slow55/` (limit 2 with the plan's slow: sweep, rule 3, tries in `r3x/`, Test Plans at Normal 0.26 to 0.34 in `tpn/`), `tools/` (`multi.mts`, one plan at several health numbers; `oldw.mts`, World 6 walls with shooters first). `sketch_health/`: the first sweep, before any change.

## Stage 2 (Dec 22, 2026, Opus): the built level
- `tp_built.mts DIFF HEALTH`: Test Plans on the built level (scratch copy with S-368 to S-375), one difficulty at a time.
- `mkpool.py` now holds the middle school words (DESIGN section 33).
