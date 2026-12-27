# S-479: Sentence cards

Written and tested by Claude (Dec 27, 2026) on a scratch copy of the Studio. Base: Studio 7ba812d with S-478.

## What it adds
- A phrase card whose entry has a mark is a sentence card: the whole sentence with its capital letter and marks, and the line for its own mark in place of the phrase line, with a Spanish note.
- The mic checks the words and never the marks. After a right read on the mic the recorded sentence plays once, and one tap goes on. With no recorded clip the card is done at once.
- The phrase cards of Rift Edge and Null Field do not change.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `PhraseCard.tsx.edits.txt` | src/components/PhraseCard.tsx, 16 blocks |
| `RuneForgePanel.tsx.edits.txt` | src/components/RuneForgePanel.tsx, 3 blocks |
| `phraseCard.ts.edits.txt` | src/lib/phraseCard.ts, 1 block |
| `phrases.ts.edits.txt` | src/data/phrases.ts, 1 block |

Do not copy `S-479.patch`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files.
- `s478_480.test.mts` (in S-480): 13 of 13.
- Headless Chrome, `tools/studio-tests/w8l3/w8l3_words_play.py`: tap 16 of 16, mic 13 of 13 at 1366 x 768 and 1093 x 614. Every kind of card fits at the largest text with the Spanish notes on.
- Sentences on robot voices: right readings 60 of 64 pass, wrong readings 64 of 64 caught.
