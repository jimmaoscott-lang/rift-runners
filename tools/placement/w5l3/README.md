# W5-L3 Obsidian Hall trace (stage 1b, Dec 16, 2026)

Traced from Mr. Scott's painting `src/assets/images/map_w5_l3_obsidian_hall_1797435344191.jpg` (Studio d79e5bf, 1400 x 782).
Run in this order from this folder (scipy needed; `STUDIO=` a Studio clone for compile.py and render.py).

| File | What it does |
|---|---|
| `fit.py MAP.jpg` | Both roads from corners measured by hand on 2x zoomed copies with a 20 px grid: road A (west rift, purple ramp, west gallery), road B (east rift, purple stretch, east gallery), then the shared nave to the throne. Each corner becomes two points 24 world px back along its legs, as w5l2. Writes `fit_paths.json` [A, B] and `road_px.png` (pale stone near the hand road, for looking only) |
| `make_map.py` | Writes `../../power-plan/step9w5l3/map_traced.json` (two roads, two rifts, Anchor, Warden, eight pillars as no-build shapes), `levels_w5l3.json` (for compile.py and render.py) and the `w5-l3` entry of `../areas.json` |
| `buildGround_w5l3.ts` | `compile.py` output: the `'w5-l3'` rows for `src/data/buildGround.ts` |
| `loops.py` | Copied from w5l1: largest turn in any 20 px of road |

Checks: `python3 loops.py fit_paths.json` (roads 2,430 and 2,436 px, worst turn 150 degrees in 20 px; the limit is 180). `render.py` picture: `docs/W5-L3-map-traced.jpg` (1,240 legal spots on a 20 px grid).

Tower ground: the whole hall floor minus the west crags, rift and broken wall; the top wall; the east crags, rift, broken wall and rocks; the Obsidian Throne and dais; the two fallen pillars; the eight pillars; two rock spots by the east nave corner; and the painted road. The game's own keep-clear rules (Rift Locks bar bottom left, map edges, rift, Anchor and Warden circles) apply on top, as on every map.
