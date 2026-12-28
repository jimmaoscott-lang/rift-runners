# S-521: a passage says "Read it again" before reads 2 and 3

Written and tested by Claude (Dec 28, 2026) on a scratch copy of the Studio. Base: Studio 7ab8eef. S-520 may be in already or not; it touches no code.

## What it changes
- Reads 2 and 3 open on a gold card, "Read it again", with the passage put away. The student taps "Start read 2" (or 3) to bring the passage back.
- The top of the card shows three steps, 1, 2 and 3. A done read has a check mark.
- On reads 2 and 3 the buttons say "READ IT ALOUD AGAIN" and "I read it again" in place of "READ IT ALOUD" and "Done".
- When a new part of the card shows, its big button waits 0.9 seconds, so a tap or key meant for the last word does nothing.
- After a read, the card and the Forge line say whether the passage comes back.

Pay, scoring, the mic, the tap questions, records and the 2 to 4 words between reads do not change.

## Files (each FIND appears once; apply in order)
| File | What to do |
|---|---|
| `PassageCard.tsx.edits.txt` | src/components/PassageCard.tsx, 21 edits |
| `RuneForgePanel.tsx.edits.txt` | src/components/RuneForgePanel.tsx, 2 edits |

Do not copy `S-521.patch`.

## Tests (scratch copy)
- Type check and build pass. The edit files give exactly the tested files.
- `w8l4_words_play.py` parts again and again2: 34 of 34 and 13 of 13 at 1366 x 768 and 1093 x 614. As a card shows, up to 19 quick taps and 57 key presses do nothing.
- Older parts tap, tap2, mic and mic2: 19, 5, 13 and 8, all pass.
- 1093 x 500 with the largest text and Spanish on: the tap buttons are all on the screen (they were cut off before). The mic button is cut by 6 pixels of 44; it can still be read and tapped.
