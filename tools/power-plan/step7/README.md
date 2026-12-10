# Power Plan step 6 tools: W3-L6 Stormspire Keep brief and the crystal limit check (December 10, 2026, Opus)

Run from this folder with a scratch copy of the Studio (c5b1b93) at `/home/claude/tests/scratch` and `node_modules` linked there and in `/home/claude/tests`. Lab only; nothing here is game code.

## Scratch setup
- `patch_sim.py SIM.ts`: the brief's boss rules in a scratch `sim.ts`, with env knobs: Frost Ward (`WARD_CD`, `WARD_R`, `WARD_T`, `WARD_NOBOSS`, `WARD_GROUND`; fire melts it unless `NOMELT`), Frost Breath (`BREATH_R`, `BREATH_T`, `BREATH_CD`, `NOBREATH`) and its swoop (`SWOOP_T`, `NOSWOOP`), Witch calls (`CALL_N`, `CALL_HP`, `NOCALL`), torn wing (`LAND_AT`, 0 to 1; the brief uses 0.75), and `finalOnly` wave groups (the Wyrm spawns only in the final wave).
- `patch_cap.py SIM.ts` (after patch_sim): records `peakCrystals` and, with `CAP=1000`, closes the Forge at the limit. The real S-148 code is in `studio-code/S-148`.
- For `diag_random.mts` and `peak.mts`, the scratch `bot.ts` must also return `randomPlansEvaluated` (one sed line; see the session log).
- `setup.mts`: puts the planned Flamethrower (Firestorm swapped for a copy of Blue Flame, since Firestorm opens in World 4), Frost Witch and Frostfang Wyrm, the K5 map and a wave file into W3-L6 at run time. Env `WYRM_HP`, `WYRM_ARMOR`, `WITCH_HP`, `EXCLUDE`, `NOFLAME`, `MAP`.

## Map
- `mapcand.ts`, `runc.sh FILE.json`: the step 1b coverage score (copied from step6). `c0.json` (built maps), `k1.json` to `k3.json` (11 sketches). Pick: K5 in `k2.json`, saved as `map_k5.json`: 2,268 px at 1400 wide, score 0.94, longest straight 19%.

## Waves and health
- `score.mts LEVEL DIFF BAL [WAVES]`, `tune.py WAVES DIFF TARGET START`: as in step6, for w3-l6.
- `hpshare.py WAVES`: wave health and flier share. `w3l5_waves_ref.json`: The Silver Crown's waves for comparison.
- `diag_random.mts DIFF BAL WAVES`: which creatures beat the random plans, and in which wave.
- Wave files: v1 (49%-like flier load, Wyrm twice), v2 (Wyrm once), v3 and v4 (flocks trimmed; v4 marks the Wyrm `finalOnly`), **v5 the brief's draft** (16% fliers).
- Results: `results_*.txt`, `tune_v*_*.json` (v5 is the brief's), `rule3_v4.txt` (the Rail failure that led to the torn wing), `rule3_final_*.json` (8 seeds, limit on), `cap_w3l6_*.txt`.

## Crystal limit (Mr. Scott, Dec 10)
- `peak.mts LEVEL DIFF [BAL|cur] [WAVES]`: the most crystals the robot holds (best, good, 200 random plans; how many reach 1,000; how many were stopped by the limit). `peak_all.sh OUT`: every built level and difficulty. Results: `results_peak_target.txt`.
