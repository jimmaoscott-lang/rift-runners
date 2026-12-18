# W6-L1 Skyport Docks trace (stage 1b, Dec 18, 2026)

Traced from Mr. Scott's painting `src/assets/images/map_w6_l1_skyport_docks_1797555230096.jpg` (Studio c21d8d8, 1400 x 782).
Run in this order from this folder (scipy, scikit-image and shapely needed; `STUDIO=` a Studio clone for compile.py and render.py).

| File | What it does |
|---|---|
| `fit.py MAP.jpg` | The two roads from measured corners: road A from the west rift, road B from the east rift, both down their dock, across a long rope bridge to the hub, then one shared road south over the short bridge and the zigzag to the lighthouse. Each corner becomes two points 30 world px back along its legs. Writes `fit_paths.json` [road A, road B] and `overlay.png` |
| `loops.py` | Largest turn in any 20 px of road (copied from w5l4) |
| `docks.py MAP.jpg` | The four dock tops (brown wood, not the dark iron undersides), with the rope bridges over open sky cut out, simplified to polygons. Writes `docks.json` |
| `make_map.py` | Writes `../../power-plan/step9w6l1/map_traced.json` (roads, rifts, the Anchor at the lighthouse door, Warden, open sky and the lighthouse as no-build shapes, the three bridges), `levels_w6l1.json` and the `w6-l1` entry of `../areas.json` |
| `buildGround_w6l1.ts` | `compile.py` output: the `'w6-l1'` rows for `src/data/buildGround.ts` |

Commands: `python3 fit.py MAP.jpg`, `python3 docks.py MAP.jpg`, `python3 make_map.py`, then from `..`: `STUDIO=... python3 compile.py w6l1/levels_w6l1.json w6l1/buildGround_w6l1.ts w6-l1` and `STUDIO=... python3 render.py w6l1/levels_w6l1.json areas.json OUTDIR w6-l1`.

Checks: road A 2,267 and road B 2,240 world px, worst turn 147 degrees in 20 px (limit 180). `docs/W6-L1-map-traced.jpg`: 131 legal spots on a 20 px grid.

Measured centre lines (painting px): rift A (40, 76); road A corners (210, 76), (210, 285), (568, 391). Rift B (1355, 156); road B corners (1190, 156), (1190, 362), (832, 391). Shared road: (700, 391), (700, 618), (896, 618), (896, 680), (505, 680), (505, 720); Anchor (695, 722) at the lighthouse door. The bridge centre lines are straight: west (212, 285) to (565, 392), east (1190, 362) to (830, 391), south x = 700 from y 402 to 588.

Tower ground: the four dock tops minus the crate stacks, coiled rope and the lighthouse. `paintedRoad` is off for this map: the plank road and the plank deck are too close in colour for the colour test, and the game already keeps every point of a tower base 26 px from the road centre line, wider than the painted road (about 25 px across). Open sky is a no-build shape labelled "No tower can stand in open sky" (the World 6 message), so the game shows that line when a student tries the sky. The game's keep-clear rules (Rift Locks bar, map edges, rifts, Anchor and Warden circles, 12 px around no-build shapes) apply on top.

Warden at (0.58, 0.93), beside the lighthouse below the middle zigzag, on deck no tower can use (the map's bottom edge rule). At the sketch's spot (0.42, 0.80) it would have covered the strong area by the lighthouse.
