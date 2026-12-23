# W7-L3 Gilded Crypt trace (stage 1b, Dec 23, 2026)

Traced from Mr. Scott's painting `src/assets/images/map_w7_l3_gilded_crypt_1798047647733.jpg` (Studio 88eb4c1, 1400 x 782, 168 KB).
Run in this order from this folder (numpy and pillow needed; `STUDIO=` a Studio clone for compile.py and render.py).

| File | What it does |
|---|---|
| `fit.py MAP.jpg` | The west, north and east roads from measured corners. Writes `fit_paths.json` and `overlay.png` (not kept) |
| `loops.py` | Largest turn in any 20 px of road (copied from w7l2) |
| `make_map.py` | Writes `../../power-plan/step9w7l3/map_traced.json`, `levels_w7l3.json` and the `w7-l3` entry of `../areas.json` |
| `buildGround_w7l3.ts` | `compile.py` output: the `'w7-l3'` rows for `src/data/buildGround.ts` |
| `lab_spots.mts` | Every spot the Lab allows on the 20 px grid, as 0 and 1 (compared with `geom.mask_rule`: 0 differ) |

Commands: `python3 fit.py MAP.jpg`, `python3 loops.py`, `python3 make_map.py`, then from `..`: `STUDIO=... python3 compile.py w7l3/levels_w7l3.json w7l3/buildGround_w7l3.ts w7-l3` and `STUDIO=... python3 render.py w7l3/levels_w7l3.json areas.json OUTDIR w7-l3`.

Checks: roads 2,537 (west), 1,934 (north) and 2,035 (east) world px by the fit; 2,220, 1,692 and 1,781 on the painting by the Lab; worst turn 87 degrees in 20 px (limit 180). 957 legal spots on the Lab's 20 px grid, the same spots by the Python rule. `docs/W7-L3-map-traced.jpg` uses a grid shifted by half a step, so it counts 1,002.

Measured centre lines (painting px): west road y 235.5, x 224, y 125, x 448, y 345, x 280, y 470, first join at x 616. North road x 672, y 250.5, x 840, y 360.5, x 616. East road y 235, x 1176, y 125, x 980, y 360.5, x 1120, y 470, x 896, second join. Last road y 580, x 1092, y 690; Anchor (843, 690), the lighthouse. The road is 28 px between its ink lines. No road crosses another.

Against the sketch every road corner is within 0.01 of its place except the last road's bend, which is at 0.78 of the width (sketch 0.84). Other differences: the sunken floor's broken edge climbs to 0.67 of the height around u 0.22 to 0.38 (sketch 0.80); each statue is drawn about 64 wide and 130 high (sketch 62 x 63); the west statue stands at u 0.12 (sketch 0.08) and the east one at 0.90 (0.92); the lighthouse lantern stands in front of the last road between the two joins. No redo.

Tower ground: the whole stone floor, minus the wall, the three doors, the sunken floor (water, dark hole and loose slabs), the five gold statues, six torches, the crates, the lighthouse and three big loose rocks at the edges. Cracks, moss, gold trim, chains and pebbles are floor. Warden at (0.52, 0.93), open floor south-west of the lighthouse, as on Rune Hall.
