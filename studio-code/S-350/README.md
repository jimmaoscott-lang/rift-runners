# S-350: Battle shortcut keys stay quiet behind a card or with Ctrl held

Tested Dec 20 on a scratch copy of Studio cc62619 with S-339 to S-342 applied, and with S-343 to S-352 applied in order: the 2 edits apply, each FIND once; `npm run lint` and `npm run build` pass; `tools/studio-tests/s343_352.py` passes 20 of 20 at 1366 x 768 and at 1093 x 614, and the same script on the build before these prompts fails 14 checks (headless Chrome, a fake mic, a faked speech worker). `tools/studio-tests/s340_342.py` still passes 22 of 22 on top.

- `edits.txt`: the 2 edits for AI Studio, in order (src/App.tsx).
- `apply_edits.py`: the same edits as a script. Claude uses it to test. AI Studio uses edits.txt.

What it does: In `App.tsx`, the battle shortcuts (Escape, P, S) now do nothing while Ctrl, Alt or the search key is held, or while the Spanish help panel, a Battle Order card, a Scout Report card or the kill crystals tip is open.

Why (audit, Dec 20): S sent a wave and P paused behind those cards, and Ctrl+S (the browser's save) sent a wave too.

Not tested: the keys behind each of the four cards one by one.
