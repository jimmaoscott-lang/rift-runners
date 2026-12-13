# S-227: the cutscene voice line must not restart when the app redraws

Written and tested by Claude (December 13, 2026) on a scratch copy of the Studio at 7dd3418 (S-226 synced). Nothing was pushed to the Studio.

## Why
`CutscenePlayer.tsx` lists `onComplete` in the dependency list of the effect that plays each voice line. `App.tsx` passes `onComplete` as a new inline arrow function on every render, so any redraw of the app (opening the voice picker, a settings change, a toast) stopped the line and started it again from the beginning. Claude reproduced it in headless Chrome on 7dd3418: the clip played once, then a second time when the voice picker opened three seconds in.

## What changes
`cutscenePlayer.patch` (reference; AI Studio makes the three edits listed in the S-227 prompt): a ref that always holds the newest `onComplete`, the last-beat call goes through the ref, and `onComplete` leaves the dependency list. `src/components/CutscenePlayer.tsx` only.

## Tests (scratch copy of 7dd3418)
- Lint and build pass.
- `tools/studio-tests/s227_228_cutscenes.py` check A at 1366 x 768 and 1093 x 614: the opening of Level 2 plays its clip once, opening the voice picker 3 seconds in does not play it again, the scene is still scene 1, no console errors. On the unchanged 7dd3418 the same steps give two plays.
