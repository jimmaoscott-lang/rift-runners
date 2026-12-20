# S-343: Battle art tries again when a picture fails to load

Tested Dec 20 on a scratch copy of Studio cc62619 with S-339 to S-342 applied, and with S-343 to S-352 applied in order: the 2 edits apply, each FIND once; `npm run lint` and `npm run build` pass; `tools/studio-tests/s343_352.py` passes 20 of 20 at 1366 x 768 and at 1093 x 614, and the same script on the build before these prompts fails 14 checks (headless Chrome, a fake mic, a faked speech worker). `tools/studio-tests/s340_342.py` still passes 22 of 22 on top.

- `edits.txt`: the 2 edits for AI Studio, in order (src/game/sprites.ts).
- `apply_edits.py`: the same edits as a script. Claude uses it to test. AI Studio uses edits.txt.

What it does: In `sprites.ts`, a picture that fails to load is tried two more times, 0.7 seconds apart. If the art still cannot load, the failure is no longer remembered for the whole session, so the next battle tries again.

Why (audit, Dec 20): all 118 battle pictures load as one group, and the game remembered a failed group until the page was reloaded. One dropped picture on school Wi-Fi left every battle on plain circles.

Not tested: real school Wi-Fi.
