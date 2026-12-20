# S-342: Mic open: give up after 10 seconds and let a late mic go

Tested Dec 20 on a scratch copy of Studio cc62619 with S-339 applied (S-338 touches none of these files): the 2 edits apply, each FIND once; `npm run lint` and `npm run build` pass; `tools/studio-tests/s340_342.py` passes 22 of 22 at 1366 x 768 and at 1093 x 614 with S-340, S-341 and S-342 all applied (headless Chrome, a fake mic, a faked speech worker).

- `edits.txt`: the 2 edits for AI Studio, in order (src/lib/sealReading.ts, src/lib/speech.ts).
- `apply_edits.py`: the same edits as a script. Claude uses it to test. AI Studio uses edits.txt.

What it does: in `speech.ts`, the mic open (`getUserMedia`) now gives up after 10 seconds, so an unanswered permission bubble ends the listen as "down" and the student taps. A mic that arrives after that is stopped at once. If Tap only mode was switched on while the mic was opening, the mic is let go. In `sealReading.ts`, the read-aloud start gets the same 10 second limit and ends as "no-mic", which shows the tap path.

Why (audit, Dec 20): speech recognition is never required. A student must always be able to reach the tap choices.

Not tested: a real mic, a real Chromebook, or a real permission bubble (the test fakes a mic that never answers).
