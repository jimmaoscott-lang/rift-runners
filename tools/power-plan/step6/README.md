# Power Plan step 6 tools: W3-L5 The Silver Crown brief (December 9, 2026, Opus)

Run from `/home/claude/tests` (map scoring) and `/home/claude/tests/w3l5` (waves), with a `scratch` copy of the Studio at e7e0fa2 and `node_modules` linked, the same setup as `../README.md`. Scratch `sim.ts` already exports `__Sim`; do not append a second export.

## Map

- `mapcand.ts FILE.json`: the step 1b map measure for candidate paths (`pathUv`, `noBuildPolys`) put into W3-L5 at run time. Score = medium-tower top 8 share divided by 0.414 (the median of the 13 built maps in `../mapscore.json`). Checks: w3-l3 scores 1.00 (matches `mapscore.json`), w3-l4 Mistveil Gorge 0.97.
- `runc.sh FILE.json`: runs each candidate in its own process. The sim caches a level's path, so several candidates in one process all read the first one.
- `c1.json` to `c5.json`: the tries. `c5.json` (H2 plus fortress no-build shapes) is the pick: 2,153 px at 1400 wide (2,460 on the 1600 board), score 0.95, longest straight run 23% of the trail. Earlier tries: spirals and loops near 3,000 px scored 0.5 to 0.8; a three-leg serpentine without kinks scored 0.93 but had a 35% straight run (Rail feeder).

## Waves

- `setup.mts`: adds the planned Flak Cannon (Storm Flak swapped for a copy of Seeker Flak, because Storm Flak opens in World 4), Storm Hawk and Ice Gargoyle to the scratch game data at run time, puts the H2 map into W3-L5, gives W3-L5 Mistveil Gorge's defenders plus `flak`, and loads a wave file. Env `EXCLUDE=a,b` drops defenders.
- `score.mts LEVEL DIFF BAL [WAVES]`: the fix round 4 retune score (`mix`: random-plan wins plus half of good win and good Anchor) on `LABSEEDS` (default 101,202), plus random, good, best, damage shares and the best plans. Other levels run as built (EXCLUDE works there too).
- `tune.py WAVES DIFF TARGET START`: bisects W3-L5 health to a target score.
- `hpshare.mts WAVES`: wave health and the share that flies.
- `waves_v1.json` (32% of health flies; Flak almost unused) and `waves_v2.json` (49% flies; the brief's draft).

## Results (`results/`)

- `t_w3l4_*`: Mistveil Gorge targets (score, random, good, best) at today's health.
- `tv2_*`: W3-L5 v2 tuned to Mistveil's score. `al_*` (4 seeds), `a8_*` and `b8_*` (8 seeds each, 16 together): rule 3 runs on Hard at 0.266 and Expert at 0.255.
- Final draft health (brief): Easy 0.235, Normal 0.41, Hard 0.27, Expert 0.275, set from a scan so random-plan wins sit just under Mistveil Gorge (ramp). These are for the sketched path; the real numbers are set again on the traced path after S-143 syncs.
