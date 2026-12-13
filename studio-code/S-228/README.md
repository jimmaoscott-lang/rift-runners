# S-228: the new cutscene words (and the clip list for S-229 and S-230)

Written and tested by Claude (December 13, 2026) on a scratch copy of the Studio at 7dd3418 plus S-227. Nothing was pushed to the Studio.

## Files
| File | What it is |
|---|---|
| `cutsceneScripts.ts` | Copy whole to `src/data/cutsceneScripts.ts`. The words of every cutscene of all 21 levels (98 beats), with captions, the Spanish captions, `getCutsceneScript(level, id)` (puts the words on the level's own pictures; cached so the object stays the same between redraws), `getScriptSpanishCaption`, and `allScriptBeats`. Generated: do not edit by hand. Source: `tools/cutscenes/scripts_source.py`, rebuilt with `tools/cutscenes/build.py`. |
| `wiring.patch` | Reference for the three edits in `App.tsx` and `CutscenePlayer.tsx` (the S-228 prompt lists them). Applies on top of S-227. |
| `clips.json` | Every beat by world: id, voice text, voice style, and whether a clip already exists in `tts-cache`. S-229 and S-230 record the ones marked false. |
| `s228.test.mts` | Unit check, 1,515 checks. Run from a Studio copy: `NEW=<copy> node_modules/.bin/tsx s228.test.mts`. Add `CLIPS=<tts-cache folder>` to count missing clips and `NEED_ALL=1` to fail when any is missing. |

## What changes in the game
- The words come from this file; the pictures, titles and the old text stay in `level1.ts` and are not used. A level with no victory beats (W1-L5, W2-L5, W3-L6, W4-L5) skips its victory scene: the Level Report's Next goes straight to the results.
- Beat ids kept from the old scripts keep their clips. Changed beats got new ids (`v2`, `v3`), so a clip is never played against words it was not recorded for.
- Spanish captions come from this file first, then from `ellSpanish.ts` (still used for Basic Training).

## Tests (scratch copy of 7dd3418 + S-227)
- Lint and build pass.
- `s228.test.mts`: 1,515 of 1,515 (21 levels; 3 / 2 / 1 beats per scene, boss victories empty; unique ids; voice length; Spanish lines match the captions; no dashes; no line says locks are saved or that frost hits fliers; the merged script is the same object on every call; unknown levels use their own cutscene). 18 of 98 clips recorded before S-229 and S-230.
- `tools/studio-tests/s227_228_cutscenes.py` at both sizes: 20 of 20 (voice does not restart; Level 3's new second scene; W1-L5 and W2-L5 wins go from the Level Report to the results with no scene and no console error; a W1-L4 win plays a two-scene victory; the W2-L5 defeat shows its tip).
