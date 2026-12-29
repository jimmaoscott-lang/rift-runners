# W8-L5 Heart of the Rift trace (stage 1b, Dec 28, 2026)

Traced from Mr. Scott's painting `src/assets/images/map_w8_l5_heart_of_the_rift_1798502161231.jpg` (Studio c1281ae, 1400 x 782). Run in this order from this folder (numpy, pillow and opencv-python-headless needed; `STUDIO=` a Studio clone for compile.py and render.py).

| File | What it does |
|---|---|
| `road_mask.py MAP.jpg ROAD.npy` | Finds the pale road, prints the edges of each leg, writes the distance to the road's edge (not kept) |
| `fit.py ROAD.npy` | The three roads from the measured legs, every bend an arc of 24 px: 0 west, 1 east, 2 the Heart's own way up the broken steps of the pit. Checked against the distance map (never under 15 px in from the edge). Writes `fit_paths.json` |
| `loops.py` | Largest turn in any 20 px of road (44, 45 and 55 degrees; limit 180) |
| `make_map.py` | Writes `../../power-plan/step9w8l5/map_traced.json`, `levels_w8l5.json` and the `w8-l5` entry of `../areas.json`. The pit, the two wide open cracks, the swirls, crystals, lamp and crates were read off the painting by hand |
| `buildGround_w8l5.ts` | `compile.py` output: the `'w8-l5'` rows for `src/data/buildGround.ts`; `../../power-plan/step9w8l5/ground.py` puts them in a scratch copy |

Then from `tools/placement/`: `STUDIO=... python3 -I compile.py w8l5/levels_w8l5.json w8l5/buildGround_w8l5.ts w8-l5` and `STUDIO=... python3 -I render.py w8l5/levels_w8l5.json areas.json OUTDIR w8-l5` (its `after_w8-l5.jpg` is `docs/W8-L5-map-traced.jpg`).

1,476 legal spots by the Python rule, 1,477 by the Lab's own count on a 20 px grid. Not compared spot by spot with the game: stage 2 runs `spot_check.py` and `engine_grid.py`.
