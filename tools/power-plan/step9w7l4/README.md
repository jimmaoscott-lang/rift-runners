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

## Stage 2 (Dec 24)

`tp.mts` runs the Test Plans on the built level; `results/built/` holds its output and the alarms list. `tools/studio-tests/w7l4/built_vs_draft.mts` shows the built level equals this draft.

## Not done here

`search.mts` (the wide ground-hold search) waits for the traced map in stage 1b.

## Stage 1b (Dec 24, 2026): the traced map

- Scratch copy of Studio c5ff105 with the rows of `tools/placement/w7l4/buildGround_w7l4.ts` added to `src/data/buildGround.ts` as `BUILD_GROUND['w7-l4']`, then `patch_phase.py`. The Chrono rule (S-400) is already in the game, so no patch for it. Every tool runs with `MAP=./map_traced.json`.
- **`waves_traced.json`**: the draft waves, health 0.20 / 0.28 / 0.38 / 0.40, Expert count 1.1, Chrono harm 0.4, start 760. **New: `wavesNormal`**, the same waves with one Sand Wraith fewer in Waves 3 to 7. `setup.mts` reads it.
- Plans in `smart/`: `A_traced` (one Ion Beam), `C_traced` (no Ion Beam), **`E_traced` (no Prism Tower; 40 of 40 at Expert)**, `B_traced` (careless). The files ending in `_traced0` are the draft plans moved to legal ground, before any tuning.
- `results/traced/`: `c/` (robot, the draft waves), `c_normal/` (robot, the final Normal), `r3/` (Rule 3 on Hard), `gh/` (26 walls and `search.mts`), `tp/` (Test Plans; `normal.out` is the final Normal), `tries/` (what was tried for Normal and for plan E).
- New tool: `sw.sh WAVES OUTDIR "SEEDS" "diff:health ..."`, a robot sweep that shares four cores.
