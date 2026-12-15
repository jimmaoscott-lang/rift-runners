# W5-L1 Cinder Gate trace (stage 1b, Dec 15, 2026)

Traced from Mr. Scott's painting `src/assets/images/map_w5_l1_cinder_gate_1797305116088.jpg` (Studio d8e5568, 1400 x 782).
Run in this order from this folder (scipy and scikit-image needed; `STUDIO=` a Studio clone for compile.py and render.py).

| File | What it does |
|---|---|
| `roadmask.py MAP.jpg` | Finds the painted road (pale, low-colour stone). Writes `road_px.npy` and `road_px.png`. Bridges and the arch are darker and drop out; the fit skips across them |
| `fit.py` | Fits each road to the painted road's centre: the sketch's corners are the free points, each corner becomes two points 32 world px back along its legs (`HELP=32`), so the game's curve turns tightly with no loop. Writes `fit_paths.json` |
| `loops.py` | Checks a fitted road for loops and backtracks (largest turn in any 20 px of road) |
| `make_map.py` | Writes `../../power-plan/step9w5l1/map_traced.json` (level fields: roads, rifts, Anchor, Warden, lava pools, bridges) and `levels_w5l1.json` (for compile.py and render.py) |
| `buildGround_w5l1.ts` | `compile.py` output: the `'w5-l1'` rows for `src/data/buildGround.ts` (from `areas.json` `w5-l1`) |

Results: road A 2,058 px, road B 2,054 px (the sketch had 1,912). Average distance from the painted centre 6 to 7 painting px; no loop (worst turn 78 degrees in 20 px). 21 points a road.
