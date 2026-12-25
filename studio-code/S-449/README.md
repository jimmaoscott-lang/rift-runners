# S-449: Phrase cards

Written and tested by Claude (Dec 25, 2026) on a scratch copy of the Studio. Base: Studio 02faa1d with S-448.

## What it adds
- The phrase card: about 1 Forge card in 4 on Rift Edge is a phrase of 3 to 5 words. It counts as two reads and pays for two words.
- With the mic the student reads it aloud and a missed word turns amber. By tap the student reads it, hears three phrases and picks the match. No timer and no speed number. Every word can be tapped to hear it.
- 16 phrases, each with two wrong phrases that change one word (`phrases.ts`).
- No phrase comes when only two words are left before a wave, so the last-word warning always shows.
- Two teacher playtest buttons, behind the teacher lock.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `App.tsx.edits.txt` | src/App.tsx, 1 block |
| `CanvasBattleEngine.ts.edits.txt` | src/game/CanvasBattleEngine.ts, 1 block |
| `phraseCard.ts` | new file: copy it whole to src/lib/phraseCard.ts |
| `PhraseCard.tsx` | new file: copy it whole to src/components/PhraseCard.tsx |
| `phrases.ts` | new file: copy it whole to src/data/phrases.ts |
| `RuneForgePanel.tsx.edits.txt` | src/components/RuneForgePanel.tsx, 13 blocks |

Do not copy `S-449.patch` or `s447_449.test.mts`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files.
- `s447_449.test.mts`: 12 of 12 (env BASE is the Studio before S-447; WORLD=1 after S-453, CLIPS=1 after S-451).
- Headless Chrome, `w8l1_words_play.py`: cards 26 of 26, tap 11 of 11, mic 8 of 8, at 1366 x 768 and 1093 x 614 (the mic is played from saved answers).
- 128 robot phrase readings on the live speech checker: 56 of 64 right readings pass, 56 of 64 wrong ones are caught, each naming the wrong word. "last" and "lost" sound too close for the mic to split.
- Not tested: a real student voice, audio by ear, a Chromebook.
