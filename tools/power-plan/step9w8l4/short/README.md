# A Hard plan a person can play (Dec 28, 2026, Test 242)

Made because Mr. Scott lost Hard in the last wave about five times. `hard_play.json` is plan A cut from 27 towers to the 12 that matter, bought in one fixed order. Picture: `docs/W8-L4-hard-plan.jpg`.

- `trim.mts trim|score`: drops towers from a plan while it still wins; scores a plan by health and reader on the built level. Env: `STRICT=1` buys in order and never spends on anything else; `NOHERO`, `NODURING`, `READ=tap`. ROOT = a Studio folder with node_modules (default /home/claude/labroot).
- `buylog.mts PLAN [ACC] [DIFF]`: what is bought in which gap; `OUT=file` saves it for `realgame.py`. ROOT = a copy of the Studio `src` whose `sim.ts` pushes `[this.wave, 'BUILD' | 'L2' | 'L3' | 'SPEC', planIndex, type]` to `globalThis.__log` at its three `this.crystals -=` lines.
- `realgame.py PORT BUYS.json`: fights the plan in the real game in headless Chrome, wave by wave.
- `legal.mts PLAN PREFIX N`: copies of a plan with each tower moved a little on legal ground.
- `draw_plan.py STUDIO OUT.png`: the picture. `A12.json`: the 12 towers before the fixed order.
- `swap.mts H TYPE N`: the plan with the Chrono Tower swapped for N other slow towers, best of 15 spots (Test 243).
