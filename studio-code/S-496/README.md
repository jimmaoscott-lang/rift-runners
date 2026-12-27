# S-496: the World 5 cutscene words

Written and tested by Claude (December 27, 2026) on a scratch copy of the Studio at d9b1085. Nothing was pushed to the Studio.

| File | What it is |
|---|---|
| `cutsceneScripts.ts` | Copy whole over `src/data/cutsceneScripts.ts`. It is the S-228 file plus World 5: 23 new beats (Levels 1 to 4: two opening, two victory, one defeat; Level 5: two opening, one defeat). Worlds 1 to 4 are the same words, and only one comment line changed. Generated: edit `tools/cutscenes/scripts_source.py` and run `tools/cutscenes/build.py` |
| `clips.json` | Every beat by world: id, voice text, voice style, and whether a clip exists. S-497 records the 23 in "w5" |
| `s496.test.mts` | Unit check. From a Studio copy: `NEW=<copy> node_modules/.bin/tsx s496.test.mts`; add `CLIPS=<tts-cache folder>` and `NEED_ALL=1` after S-497 |

No other code changes: `App.tsx` already asks `getCutsceneScript` for every level, and Titan Forge already plays its video after a win.

**Tests (scratch copy):** lint and build pass; `s496.test.mts` 1,875 of 1,875 (98 of 121 clips recorded, the 23 new ones missing); `tools/studio-tests/s496_w5_cutscenes.py` 62 of 62 at 1366 x 768 and at 1093 x 614.
