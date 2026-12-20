# W6-L3 Cloud Deck trace (stage 1b, Dec 20, 2026)

Traced from Mr. Scott's painting `src/assets/images/map_w6_l3_cloud_deck_1797725024372.jpg` (Studio db307c4, 1400 x 782).
Run in this order from this folder (scipy, scikit-image and shapely needed; `STUDIO=` a Studio clone for compile.py and render.py).

| File | What it does |
|---|---|
| `fit.py MAP.jpg` | The two roads from measured corners: road A from the north-west rift, east, north, east along the top, south to the join; road B from the west rift, east, south, east, north, east to the join; then one road east, south and west to the beacon. Writes `fit_paths.json` [road A, road B] and `overlay.png` |
| `loops.py` | Largest turn in any 20 px of road (copied from w6l2) |
| `make_map.py` | Writes `../../power-plan/step9w6l3/map_traced.json` (roads, rifts, the Anchor at the beacon, Warden, the three holes as open sky and the beacon as no-build shapes, no bridges), `levels_w6l3.json` and the `w6-l3` entry of `../areas.json` |
| `buildGround_w6l3.ts` | `compile.py` output: the `'w6-l3'` rows for `src/data/buildGround.ts` |

Commands: `python3 fit.py MAP.jpg`, `python3 loops.py`, `python3 make_map.py`, then from `..`: `STUDIO=... python3 compile.py w6l3/levels_w6l3.json w6l3/buildGround_w6l3.ts w6-l3` and `STUDIO=... python3 render.py w6l3/levels_w6l3.json areas.json OUTDIR w6-l3`.

Checks: road A 2,381 and road B 2,175 world px; worst turn 69 degrees in 20 px (limit 180). `docs/W6-L3-map-traced.jpg`: 1,100 legal spots on a 20 px grid.

Measured centre lines (painting px), from brightness profiles across the pale plank road (about 27 px of pale plank between dark edge lines): rift A (45, 133.5); road A corners (335.5, 133.5), (335.5, 77.5), (938.5, 77.5). Rift B (45, 313); road B corners (378.5, 313), (378.5, 595), (728, 595), (728, 540). Shared road from the join (938.5, 540): (1232, 540), (1232, 705); Anchor (958, 705) at the beacon's east side, where the painted road ends.

Open sky: the three holes, traced by hand on 2x crops with a 20 px grid and guided by a sky colour mask. Each hole takes in the beams seen through it and the broken plank stubs on its rim. The colour mask also caught the three white cloud wisps drifting over the deck and patches of the blue-grey steel plates; those are deck and stay buildable. The well x 476 to 852, y 200 to 472; the broken corner from x 1045 to the right edge, from the top to y 286 (a beam notch to y 340 at x 1316); the low corner from the left edge to x 478, from y 628 to the bottom. Label "No tower can stand in open sky" (the World 6 message).

Tower ground: the whole deck, planks and steel plates alike, minus the holes, the beacon, and thirteen prop spots (crates, sacks, barrels, rope, rails and hooks along the edges). `paintedRoad` is off, as on Skyport Docks and Hangar Nine. The game's keep-clear rules (Rift Locks bar, map edges, rifts, Anchor and Warden circles, 12 px around no-build shapes) apply on top.

Warden moved from the sketch's (0.58, 0.94), where a painted sack sits, to (0.59, 0.88) on open deck west of the beacon.
