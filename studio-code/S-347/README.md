# S-347: A line with no saved clip is looked up once

Tested Dec 20 on a scratch copy of Studio cc62619 with S-339 to S-342 applied, and with S-343 to S-352 applied in order: the 1 edits apply, each FIND once; `npm run lint` and `npm run build` pass; `tools/studio-tests/s343_352.py` passes 20 of 20 at 1366 x 768 and at 1093 x 614, and the same script on the build before these prompts fails 14 checks (headless Chrome, a fake mic, a faked speech worker). `tools/studio-tests/s340_342.py` still passes 22 of 22 on top.

- `edits.txt`: the 1 edit for AI Studio, in order (src/lib/audio.ts).
- `apply_edits.py`: the same edit as a script. Claude uses it to test. AI Studio uses edits.txt.

What it does: In `audio.ts`, `checkStaticTtsCache` remembers its answer for each line and voice. A line with no saved clip is looked up once in a session. A lookup that failed because the request itself failed (offline) is not remembered.

Why (audit, Dec 20): every spoken line with no saved clip asked the server for two to four files before speaking, on every tap, which delays the voice on slow school Wi-Fi.

Not tested: real audio (headless Chrome cannot hear).
