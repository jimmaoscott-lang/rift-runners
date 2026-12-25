# W7-L5 Keeper Throne: stage 1 Lab tools (Dec 24, 2026)

Everything the brief (`docs/BRIEF-W7-L5.md`) ran. The Studio repo is never changed; all runs use a scratch copy.

## Set up

1. Clone the Studio to `/home/claude/studio`, run `npm install --legacy-peer-deps`.
2. Copy its `src` to `/home/claude/scratch` and link `node_modules`.
3. Run `python3 patch_keeper.py /home/claude/scratch`. It adds two rules to the scratch copy: a tower with `seesHidden` aims at hidden creatures by itself, and the Vault Keeper's Sand Form (env `KPR_AT` shares, default 0.66 and 0.33; `KPR_SAND_S` seconds, default 3, 0 = off; `KPR_CALL` n = call n Vault Drakes at each share instead).
4. Set `ROOT=/home/claude/scratch TSX=/home/claude/studio/node_modules/.bin/tsx MAP=./map.json` and a `TMPDIR`.

## Files

| File | What it is |
|---|---|
| `setup.mts` | Builds the scratch w7-l5 from the built w7-l4: Phase Sniper, Vault Keeper, Vault Drake, Ghost Round locked. Env: MAP, EXCLUDE, SNIPER_JSON, DRAKE_JSON, KPR_JSON, KPR_HP (4400), DRAKE_HP (300), SNIPER_RING, UNLOCKA |
| `mkmaps.py`, `mkmaps2.py`, `m1.json`, `m2.json`, `mapcand.mts` | Sixteen road sketches (A to P) and their scores. M was picked (0.92) |
| `map.json`, `draw.py` | Sketch M and the picture `docs/W7-L5-map-sketch.png` |
| `mkwaves.py` | Writes a wave file. Env: K2, EASY, XC, CHRONO, H, NLESS, MIX, OUT, START, KHP |
| `waves_draft.json`, `waves_draft.txt` | **The draft waves in the brief** (mix v2; health 0.20 / 0.36 / 0.34 / 0.38; Expert count 1.1; Easy 0.6; Normal one drake fewer in Waves 3 to 7; Chrono harm 0.4; start 880) |
| `waves_v1.json`, `waves_v2.json` | Earlier tries, kept for the record |
| `mkpool.py`, `wordcheck_w7l5.py` | Writes the boss pool into `docs/word-plan.json` (entry `w7-boss`) and checks it. Do not run `tools/word_plan/build.py` |
| `mkwalls.py` | The 28 wall plans for the ground-hold check |
| `strip.py` | Drops locked specialties from a plan, so `planopt.mts` accepts it |
| `r3.sh`, `sw.sh`, `p40.sh`, `probe.mts` | Rule 3 rows, robot sweeps, one plan on 40 fresh rolls, the boss fight |
| `plan.mts`, `planopt.mts`, `score.mts`, `solo.mts`, `diag.mts`, `tp_one.mts`, `tp_plan.mts`, `w7wrap.mts` | Plan runs, the plan search, damage shares, Test Plans |
| `smart/` | Plans. `A_draft` (sniper and Ion Beam), `C_draft` (no sniper), `E_draft` (no Ion Beam), `B_draft` (careless), `A_nosniper` |
| `results/` | Raw output of every run quoted in the brief |

Known quirks: `plan.mts` prints wins as "/8" even with 40 seeds (`p40.sh` rescales); `r3.sh` prints a divide error when run without a "none" row (the results are still in the .out files); `EXCLUDE=ion` does not remove an Ion Beam a plan already lists.

## Not done here

`search.mts` (the wide ground-hold search) and the Test Plans alarms list wait for the traced map in stage 1b.

## Stage 1b (Dec 24, 2026): the traced map

- Scratch copy with the rows of `tools/placement/w7l5/buildGround_w7l5.ts` added to `src/data/buildGround.ts` as `BUILD_GROUND['w7-l5']`, then `patch_keeper.py`. Every tool runs with `MAP=./map_traced.json`.
- **`waves_traced.json`**: the final waves. One Vault Drake fewer in Waves 5 to 7 than the draft; health 0.20 / 0.32 / 0.36 / 0.38; Expert count 1.1; Chrono harm 0.4; start 880. `waves_t2.json` is the same list with the try-out health.
- Plans in `smart/`: `A_traced`, `C_traced` (the draft plans, legal as drawn), `E_traced` (stage 2 moved its Orbital Laser and Cryo to legal spots; the Lab had been leaving both out. Wins of 40 after: Easy, Normal and Hard 40, Expert 33), `B_traced` (one tower moved).
- `results/traced/`: `c`, `c2`, `c_easy021`, `c_final` (robot), `r3` (draft waves: fails), `r3_d260`, `r3_d230` (lighter drakes), `r3_t2_0.34`, `r3_t2_0.36` (the drake cut: passes), `gh/` (28 walls and `search.mts`, run as `WAVES=./waves_traced.json START=wall.json tsx w7wrap.mts search w7-l5 expert 1000 out.json`), `tp/`, `plans/`.
- The alarms list needs `tp.mts` on the built level (stage 6).

## Stage 6 (Dec 25, 2026): the built level

- Every tool runs on the built level with `BUILT=1 ROOT=<Studio>`. `tp.mts`: Test Plans and the alarms list (about 3.5 minutes; run it beside the others). `intelplan.mts ROOT DIFF h1,h2 N`: the Intel cards plan on N fresh rolls.
- `results/built/`: raw output.
