# S-341: Forge: sound choices show when the mic cannot score the word

Tested Dec 20 on a scratch copy of Studio cc62619 with S-339 applied (S-338 touches none of these files): the 3 edits apply, each FIND once; `npm run lint` and `npm run build` pass; `tools/studio-tests/s340_342.py` passes 22 of 22 at 1366 x 768 and at 1093 x 614 with S-340, S-341 and S-342 all applied (headless Chrome, a fake mic, a faked speech worker).

- `edits.txt`: the 3 edits for AI Studio, in order (src/components/RuneForgePanel.tsx).
- `apply_edits.py`: the same edits as a script. Claude uses it to test. AI Studio uses edits.txt.

What it does: in `RuneForgePanel.tsx`, with Speak First Tries above 0, the sound choices used to stay hidden until a scored miss. Now a mic that is down or cannot check the word shows the choices at once, and two tries in a row on one word with nothing heard or a checker error show them too. It does this by setting the word's spoken-try count to the Speak First setting, so nothing else changes. A scored miss still counts one try, as before. With Speak First Tries at 0 (the default) nothing changes.

Why (audit, Dec 20): speech recognition is never required. A student must always be able to reach the tap choices.

Not tested: a real mic, a real Chromebook, or a real permission bubble (the test fakes a mic that never answers).
