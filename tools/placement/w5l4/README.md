# W5-L4 Charger Ridge trace (stage 1b, Dec 17, 2026)

Traced from Mr. Scott's painting `src/assets/images/map_w5_l4_charger_ridge_1797475931697.jpg` (Studio 0ae08ce, 1400 x 782).
Run in this order from this folder (scipy needed; `STUDIO=` a Studio clone for compile.py and render.py).

| File | What it does |
|---|---|
| `fit.py MAP.jpg` | Both roads from 7 corners measured by hand on 2x zoomed copies with a 20 px grid (the diagonal from the pale stone, slope 0.56). Road B is road A mirrored about x = 700 (the painting is mirrored within 2 px). Each corner becomes two points 24 world px back along its legs. Writes `fit_paths.json` [A, B] and `road_px.png` |
| `make_map.py` | Writes `../../power-plan/step9w5l4/map_traced.json` (two roads, rifts, Anchor at the flare, Warden, the gorge as a no-build shape), `levels_w5l4.json` and the `w5-l4` entry of `../areas.json` |
| `buildGround_w5l4.ts` | `compile.py` output: the `'w5-l4'` rows for `src/data/buildGround.ts` |
| `loops.py` | Copied from w5l1: largest turn in any 20 px of road |

Commands: `python3 fit.py MAP.jpg`, `python3 make_map.py`, then from `..`: `STUDIO=... python3 compile.py w5l4/levels_w5l4.json w5l4/buildGround_w5l4.ts w5-l4` and `STUDIO=... python3 render.py w5l4/levels_w5l4.json areas.json OUTDIR w5-l4`.

Checks: roads 1,360 world px each, worst turn 95 degrees in 20 px (limit 180). `docs/W5-L4-map-traced.jpg`: 1,299 legal spots on a 20 px grid.

Tower ground: the ridge rock minus the gorge and its cliffs, the west and east crags and dead trees, the two rift crags, the flare's outcrop and the painted road. The game's own keep-clear rules (Rift Locks bar, map edges, rift, Anchor and Warden circles) apply on top.
