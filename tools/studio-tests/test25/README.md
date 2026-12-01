# Test 25 price probe (Dec 1, 2026)

Scratch-only. Never apply to the Studio repo.

Setup: copy the Studio repo (no .git) to `/home/claude/tests/scratch`, link its node_modules, and add this line to the end of scratch `src/balance/bot.ts`:
`export { isLegalFreeSpot, PathSampler };`
Copy these files to `/home/claude/tests/` and run from there with `<studio>/node_modules/.bin/tsx`.

- `search.ts LEVEL DIFF PRICES N ROUNDS`: Mr. Scott's build-only plan (Archer and Ember alternating, no upgrades, no powers, Fluent, buys as soon as affordable, during waves too). Searches a dense grid of legal tower spots, then hill-climbs the best line. PRICES like `1:1,1.1:1.1` (tower multiplier : upgrade multiplier). Env: `UPG=1` upgrades every tower to level 3 in order; `INCOME=2` doubles reading pay; `DETAIL=1` prints the best line's waves and writes /tmp/plan.json.
- `labprice.ts LEVELS DIFFS PRICES`: one Lab cell per level and difficulty, same settings as the in-game Lab (mr_scott robot, seed 101), with prices changed. Prints any-plan win (winRateRandom, the Lab's measure) and best plan wins/Anchor. Env `ACC=1` grades at 100% reading.
- `mkplan.ts`, `real_line.js`, `real_line.py`: run a sim line in the real game engine (needs the w3-lab-probe harness on port 5199).
