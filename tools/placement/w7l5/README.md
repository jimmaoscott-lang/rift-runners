# W7-L5 Keeper Throne trace (stage 1b, Dec 24, 2026)

Traced from Mr. Scott's painting `src/assets/images/map_w7_l5_keeper_throne_1798154550000.jpg` (Studio 28b7d43, 1400 x 782, 144 KB).
Run in this order from this folder (numpy and pillow needed; `STUDIO=` a Studio clone for compile.py and render.py).

| File | What it does |
|---|---|
| `fit.py MAP.jpg` | The road from measured corners. Writes `fit_paths.json` and `overlay.png` |
| `loops.py` | Largest turn in any 20 px of road |
| `make_map.py` | Writes `../../power-plan/step9w7l5/map_traced.json`, `levels_w7l5.json` and the `w7-l5` entry of `../areas.json` |
| `buildGround_w7l5.ts` | `compile.py` output: the `'w7-l5'` rows for `src/data/buildGround.ts` |
| `lab_spots.mts` | Every spot the Lab allows on the 20 px grid, as 0 and 1 (1,672 spots) |

Checks: road 2,298 world px by the fit, 2,011 on the painting by the Lab. Worst turn 89 degrees in 20 px (limit 180). Coverage 1.02.

Measured centre lines (painting px): door x 700, y 190, x 364, y 360, x 1037, y 533, x 783, y 687, the camp lamp at x 950. Warden (0.615, 0.953).

No tower: the north wall (down to y 108), the throne steps with their two torches (x 533 to 872, y 100 to 166), the sunken floor along its broken edge, the camp lamp and the two crates. Cracks, moss, gold lines and the chains in the top corners are floor.

Not compared spot by spot with `geom.mask_rule` this time; the picture `docs/W7-L5-map-traced.jpg` was checked by eye. Stage 2 runs `spot_check.py` and `engine_grid.py`.
