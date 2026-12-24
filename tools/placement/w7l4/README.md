# W7-L4 Shifting Sands trace (stage 1b, Dec 24, 2026)

Traced from Mr. Scott's painting `src/assets/images/map_w7_l4_shifting_sands_1798099627608.jpg` (Studio c5ff105, 1400 x 782, 162 KB).
Run in this order from this folder (numpy and pillow needed; `STUDIO=` a Studio clone for compile.py and render.py).

| File | What it does |
|---|---|
| `fit.py MAP.jpg` | The west and east roads from measured corners. Writes `fit_paths.json` and `overlay.png` (not kept) |
| `loops.py` | Largest turn in any 20 px of road (copied from w7l3) |
| `make_map.py` | Writes `../../power-plan/step9w7l4/map_traced.json`, `levels_w7l4.json` and the `w7-l4` entry of `../areas.json` |
| `buildGround_w7l4.ts` | `compile.py` output: the `'w7-l4'` rows for `src/data/buildGround.ts` |
| `lab_spots.mts` | Every spot the Lab allows on the 20 px grid, as 0 and 1 (compared with `geom.mask_rule`: 0 differ) |

Checks: roads 2,187 (west) and 2,265 (east) world px by the fit; 1,913 and 1,982 on the painting by the Lab; 56% of each is the shared road. Worst turn 79 degrees in 20 px (limit 180). 1,201 legal spots on the Lab's grid, the same spots by the Python rule; `docs/W7-L4-map-traced.jpg` uses a grid shifted by half a step, so it counts 1,216.

Measured centre lines (painting px): door x 280, y 235, x 560, y 126, x 868, the fork at y 361. West road x 588, y 580.5, x 700.5, y 689. East road x 1176, y 689. Anchor (870, 689), the lamp. Warden (0.70, 0.93); the sketch spot was under the lamp's base.

No tower: the sunken floor (its broken edge climbs to 0.62 of the height), the sand pit with the loose tilted slabs round it, the north wall and door, the fallen sand in the north-east corner, the lamp, the crates and two torches. Cracked slabs and thin sand are floor.

Oddity, no repaint: two supply crates (x 760 to 834, y 648 to 747) stand on the last 75 px of the west road, so creatures cross them just before the camp.
