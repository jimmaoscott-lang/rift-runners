# W6-L2 Hangar Nine trace (stage 1b, Dec 19, 2026)

Traced from Mr. Scott's painting `src/assets/images/map_w6_l2_hangar_nine_1797714623253.jpg` (Studio a0a78ae, 1400 x 782).
Run in this order from this folder (scipy, scikit-image and shapely needed; `STUDIO=` a Studio clone for compile.py and render.py).

| File | What it does |
|---|---|
| `fit.py MAP.jpg` | The two roads from measured corners: road A from the west door, road B from the east door, each along the north wall, south, then in to the runway head; one shared road down the runway, east, south and west to the radar post. Writes `fit_paths.json` [road A, road B] and `overlay.png` |
| `loops.py` | Largest turn in any 20 px of road (copied from w6l1) |
| `make_map.py` | Writes `../../power-plan/step9w6l2/map_traced.json` (roads, rifts, the Anchor at the radar post, Warden, the three pits as open sky and the radar post as no-build shapes, no bridges), `levels_w6l2.json` and the `w6-l2` entry of `../areas.json` |
| `buildGround_w6l2.ts` | `compile.py` output: the `'w6-l2'` rows for `src/data/buildGround.ts` |

Commands: `python3 fit.py MAP.jpg`, `python3 loops.py`, `python3 make_map.py`, then from `..`: `STUDIO=... python3 compile.py w6l2/levels_w6l2.json w6l2/buildGround_w6l2.ts w6-l2` and `STUDIO=... python3 render.py w6l2/levels_w6l2.json areas.json OUTDIR w6-l2`.

Checks: road A 1,960 and road B 1,897 world px; worst turn 91 degrees in 20 px (limit 180). `docs/W6-L2-map-traced.jpg`: 998 legal spots on a 20 px grid.

Measured centre lines (painting px), from brightness profiles across the dark edge lines of the plank road: rift A (45, 110); road A corners (447, 110), (447, 377). Rift B (1355, 171); road B corners (953, 171), (953, 377). Shared road: (700, 377), (700, 580), (980, 580), (980, 705); Anchor (750, 705) at the radar post's east side, where the painted road ends. The road is about 45 px across here.

Open sky: the three pits, traced by hand on 2x crops with a 20 px grid and guided by a sky colour mask. Each pit takes in the beams seen through it and the broken plank stubs on its rim. The colour mask alone also caught one blue-grey steel plate south-west of the east pit; that plate is floor and stays buildable. Hangar mouth x 538 to 864, top to y 282 to 300; west launch shaft x 70 to 360, y 178 to 472; east launch shaft x 1034 to 1328, y 240 to 464. Label "No tower can stand in open sky" (the World 6 message).

Tower ground: the whole hangar floor, planks and steel plates alike, minus the pits, the radar post, and six stacks of crates, barrels, rope and the tool rack along the walls. `paintedRoad` is off, as on Skyport Docks: the plank road and plank floor are too close in colour, and the game keeps every point of a tower base 26 px from the road centre line. The game's keep-clear rules (Rift Locks bar, map edges, rifts, Anchor and Warden circles, 12 px around no-build shapes) apply on top.

Warden stays at the sketch's (0.44, 0.94), on open floor west of the radar post, clear of the strong ground inside the loop.
