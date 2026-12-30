# S-558: the World 6, 7 and 8 cutscene words

Written and tested by Claude (December 29, 2026) on a scratch copy of the Studio at 6325804. Nothing was pushed to the Studio.

| File | What it is |
|---|---|
| `cutsceneScripts.ts` | Copy whole over `src/data/cutsceneScripts.ts`. It is the S-496 file plus Worlds 6, 7 and 8: 69 new beats (Levels 1 to 4 of each world: two opening, two victory, one defeat; Level 5: two opening, one defeat). Worlds 1 to 5 are the same words, and only one comment line changed. Generated: edit `tools/cutscenes/scripts_source.py` and run `tools/cutscenes/build.py` |
| `clips.json` | Every beat by world: id, voice text, voice style, and whether a clip exists. S-559 records the 23 in "w6", S-562 the 23 in "w7", S-565 the 23 in "w8" |
| `s558.test.mts` | Unit check. From a Studio copy: `NEW=<copy> node_modules/.bin/tsx s558.test.mts`; add `CLIPS=<tts-cache folder>` and `WORLDS=w6` after S-559. It also checks that every tower a script names can be built on that level and that every creature it names walks there |

No other code changes: `App.tsx` already asks `getCutsceneScript` for every level, and the three boss levels already play their videos after a win.
