# W5-L3 Obsidian Hall brief: Lab tools and results (Dec 16, 2026)

Used for `docs/BRIEF-W5-L3.md`. Everything runs on a scratch copy of the Studio code (Studio 0ea83e6), never on the Studio repo. Scratch at `/home/claude/tests/scratch` (env `ROOT`); tsx from a Studio clone's node_modules (`/home/claude/tests/studio`).

## Scratch patch (Lab only, two lines in `src/balance/sim.ts`)

- Arrows do nothing to a creature with `arrowResist` 1 (the Obsidian Knight): in `damageCreature`, the `dType === 'arrow'` branch returns when `cfg.arrowResist >= 1`.
- Light passes the shield: the shielded half-damage check also skips `dType === 'laser'` (env `SHIELD_LASER=0` turns this off).
Stage 2 puts both rules in the game and the Lab (studio-code).

## Setup

- `setup.mts`: builds a scratch `w5-l3` from the built W5-L2 (Lava Steps): World 5, locks ore oar w_rule, rune share 0.30, start 640, the planned Prism Tower (Rainbow Prism locked), Obsidian Knight and Smoke Phantom (visible on Easy), words from `docs/word-plan.json`. Env: `MAP` (default `./map.json`), `EXCLUDE`, `KNIGHT_JSON`, `PHANTOM_JSON`, `PRISM_JSON`. A waves file's `wavesEasy` goes to `wavesByDifficulty.easy`; `balance` and `start` override the plan.
- `dump_waves.mts`: the locked Power Plan's W5-L3 (`waves_plan.json`).
- `wordcheck_w5l3.py`: word check of the W5-L3 pool (0 flags).

## Map

- `mkmaps.py` (`m1.json`, 54 sketches: join height, gallery shape, nave shape, pillars), `mkmap_final.py` (`mfinal.json`, 8 final tries; `PICK=3` writes the chosen `map.json`).
- `mapcand.mts FILE [i]`, `runc.sh FILE`: coverage scores (`m1.out`, `mfinal.out`). `draw.py` drew `docs/W5-L3-map-sketch.png`.

## Waves and health

- `mkwaves.py` (env `I1`, `I2` Wave 1 and 2 imps, `EASYIMP=3` Easy imps to a third, `OUT`): `waves_v1.json` (planned counts, reordered), `waves_v2.json` (Wave 1 and 2 imps 6), `waves_v2e.json` (and Easy imps a third). **`waves_draft.json` is v2e with the draft health** (Easy 0.12, Normal 0.22, Hard 0.25, Expert 0.25).
- `score.mts`, `coarse.sh WAVES OUT`, `r3.sh WAVES H OUT towers...`, `diag.mts DIFF H WAVES` (`PLAN=1`, `PLANOUT=f`), `plan.mts PLAN DIFF h1,h2 [WAVES]` (`ACC`, `FIX`, `SEEDS`, `V`), `smartopt.mts` (not run yet: stage 1b), `tp.mts WAVES` (Test Plans).
- `smart/`: `A_draft.json` (plan A; same as `A2.json`), `robot_x024.json` (the robot plan it came from), `B_draft.json` (plan B; same as `B2.json`), `B.json` and `B3.json` (careless tries).
- `results/`: `v1` (first sweep, before the arrow and shield rules), `v1b` (after them), `v2_easy.out`, `draft` (robot at the draft health, plus `expert27.out`), `r3` (rule 3 on Hard 0.25); `results_tp_draft.out` (Test Plans at the draft health), `results_tp_nocamo.out` (phantoms made visible, `PHANTOM_JSON={"camo":false}`), `results_tp_n16.out` (Normal 0.16, `waves_n16.json`).

## Stage 1b (done Dec 16)

Traced map `map_traced.json` (from `tools/placement/w5l3/`), waves `waves_traced.json` (the draft with Expert 0.27). The scratch `src/data/buildGround.ts` got the `w5-l3` rows from `tools/placement/w5l3/buildGround_w5l3.ts`. Results in `results/traced/`: `draft/` (robot at the draft health), `robot_expert.out` (0.27, 0.28), `A_fix.out` (plan A with illegal towers moved), `A_expert_sweep.out`, `A_expert_fresh.out` (`SEEDS=11..18`), `A_other.out`, `B_fix.out`, `B.out`, `tp.out`, `r3/` (rule 3 on Hard 0.25). Smart plans: `smart/A_fix.json`, `smart/A_traced.json` (re-placed, Expert 0.25, 95% reader; log `results_smartopt_traced.log`), `smart/B_traced.json`. All with `MAP=./map_traced.json`.

## Before stage 1b (the plan)

Trace the painted map (`tools/placement/README.md`), write `map_traced.json`, add the tower ground to the scratch `buildGround.ts`, and rerun with `MAP=./map_traced.json`: `coarse.sh`, `r3.sh ... prism lens tesla harpoon`, `smartopt.mts smart/A_draft.json expert 0.25 smart/A_traced.json` (`WAVES=./waves_draft.json ACC=0.95`), `plan.mts` on both plans, `tp.mts`. Remember the scratch patch above.
