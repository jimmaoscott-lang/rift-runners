# W7-L2 Rune Hall trace (stage 1b, Dec 22, 2026)

Traced from Mr. Scott's painting `src/assets/images/map_w7_l2_rune_hall_1797982119678.jpg` (Studio 0c465c4, 1400 x 782, 143 KB).
Run in this order from this folder (numpy and pillow needed; `STUDIO=` a Studio clone for compile.py and render.py).

| File | What it does |
|---|---|
| `fit.py MAP.jpg` | The west and north roads from measured corners. Writes `fit_paths.json` and `overlay.png` (not kept) |
| `loops.py` | Largest turn in any 20 px of road (copied from w7l1) |
| `make_map.py` | Writes `../../power-plan/step9w7l2/map_traced.json`, `levels_w7l2.json` and the `w7-l2` entry of `../areas.json` |
| `buildGround_w7l2.ts` | `compile.py` output: the `'w7-l2'` rows for `src/data/buildGround.ts` |
| `lab_spots.mts` | Every spot the Lab allows on the 20 px grid, as 0 and 1 (compared with `geom.mask_rule`: 0 differ) |

Commands: `python3 fit.py MAP.jpg`, `python3 loops.py`, `python3 make_map.py`, then from `..`: `STUDIO=... python3 compile.py w7l2/levels_w7l2.json w7l2/buildGround_w7l2.ts w7-l2` and `STUDIO=... python3 render.py w7l2/levels_w7l2.json areas.json OUTDIR w7-l2`.

Checks: roads 2,525 (west) and 2,015 (north) world px by the fit, 2,209 and 1,763 on the painting by the Lab; worst turn 93 degrees in 20 px (limit 180). 1,234 legal spots on the Lab's 20 px grid, the same spots by the Python rule. `docs/W7-L2-map-traced.jpg` uses a grid shifted by half a step, so it counts 1,322.

Measured centre lines (painting px): west road y 267, x 280, y 203.5, x 811.5, y 345, x 1036, y 468.5; north road x 588, y 328, x 363, y 468.5; join (811.5, 468.5); last road y 580, x 1091.5, y 689; Anchor (843, 689), the lighthouse. The two roads cross at (588, 203.5). The road is 29 px between its ink lines.

Against the sketch every road corner is within 0.01 of its place. Differences: the sunken floor's broken edge climbs to 0.67 of the height around u 0.22 to 0.37 (sketch 0.80); each rune stone is drawn 64 to 66 px wide and about 85 high (sketch 62 x 63); the lighthouse lantern stands in front of the last road's first corner. No redo.

Tower ground: the whole stone floor, minus the wall, both doors, the sunken floor (water, dark hole and loose slabs), the seven rune stones, four torches, the crates and the lighthouse. Faint floor carvings, moss and pebbles are floor. No puddles on this map. Warden at (0.52, 0.93), open floor south-west of the lighthouse.
