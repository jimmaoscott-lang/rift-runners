# W5-L5 Titan Forge trace (stage 1b, Dec 17, 2026)

Traced from Mr. Scott's painting `src/assets/images/map_w5_l5_titan_forge_1797526636604.jpg` (Studio 60ffa0c, 1400 x 782).
Run in this order from this folder (scipy needed; `STUDIO=` a Studio clone for compile.py and render.py).

| File | What it does |
|---|---|
| `fit.py MAP.jpg` | The one road from the rift and 9 corners, measured as centre lines of the pale stone band by band and checked on 2x zoomed copies with a 20 px grid. Each corner becomes two points 55 world px back along its legs (the painted corners are wide and round; 24 px made small loops). Writes `fit_paths.json` [road] and `road_px.png` |
| `make_map.py` | Writes `../../power-plan/step9w5l5/map_traced.json` (road, rift, Anchor at the beacon, Warden, the forge and three lava pools as no-build shapes), `levels_w5l5.json` and the `w5-l5` entry of `../areas.json` |
| `buildGround_w5l5.ts` | `compile.py` output: the `'w5-l5'` rows for `src/data/buildGround.ts` |
| `loops.py` | Copied from w5l4: largest turn in any 20 px of road |

Commands: `python3 fit.py MAP.jpg`, `python3 make_map.py`, then from `..`: `STUDIO=... python3 compile.py w5l5/levels_w5l5.json w5l5/buildGround_w5l5.ts w5-l5` and `STUDIO=... python3 render.py w5l5/levels_w5l5.json areas.json OUTDIR w5-l5`.

Checks: road 2,706 world px, worst turn 92 degrees in 20 px (limit 180). `docs/W5-L5-map-traced.jpg`: 1,297 legal spots on a 20 px grid.

Measured centre lines (painting px): rift (718, 397); corners (811, 400), (811, 504), (617, 504), (617, 301), (923, 301), (923, 612), (504, 612), (504, 169), (150, 169); Anchor (125, 222) at the beacon.

Tower ground: the caldera floor minus the west ash, dead tree and beacon ledge, the east ash, crags, dead trees and rocks, and the painted road. No-build shapes (also in the Lab): the forge (anvil, rock dais and the white-hot metal pool) and the three lava pools. The game's own keep-clear rules (Rift Locks bar, map edges, rift, Anchor and Warden circles) apply on top.
