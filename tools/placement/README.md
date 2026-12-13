# Tower placement tools (S-189, S-190)

Claude's tools for the tower ground maps. Plan: `docs/PLACEMENT-FIX-PLAN.md`. Run everything from a scratch folder; never from inside the Studio clone.

| File | What it does |
|---|---|
| `dump_levels.mts` | Dumps every free-placement level's roads, rifts, Anchor, Warden, no-build shapes and map picture to JSON. Run from a Studio folder: `node_modules/.bin/tsx <this> OUT.json` |
| `geom.py` | The rule in Python: road curves, today's rule (`current_rule`, with the old colour test), the painted-road finder, `ground_mask`, `clean_mask`, `mask_rule` (the S-189 rule) and `painted_pads` |
| `areas.json` | Claude's tracing for each map: open-ground `areas`, `cuts`, new no-build `zones`, `islands` (open ground inside a cut), and painted-road settings (`roadTol`, `roadReach`, `roadPad`). Areas labelled as pads become `BUILD_PADS` |
| `compile.py` | Builds each map's 10 px ground mask and writes the TypeScript rows for `src/data/buildGround.ts` (plus `mask_<id>.npy`; prints pad centres) |
| `render.py` | Before and after pictures per map, with spot counts |
| `build_page.py` | Builds `placement-check.html` and `placement-check/` from the pictures |
| `engine_grid.py` | Opens the built game and compares where it allows an Archer Tower (20 px grid) with `mask_rule`. Needs the build served under `/rift-runners-studio/` |
| `spot_check.py` | Checks every Lab robot tower spot (from `studio-code/S-189/s189.test.mts`, `OUT=`) against `mask_rule` |
| `s191_pictures.py` | S-191 before and after pictures for retraced maps and their section at the top of `placement-check.html` (rerun after `build_page.py`, which rewrites the page) |
| `s200_pictures.py` | S-200 Barnacle Wreck before (no traced ground) and after pictures, and the S-200 section of `placement-check.html` (rerun after `build_page.py` and `s191_pictures.py`) |
| `make_edits.py` | Writes `.edits.txt` FIND and REPLACE files from a base and a changed Studio file, and checks they rebuild the changed file exactly |
| `road_width.py`, `overlay_before.py`, `clusters.py`, `bands.py`, `gridimg.py`, `add.py` | Helpers used while tracing |

## A new map (from W4-L4 on)
1. After the map prompt is synced, dump the levels, trace the map's open ground in `areas.json` (areas, cuts, zones, islands), and look at `render.py`'s after picture until every green dot is on ground a tower may use.
2. `compile.py` for that level; add its rows to `src/data/buildGround.ts` in the World prompt's prewritten code (and remove a stand-in line such as `BUILD_GROUND['w4-l4'] = BUILD_GROUND['w4-l3']`).
3. Check with `s189.test.mts` (MASKS), `spot_check.py` and `engine_grid.py`.
