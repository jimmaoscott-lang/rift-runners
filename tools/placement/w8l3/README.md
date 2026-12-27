# W8-L3 Hydra Pools trace (stage 1b, Dec 27, 2026)

Traced from Mr. Scott's painting `src/assets/images/map_w8_l3_hydra_pools_1798349751704.jpg` (Studio 7ba812d, 1400 x 782).
Run in this order from this folder (numpy and pillow needed; `STUDIO=` a Studio clone for compile.py and render.py).

| File | What it does |
|---|---|
| `centre_mask.py`, `centre_walk.py` | How the centre line was measured (kept as a record; paths inside point at a scratch folder). The first picks the pale road colour and gives each road pixel its distance to the road's edge. The second walks along the ridge of that distance in 6 px steps |
| `fit.py MAP.jpg` | The one road from the measured centre line. Writes `fit_paths.json` and `overlay.png` (not kept) |
| `loops.py` | Largest turn in any 20 px of road |
| `make_map.py` | Writes `../../power-plan/step9w8l3/map_traced.json`, `levels_w8l3.json` and the `w8-l3` entry of `../areas.json` |
| `buildGround_w8l3.ts` | `compile.py` output: the `'w8-l3'` rows for `src/data/buildGround.ts`. The newer levels in that file are written as `BUILD_GROUND['w8-l3'] = [...]`; `../../power-plan/step9w8l3/ground.py` shows the change |

Commands: `python3 fit.py $STUDIO/src/assets/images/map_w8_l3_hydra_pools_1798349751704.jpg`, `python3 loops.py`, `python3 make_map.py`, then from `tools/placement/`: `STUDIO=... python3 -I compile.py w8l3/levels_w8l3.json w8l3/buildGround_w8l3.ts w8-l3` and `STUDIO=... python3 -I render.py w8l3/levels_w8l3.json areas.json OUTDIR w8-l3` (its `after_w8-l3.jpg` is `docs/W8-L3-map-traced.jpg`).

Measured centre line (painting px): the swirl's centre is (505, 65); the road runs straight down x 505 to y 213, bends west at (473, 272), runs along the north-west shore through (402, 288) and (326, 305), round the west bend at (243, 406), east along the south shore through (431, 507), (652, 526) and (878, 499), round the pool's east end at (1019, 380), up to (965, 255), over the top through (1058, 229) and (1115, 236), then down the east side through (1166, 385) to the lamp's round base at (1110, 570). The road is about 30 to 40 px wide. Length 2,347 world px (2,054 painting px; the sketch was 2,064); worst turn 53 degrees in 20 px (limit 180). Coverage 0.96. 1,405 legal spots by the Python rule, 1,348 by the Lab's own count on a 20 px grid ([picture](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L3-map-traced.jpg)).

No tower: the open rift along the top edge (down to y 80), the swirl, the pool with its broken stone rim, the four crystal clusters, the lamp and the two crates. Cracks and loose stones are rock. The stone rim is 15 to 35 px wide. Along the north shore its outer edge is traced (y 277 to 298). Everywhere else it runs to the road's inner edge, so no tower fits between the road and the water.

Not compared spot by spot with the game. Stage 2 runs `spot_check.py` and `engine_grid.py`.
