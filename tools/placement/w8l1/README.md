# W8-L1 Rift Edge trace (stage 1b, Dec 25, 2026)

Traced from Mr. Scott's painting `src/assets/images/map_w8_l1_rift_edge_1798226082343.jpg` (Studio e877b5f, 1400 x 782, 162 KB).
Run in this order from this folder (numpy and pillow needed; `STUDIO=` a Studio clone for compile.py and render.py).

| File | What it does |
|---|---|
| `fit.py MAP.jpg` | The outside and inside roads from measured corners. Writes `fit_paths.json` and `overlay.png` (not kept). New here: no gap between points is over 300 px, so the curve cannot overshoot where a long gap meets a short one |
| `loops.py` | Largest turn in any 20 px of road |
| `make_map.py` | Writes `../../power-plan/step9w8l1/map_traced.json`, `levels_w8l1.json` and the `w8-l1` entry of `../areas.json` |
| `buildGround_w8l1.ts` | `compile.py` output: the `'w8-l1'` rows for `src/data/buildGround.ts` |
| `lab_spots.mts` | Every spot the Lab allows on the 20 px grid, as 0 and 1 (1,508 spots; the Lab has no ground mask for this level yet, so crystals, the lamp and the crates still count there) |

Checks: roads 1,965 (outside) and 1,910 (inside) world px by the fit; 1,719 and 1,671 on the painting by the Lab. Worst turn 85 degrees in 20 px (limit 180). Coverage 1.06. 1,394 legal spots by the Python rule (`docs/W8-L1-map-traced.jpg`).

Measured centre lines (painting px): outside road from the north rift (340, 72): x 340, y 204, x 815, y 408, x 1118, y 672, then the lamp. Inside road from the west rift (45, 267): y 267, x 758, y 468, x 1068, y 614, then the lamp. Camp (737, 643), the lamp's round base. The lanes are about 55 painting px apart. Warden (0.47, 0.885); the sketch spot was on the crates.

No tower: the open rift along the north edge (down to y 76), the open rift and its cliff face in the south-west (it climbs to y 472), the crack between the lanes, the two swirls, the four crystal clusters, the lamp and the two crates. Heat cracks, loose stones and ash are rock.

Not compared spot by spot with the game this time; the picture was checked by eye. Stage 2 runs `spot_check.py` and `engine_grid.py`.
