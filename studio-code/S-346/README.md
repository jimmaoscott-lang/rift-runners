# S-346: The Forge closes the mic when the word changes or the battle ends

Tested Dec 20 on a scratch copy of Studio cc62619 with S-339 to S-342 applied, and with S-343 to S-352 applied in order: the 3 edits apply, each FIND once; `npm run lint` and `npm run build` pass; `tools/studio-tests/s343_352.py` passes 20 of 20 at 1366 x 768 and at 1093 x 614, and the same script on the build before these prompts fails 14 checks (headless Chrome, a fake mic, a faked speech worker). `tools/studio-tests/s340_342.py` still passes 22 of 22 on top.

- `edits.txt`: the 3 edits for AI Studio, in order (src/components/RuneForgePanel.tsx).
- `apply_edits.py`: the same edits as a script. Claude uses it to test. AI Studio uses edits.txt.

What it does: In `RuneForgePanel.tsx`, the Forge now tracks whether its mic is open. If the word changes or the Forge closes while it is, the listen is cancelled, game sound comes back at once, and the late result is dropped, so the old word is never scored.

Why (audit, Dec 20): a listen kept running for up to 9 seconds after the word changed or the battle ended. Game sound stayed muted for that time, and a late match could count for a word no longer on screen.

Not tested: a real mic.
