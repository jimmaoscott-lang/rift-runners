# W8-L2 Null Field trace (stage 1b, Dec 26, 2026)

Traced from Mr. Scott's painting `src/assets/images/map_w8_l2_null_field_1798314298586.jpg` (Studio 19af795, 1400 x 782, 146 KB).
Run in this order from this folder (numpy and pillow needed; `STUDIO=` a Studio clone for compile.py and render.py).

| File | What it does |
|---|---|
| `fit.py MAP.jpg` | The one road from measured corners. Writes `fit_paths.json` and `overlay.png` (not kept) |
| `loops.py` | Largest turn in any 20 px of road |
| `make_map.py` | Writes `../../power-plan/step9w8l2/map_traced.json`, `levels_w8l2.json` and the `w8-l2` entry of `../areas.json` |
| `buildGround_w8l2.ts` | `compile.py` output: the `'w8-l2'` rows for `src/data/buildGround.ts`. The newer levels in that file are written as `BUILD_GROUND['w8-l2'] = [...]`; `../../power-plan/step9w8l2/ground.py` shows the change |

Measured centre line (painting px): rift x 421, down to y 204, first slant to (899, 443), down to y 534, south road back to x 418, up to y 441, second slant to (890, 204), right to x 1065, down to the lamp's round base at (1148, 382). The two slants cross at (656, 322). Length 2,502 world px; worst turn 56 degrees in 20 px (limit 180). Coverage 1.15. 1,617 legal spots by the Python rule ([picture](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W8-L2-map-traced.jpg)).

No tower: the open rift along the north edge (down to y 78), the open rift and its cliff face in the south-west (it climbs to y 485), the null glass, the swirl, the four crystal clusters, the lamp and the two crates. Heat cracks and loose stones are rock.

Not compared spot by spot with the game. Stage 2 runs `spot_check.py` and `engine_grid.py`.
