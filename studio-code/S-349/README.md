# S-349: Remove the stray 0 on the Basic Training results screen

Tested Dec 20 on a scratch copy of Studio cc62619 with S-339 to S-342 applied, and with S-343 to S-352 applied in order: the 1 edits apply, each FIND once; `npm run lint` and `npm run build` pass; `tools/studio-tests/s343_352.py` passes 20 of 20 at 1366 x 768 and at 1093 x 614, and the same script on the build before these prompts fails 14 checks (headless Chrome, a fake mic, a faked speech worker). `tools/studio-tests/s340_342.py` still passes 22 of 22 on top.

- `edits.txt`: the 1 edit for AI Studio, in order (src/components/ResultsScreen.tsx).
- `apply_edits.py`: the same edit as a script. Claude uses it to test. AI Studio uses edits.txt.

What it does: In `ResultsScreen.tsx`, the bonus summary test `result.bonusTotal && result.bonusTotal > 0` becomes `(result.bonusTotal ?? 0) > 0`. When a level has 0 bonus waves the old test left the number 0 on the screen.

Why (audit, Dec 20): Basic Training has 0 bonus waves, and React printed that 0 on its results screen after a win.

Not tested: the Basic Training results screen in a browser (the test script has no check for it).
