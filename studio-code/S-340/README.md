# S-340: Rift Scan word check: tap choices after two tries with no usable answer

Tested Dec 20 on a scratch copy of Studio cc62619 with S-339 applied (S-338 touches none of these files): the 3 edits apply, each FIND once; `npm run lint` and `npm run build` pass; `tools/studio-tests/s340_342.py` passes 22 of 22 at 1366 x 768 and at 1093 x 614 with S-340, S-341 and S-342 all applied (headless Chrome, a fake mic, a faked speech worker).

- `edits.txt`: the 3 edits for AI Studio, in order (src/components/RiftScanScreen.tsx).
- `apply_edits.py`: the same edits as a script. Claude uses it to test. AI Studio uses edits.txt.

What it does: in `RiftScanScreen.tsx`, counts the mic tries on the current word that came back with nothing usable (quiet, or a checker error). The first shows the "I did not catch that" line as today. The second switches that one word to the three tap choices. The count resets on every new word, so the next word starts on the mic again.

Why (audit, Dec 20): speech recognition is never required. A student must always be able to reach the tap choices.

Not tested: a real mic, a real Chromebook, or a real permission bubble (the test fakes a mic that never answers).
