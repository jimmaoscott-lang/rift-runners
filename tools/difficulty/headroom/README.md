# Headroom: how much harder could a level get before its best plan loses (Dec 26, 2026; Test 205)

Mr. Scott won Rift Edge on Hard with a full Anchor and said the levels were drifting easy. The robot's share of winning plans could not show it (it has sat in the 40 to 50 band on Hard all along). This tool can.

- `headroom.mts LEVEL DIFF PLAN.json[,PLAN2.json...]`: fights the level as the game file has it (ROOT = a scratch copy of the Studio `src`) with each saved plan, at the level's own health times 1, 1.15, 1.3, 1.45, 1.6, 1.8, 2 (env MULTS), on N fresh rolls (default 16). Env ACC sets the reader (default the Lab's reader for the difficulty). Prints wins and Anchor left at each step, and "half": the step where the plan wins half of its rolls.
- **Headroom** for a level is the best saved plan's "half". Hard reads: World 5 about 1.5, World 6 about 1.6, World 7 about 1.8. Expert has sat at about 1.2 to 1.3 since World 5.
- **The rule from W8-L2 on (Claude, LEVEL-WORKFLOW):** Hard's headroom is between 1.35 and 1.55 with the Lab's 80% reader, checked at stages 1b and 6.
- Scratch-only switches used for Test 205 (they are not in the game): `FLATMEGA=1` pays the game's flat Mega Forge bonus (before S-460 is in the Studio); `SECW=n` lets the reader go on reading during a wave, one word every n seconds. Both are small edits to the scratch `src/balance/sim.ts`, written out in the session log entry for Dec 26.

| File in `results/` | What it is |
|---|---|
| `headroom_raw.txt` | Every saved smart plan of Worlds 5 to 8 on Normal, Hard and Expert (Studio 0aa880a, Lab pay) |
| `worlds5to8_best_plans.json` | The best plan of each level and its row |
| `mega_pay_raw.txt`, `mega_pay_worlds5to8.json` | The best plans at each level's own health, 40 rolls, with the Lab's Mega Forge pay and with the game's |
