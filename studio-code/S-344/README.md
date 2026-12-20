# S-344: A battle error shows a message in place of a frozen board

Tested Dec 20 on a scratch copy of Studio cc62619 with S-339 to S-342 applied, and with S-343 to S-352 applied in order: the 1 edits apply, each FIND once; `npm run lint` and `npm run build` pass; `tools/studio-tests/s343_352.py` passes 20 of 20 at 1366 x 768 and at 1093 x 614, and the same script on the build before these prompts fails 14 checks (headless Chrome, a fake mic, a faked speech worker). `tools/studio-tests/s340_342.py` still passes 22 of 22 on top.

- `edits.txt`: the 1 edit for AI Studio, in order (src/game/CanvasBattleEngine.ts).
- `apply_edits.py`: the same edit as a script. Claude uses it to test. AI Studio uses edits.txt.

What it does: In `CanvasBattleEngine.ts`, the frame loop is split in two: `loop` now wraps the old body (`loopStep`) in a try and catch. A frame that fails is skipped and the canvas is reset for the next one. After about half a second of failed frames in a row the game shows a toast, and repeats it every 5 seconds while the problem lasts. If the error stops, the battle carries on.

Why (audit, Dec 20): an error inside the battle code repeated on every frame and left a frozen or half-drawn board with no message and no way to tell what to do.

Not tested: a real crash, since none is known.
