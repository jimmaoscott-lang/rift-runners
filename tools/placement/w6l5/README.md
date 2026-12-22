# W6-L5 Overlord Spire trace (stage 1b, Dec 22, 2026)

Traced from Mr. Scott's painting `src/assets/images/map_w6_l5_overlord_spire_1797947591203.jpg` (Studio d98aaf4, 1400 x 782, 161 KB).
Run in this order from this folder (numpy and pillow needed; `STUDIO=` a Studio clone for compile.py and render.py).

| File | What it does |
|---|---|
| `fit.py MAP.jpg` | The one road from measured corners: out of the spire's gate, west, south, east, south, west, south, east to the beacon. Writes `fit_paths.json` and `overlay.png` |
| `loops.py` | Largest turn in any 20 px of road (copied from w6l4) |
| `make_map.py` | Writes `../../power-plan/step9w6l5/map_traced.json` (road, rift, Anchor, Warden, the two open sky flanks, the spire and the beacon as no-build shapes), `levels_w6l5.json` and the `w6-l5` entry of `../areas.json` |
| `buildGround_w6l5.ts` | `compile.py` output: the `'w6-l5'` rows for `src/data/buildGround.ts` |

Commands: `python3 fit.py MAP.jpg`, `python3 loops.py`, `python3 make_map.py`, then from `..`: `STUDIO=... python3 compile.py w6l5/levels_w6l5.json w6l5/buildGround_w6l5.ts w6-l5` and `STUDIO=... python3 render.py w6l5/levels_w6l5.json areas.json OUTDIR w6-l5`.

Checks: road 2,347 world px; worst turn 45 degrees in 20 px (limit 180). `docs/W6-L5-map-traced.jpg`: 650 legal spots on a 20 px grid.

Measured centre lines (painting px): rift (700, 88); run 1 y 154; west leg 1 x 421 to 418; run 2 y 281; east leg x 977 to 985; run 3 y 407; west leg 2 x 420 to 416; run 4 y 534.5; Anchor (700, 534.5).

Against the sketch: every run and leg is within 0.01 of its sketched place. **One difference: the last short leg.** The sketch turned south at (0.50, 0.68) and ended at (0.50, 0.78). In the painting the road stops at the beacon's lamp (it passes behind the lamp at x 680 and does not come out), and the beacon's mast and base cover the ground where the last leg would be. The Anchor is set where the painted road ends, at the lamp (0.50, 0.68), so no creature walks down over the beacon. No redo.

Tower ground: the fortress floor, minus the sky with its broken rim and low parapets, the spire, the beacon, three terrace edges (low wall and steps) and ten prop spots (crates, bollards, vents, cables). The railings are drawn standing up, so the floor behind them runs to the foot of the posts; a tower may stand right behind a railing and will cover a piece of it. A first trace that cut the whole railing drawing left 552 spots and almost none on the middle terraces.

Warden at (0.59, 0.77), on open floor south-east of the lamp.
