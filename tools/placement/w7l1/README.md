# W7-L1 Vault Gate trace (stage 1b, Dec 22, 2026)

Traced from Mr. Scott's painting `src/assets/images/map_w7_l1_vault_gate_1797957830090.jpg` (Studio 8f84675, 1400 x 782, 201 KB).
Run in this order from this folder (numpy and pillow needed; `STUDIO=` a Studio clone for compile.py and render.py).

| File | What it does |
|---|---|
| `fit.py MAP.jpg` | The west and east roads from measured corners. Writes `fit_paths.json` and `overlay.png` |
| `loops.py` | Largest turn in any 20 px of road (copied from w6l5) |
| `make_map.py` | Writes `../../power-plan/step9w7l1/map_traced.json` (roads, rift, Anchor, Warden, the two pools, the wall and the gate as no-build shapes), `levels_w7l1.json` and the `w7-l1` entry of `../areas.json` |
| `buildGround_w7l1.ts` | `compile.py` output: the `'w7-l1'` rows for `src/data/buildGround.ts` |

Commands: `python3 fit.py MAP.jpg`, `python3 loops.py`, `python3 make_map.py`, then from `..`: `STUDIO=... python3 compile.py w7l1/levels_w7l1.json w7l1/buildGround_w7l1.ts w7-l1` and `STUDIO=... python3 render.py w7l1/levels_w7l1.json areas.json OUTDIR w7-l1`.

Checks: roads 2,285 and 2,283 world px by the fit; worst turn 44 degrees in 20 px (limit 180). `docs/W7-L1-map-traced.jpg`: 738 legal spots on a 20 px grid, and the Lab's own rule gives the same 738.

Measured centre lines (painting px): rift (701, 103), the middle of the swirl; fork y 201; west road x 308.5; east road x 1092.5; join y 470; south leg x 700.5; run y 565.5; east leg x 1064; last run y 675; Anchor (701, 675), the lighthouse. The painted road is 20 to 21 px wide between its ink lines.

Against the sketch: every road corner is within 0.01 of its place. **One difference: the gate wall.** The sketch had it down to 0.09 of the height; the painting takes it to 0.20, and the swirl sits at 0.13 (sketch 0.07). So the road starts lower, and no tower fits between the wall and the first run of road. No redo.

Tower ground: the whole stone floor, minus the wall and gate, the water with its broken grey face, the lighthouse and crates, torches, fallen blocks, chains, and the puddles (one rule for a student: water is never tower ground). The flat slab tops round both pools are floor.

Warden at (0.42, 0.90), on open floor south-west of the lighthouse.
