# W6-L4 Storm Gantry trace (stage 1b, Dec 20, 2026)

Traced from Mr. Scott's painting `src/assets/images/map_w6_l4_storm_gantry_1797795462228.jpg` (Studio 8e2a4af, 1400 x 782).
Run in this order from this folder (scipy, scikit-image and shapely needed; `STUDIO=` a Studio clone for compile.py and render.py).

| File | What it does |
|---|---|
| `fit.py MAP.jpg` | The two roads from measured corners: road A from the north-west rift, south, east along the cross beam, south down the east leg, west to the foot; road B the mirror; then one road south, east, south and west to the storm rod. Writes `fit_paths.json` [road A, road B] and `overlay.png` |
| `loops.py` | Largest turn in any 20 px of road (copied from w6l3) |
| `make_map.py` | Writes `../../power-plan/step9w6l4/map_traced.json` (roads, rifts, the Anchor at the storm rod, Warden, the three open corners as open sky and the storm rod as no-build shapes, no bridges), `levels_w6l4.json` and the `w6-l4` entry of `../areas.json` |
| `buildGround_w6l4.ts` | `compile.py` output: the `'w6-l4'` rows for `src/data/buildGround.ts` |

Commands: `python3 fit.py MAP.jpg`, `python3 loops.py`, `python3 make_map.py`, then from `..`: `STUDIO=... python3 compile.py w6l4/levels_w6l4.json w6l4/buildGround_w6l4.ts w6-l4` and `STUDIO=... python3 render.py w6l4/levels_w6l4.json areas.json OUTDIR w6-l4`.

Checks: both roads 2,237 world px; worst turn 78 degrees in 20 px (limit 180). `docs/W6-L4-map-traced.jpg`: 1,363 legal spots on a 20 px grid.

Measured centre lines (painting px), from colour runs across the pale plank road (about 27 px wide): rifts (460.5, 42) and (938.5, 42); west leg x 460.5, east leg x 938.5, cross beam y 215, foot run y 516.5, stem x 700, lower run y 611, east down x 1148, bottom run y 713; Anchor (960, 713) at the storm rod's base, where the painted road ends.

Against the sketch: the legs are at 0.33 and 0.67 of the width (sketch 0.36 and 0.64), the cross beam at 0.275 of the height (sketch 0.36), the foot, stem, lower run and east down within 0.01, the Anchor at 0.686 (sketch 0.60). Same shape and the same order of turns; no redo.

Open sky: the three corners, traced by hand on 2x crops with a 20 px grid. Each takes in the beams seen through it and the broken plank stubs on its rim. North-west: from the left edge to x 362, from the top to y 277. North-east: from x 1058 to the right edge, from the top to y 287. Low corner: from the left edge to x 484, from y 624 to the bottom. Label "No tower can stand in open sky".

Tower ground: the whole deck, planks and steel plates alike, minus the corners, the storm rod (base and mast), and ten prop spots (hook rails, rope coils, crates, bollards, the winch, rails). `paintedRoad` is off, as on the other World 6 maps.

Warden at (0.56, 0.93), on open deck west of the storm rod.

**One thing to look at in the game:** the storm rod's mast is painted across the lower road run at x 906 to 943, so creatures on that run walk over the mast.
