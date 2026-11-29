# World 3 Lab robot probe (Test 19, Nov 29)

Scratch-only experiments on the Studio's own Balance Lab code. Never apply these patches to the Studio repo; AI Studio builds the real fix (S-23).

Setup:
1. Copy the Studio repo (no .git) to `/home/claude/tests/scratch`, `npm install --legacy-peer-deps`.
2. From the scratch folder: `patch src/balance/sim.ts <this folder>/sim.patch` and `patch src/balance/bot.ts <this folder>/bot.patch`.
3. Copy `botrun.ts` and `hand.ts` to `/home/claude/tests/w3/`, run from the scratch folder:
   `npx tsx ../w3/botrun.ts w3-l2 expert 1`

Switches (environment variables, all off by default, so off matches the real Lab):
- `INWAVE_SEC=10` robot reads one word every 10 seconds during waves (pays and charges powers like the game; counts toward the next wave's words)
- `MIDBUY=1` robot buys its next planned item during the wave as soon as it can pay
- `KILLEST=1` bot budget counts kill crystals from the previous wave's real creature shards (0.9 of them) instead of a flat 75
- `EXTRA_TOWERS=4`, `SAFETY=14` bigger plans
- `SPENDALL=all` before every wave, spend leftover crystals on the cheapest upgrade (`final` = only before the Final Wave)
- `MIDBUY_KILLS=1` robot buys planned items during the wave every 0.5 s with whatever crystals it has (Mr. Scott's method; no reading during waves)

Mr. Scott's method: `MIDBUY_KILLS=1 SPENDALL=all npx tsx ../w3/greedy2.ts w3-l2 expert 500`

Real game engine check (headless Chrome): copy `harness.html` to the scratch root and `harness.ts` to scratch `src/`, run `DISABLE_HMR=true npx vite --port 5199` there, then `python3 -I real.py w1b.js`. Compare with `npx tsx ../w3/w1b_sim.ts`.
