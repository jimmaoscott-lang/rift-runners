# S-568: cutscene pictures keep their top on short screens

Written and tested by Claude (December 29, 2026) on a scratch copy of the Studio at ae48b69. Nothing was pushed to the Studio.

| File | What it is |
|---|---|
| `CutscenePlayer.tsx.edits.txt` | One edit, one line. The cutscene picture is cut near its bottom first (`object-[50%_15%]`), and the slow zoom grows from near the top (`origin-[50%_25%]`) |

Checked with `tools/studio-tests/cutscene_crop.py` (top cut at 1093 x 500: 24 percent before, 9 percent after) and `cutscenes_world.py`.
