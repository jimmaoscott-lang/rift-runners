# S-352: Send the screen a battle update only when a number changed

Tested Dec 20 on a scratch copy of Studio cc62619 with S-339 to S-342 applied, and with S-343 to S-352 applied in order: the 2 edits apply, each FIND once; `npm run lint` and `npm run build` pass; `tools/studio-tests/s343_352.py` passes 20 of 20 at 1366 x 768 and at 1093 x 614, and the same script on the build before these prompts fails 14 checks (headless Chrome, a fake mic, a faked speech worker). `tools/studio-tests/s340_342.py` still passes 22 of 22 on top.

- `edits.txt`: the 2 edits for AI Studio, in order (src/game/CanvasBattleEngine.ts).
- `apply_edits.py`: the same edits as a script. Claude uses it to test. AI Studio uses edits.txt.

What it does: In `CanvasBattleEngine.ts`, `emitSnapshot()` builds the same battle numbers as before, then compares them with the last set it sent. If nothing changed it sends nothing. Before, it sent a fresh copy about 7 times a second, and each one redrew the whole app and HUD.

Why (audit, Dec 20): the whole screen was redrawn about 7 times a second during battle even when no number had changed, which competes with the battle drawing on a weak Chromebook.

Not tested: how much faster it feels on a real Chromebook.
