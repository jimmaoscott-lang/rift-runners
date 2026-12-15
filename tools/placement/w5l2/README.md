# W5-L2 Lava Steps trace (stage 1b, Dec 15, 2026)

Traced from Mr. Scott's painting `src/assets/images/map_w5_l2_lava_steps_1797363845398.jpg` (Studio 8364dbc, 1400 x 782).
Run in this order from this folder (scipy needed; `STUDIO=` a Studio clone for compile.py and render.py).

| File | What it does |
|---|---|
| `roadmask.py MAP.jpg` | Copied from w5l1. On this painting it finds only part of the road (stairs, the bridge and warm-lit stone drop out), so the fit below uses hand corners |
| `fit.py MAP.jpg` | The road from 18 corners measured by hand on zoomed copies (rift, ramp foot and top, each stair flight's top and foot, the east turn, the arch door). Each corner becomes two points 24 world px back along its legs, as w5l1. Writes `fit_paths.json` and a near-road stone mask `road_px.png` (for looking only). `NUDGE=1` tries to pull corners onto pale stone; not used |
| `make_map.py` | Writes `../../power-plan/step9w5l2/map_traced.json` (road, rift, Anchor, Warden, lava fall and pool, bridge box) and `levels_w5l2.json` (for compile.py and render.py) |
| `buildGround_w5l2.ts` | `compile.py` output: the `'w5-l2'` rows for `src/data/buildGround.ts` (from `areas.json` `w5-l2`) |

Checks: `python3 ../w5l1/loops.py fit_paths.json` (2,255 px, worst turn 112 degrees in 20 px). `render.py` picture: `docs/W5-L2-map-traced.jpg` (965 legal spots on a 20 px grid).
