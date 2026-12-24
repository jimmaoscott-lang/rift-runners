# W7-L4 Shifting Sands: stage 1 Lab tools (Dec 24, 2026)

Everything the brief (`docs/BRIEF-W7-L4.md`) ran. The Studio repo is never changed; all runs use a scratch copy.

## Set up

1. Clone the Studio to `/home/claude/studio`, run `npm install --legacy-peer-deps`.
2. Copy its `src` to `/home/claude/scratch` and link `node_modules`.
3. Run `python3 patch_phase.py /home/claude/scratch`. It adds the Sand Wraith rule to the scratch copy: towers without light do not aim at a wraith that is not solid, the Gamma Ray leaves no glow on it, and the robot counts the rule. The game has no code for this yet (stage 2 prewrites it).
4. Set `ROOT=/home/claude/scratch TSX=/home/claude/studio/node_modules/.bin/tsx MAP=./map.json` and a `TMPDIR`.

## Files

| File | What it is |
|---|---|
| `setup.mts` | Builds the scratch w7-l4 from the built w7-l3: the Ion Beam, Sand Wraith and Shadow Twin, Ion Storm locked. Env: MAP, EXCLUDE, ION_JSON, WRAITH_JSON, TWIN_JSON, BREAK, UNLOCKA |
| `mkmaps.py`, `m1.json`, `mapcand.mts` | Six road sketches (A to F) and their scores. A was picked (0.92) |
| `map.json`, `draw.py` | Sketch A and the picture `docs/W7-L4-map-sketch.png` |
| `mkwaves.py` | Writes a wave file. Env: K2 (count scale), EASY, XC, H, OUT, START |
| `waves_draft.json`, `waves_draft.txt` | **The draft waves in the brief** (K2 0.6; health 0.20 / 0.28 / 0.38 / 0.40; Expert count 1.1; Easy half; Chrono harm 0.4; start 760) |
| `waves_plan.json`, `waves_v1.json`, `waves_v2.json`, `waves_c04.json`, `waves_k06.json` | Earlier tries, kept for the record |
| `mkpool.py`, `wordcheck_w7l4.py` | Writes the W7-L4 pool into `docs/word-plan.json` and checks it. Do not run `tools/word_plan/build.py` |
| `mkwalls.py` | The 26 wall plans for the ground-hold check |
| `coarse.sh`, `many.sh`, `r3seed.sh`, `runc.sh` | Robot sweeps and Rule 3 rows |
| `plan.mts`, `planopt.mts`, `score.mts`, `solo.mts`, `diag.mts`, `count.mts`, `dump_waves.mts`, `tp_one.mts`, `tp_plan.mts`, `w7wrap.mts` | Plan runs, the plan search, damage shares, Test Plans |
| `smart/` | Plans. `A_draft` (one Ion Beam), `C_draft` (no Ion Beam), `E_draft` (no Prism), `B_draft` (careless) |
| `results/` | Raw output of every run quoted in the brief |

## Not done here

`search.mts` (the wide ground-hold search) waits for the traced map in stage 1b.
