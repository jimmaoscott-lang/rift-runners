# S-493: no read back after a right sentence

Written and tested by Claude (Dec 27, 2026) on a scratch copy of the Studio. Base: Studio a655d2b with S-492.

## What it adds
- After a right read on the mic, a sentence card goes straight to the next word. The Hear button, the sound choices and the second miss still play the recorded sentence.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `PhraseCard.tsx.edits.txt` | src/components/PhraseCard.tsx, 9 blocks |

Do not copy `S-493.patch`.

## Tests (scratch copy)
- Type check and build pass. The edit file gives exactly the tested file.
- Headless Chrome: the mic part passes at 1366 x 768 and 1093 x 614, the tap part at 1366 x 768 (`w8l3_words_play.py`).
