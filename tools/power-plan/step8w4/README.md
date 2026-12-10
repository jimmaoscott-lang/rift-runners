# W4-L1 Saltglass Shore brief tools (December 10, 2026, Opus)

Scratch copy of the Studio at a0c78c9 in `/home/claude/tests/scratch`, `node_modules` linked in `/home/claude/tests`. Lab only; nothing here is game code. Apply the patches to the scratch copy in this order:

1. `patch_multi.py ROOT`: two rift openings in the Lab (`sim.ts`, `bot.ts`). Level field `extraPathsUv` (each a full road from its own rift to the Anchor). Wave group field `path`: 0, 1 or `'both'` (alternates). Creatures keep their road (split children and called creatures too). Placement checks use the nearest road. The robot samples spots along every road and counts coverage on all of them. Also: World 4+ levels run the Power Plan rules (reading pay x1.15 a world, Overcharge pierces armor), and the closest call (furthest share of the road any creature reached, per wave) is recorded in `closestByWave`.
2. `patch_pin.py ROOT`: the Harpoon pins a flier (not a boss) in place for `PIN_T` seconds (1.5), once every `PIN_CD` seconds per creature (4); and aims at fliers first (`FLIERS_FIRST=0` turns it off).
3. `patch_robot.py ROOT`: the robot counts a tower's air bonus when it scores towers against fliers. Before this it never tried the Harpoon.
4. One line in the scratch `bot.ts` counts tower tries (`TRIES=1`); see the session log.

Files:
- `setup.mts`: builds a scratch `LEVELS['w4-l1']` from the locked planned data (Harpoon Gun, Reef Crab, Gull Swarm, start 580, Stormspire Keep's defenders plus the Harpoon, Chain Harpoon locked) with the words in `w4l1_words.json`, the map in `map.json` (env `MAP`) and a wave file. Env `EXCLUDE`, `HARPOON_JSON`, `CRAB_JSON`, `GULL_JSON`.
- `mapcand2.mts FILE.json INDEX`, `runc2.sh FILE.json`: the step 1b coverage score for two roads (each spot's share is the average over the roads). Calibrated: Stormspire Keep's K5 scores 0.94, 2,268 px, 19% (as in its brief). `s1.json`, `s2.json`: 24 sketches. Pick `A1B1u3`, saved as `map.json`.
- `score.mts LEVEL DIFF BAL [WAVES]`: the mix score (as step 7). `CLOSE=1` prints the closest call of the best and good plans.
- `diag_random.mts DIFF BAL WAVES`: which creatures beat the random plans, and in which wave.
- `hpshare.py WAVES`: wave health and flier share.
- `mkwaves.py OUT [two|one]`: the planned waves with roads. `waves_v1.json` (planned, 24% fliers), `waves_one.json` (same, one road), `waves_v2.json` (flocks trimmed, 18%), `waves_final.json` (v2 plus wave labels and the draft health).
- `results/`: every run quoted in the brief.
