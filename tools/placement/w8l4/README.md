# W8-L4 Blackout Hollow trace (stage 1b, Dec 27, 2026)

Traced from Mr. Scott's painting `src/assets/images/map_w8_l4_blackout_hollow_1798404605990.jpg` (Studio d9b1085, 1400 x 782). Run in this order from this folder (numpy, pillow and opencv-python-headless needed; `STUDIO=` a Studio clone for compile.py and render.py).

| File | What it does |
|---|---|
| `slope_mask.py MAP.jpg slope.json OVERLAY.png` | Finds the slope by its red-brown color, drops the swirl and one loose boulder on the floor, and writes its outline (138 points, `slope.json`). Also finds the pale road and writes `road.npy` and `slope.npy` (not kept) |
| `fit.py ROAD.npy` | The road from its measured legs and bends, checked against the road's own distance map (12 to 19 px in from the edge all the way). Writes `fit_paths.json` |
| `loops.py` | Largest turn in any 20 px of road (72 degrees; limit 180) |
| `make_map.py` | Writes `../../power-plan/step9w8l4/map_traced.json`, `levels_w8l4.json` and the `w8-l4` entry of `../areas.json`. `hollowUv` (the slope's outer edge) is only for the Lab's floor and rim counts; leave it out of the game |
| `buildGround_w8l4.ts` | `compile.py` output: the `'w8-l4'` rows for `src/data/buildGround.ts`; `../../power-plan/step9w8l4/ground.py` puts them in a scratch copy |

Then from `tools/placement/`: `STUDIO=... python3 -I compile.py w8l4/levels_w8l4.json w8l4/buildGround_w8l4.ts w8-l4` and `STUDIO=... python3 -I render.py w8l4/levels_w8l4.json areas.json OUTDIR w8-l4` (its `after_w8-l4.jpg` is `docs/W8-L4-map-traced.jpg`).

872 legal spots by the Python rule, 849 by the Lab's own count on a 20 px grid. Not compared spot by spot with the game: stage 2 runs `spot_check.py` and `engine_grid.py`.
