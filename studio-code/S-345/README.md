# S-345: A scorer that cannot be reached rests for 30 seconds

Tested Dec 20 on a scratch copy of Studio cc62619 with S-339 to S-342 applied, and with S-343 to S-352 applied in order: the 1 edits apply, each FIND once; `npm run lint` and `npm run build` pass; `tools/studio-tests/s343_352.py` passes 20 of 20 at 1366 x 768 and at 1093 x 614, and the same script on the build before these prompts fails 14 checks (headless Chrome, a fake mic, a faked speech worker). `tools/studio-tests/s340_342.py` still passes 22 of 22 on top.

- `edits.txt`: the 1 edit for AI Studio, in order (src/lib/speech.ts).
- `apply_edits.py`: the same edit as a script. Claude uses it to test. AI Studio uses edits.txt.

What it does: In `speech.ts`, a request to the speech scorer that fails or times out now counts as a failure. Two in a row rest the scorer for 30 seconds, the same rest a server error already gets after three. While it rests, speak mode is off and the student taps; after 30 seconds the game tries the scorer again.

Why (audit, Dec 20): a "too busy" answer already rested the scorer, but a request that never arrived (Wi-Fi drop, scorer down) did not. Every word then waited the full listen plus up to 5 seconds, for the rest of the session.

Not tested: a real Wi-Fi drop.
