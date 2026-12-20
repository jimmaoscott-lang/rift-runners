# S-351: Ask for the reduced-motion setting once

Tested Dec 20 on a scratch copy of Studio cc62619 with S-339 to S-342 applied, and with S-343 to S-352 applied in order: the 1 edits apply, each FIND once; `npm run lint` and `npm run build` pass; `tools/studio-tests/s343_352.py` passes 20 of 20 at 1366 x 768 and at 1093 x 614, and the same script on the build before these prompts fails 14 checks (headless Chrome, a fake mic, a faked speech worker). `tools/studio-tests/s340_342.py` still passes 22 of 22 on top.

- `edits.txt`: the 1 edit for AI Studio, in order (src/game/CanvasBattleEngine.ts).
- `apply_edits.py`: the same edit as a script. Claude uses it to test. AI Studio uses edits.txt.

What it does: In `CanvasBattleEngine.ts`, `isCalmMotion()` used to ask the browser for the reduced-motion setting on every call, and it is called from 87 places, many inside per-creature loops. It now keeps the browser's answer object, which stays up to date by itself.

Why (audit, Dec 20): in one second of battle the game asked the browser for that setting 524 times in the test, which is wasted work on a weak Chromebook.

Not tested: how much faster it feels on a real Chromebook.
