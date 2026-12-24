# S-415: longer endings and roots: tiles, eight rule cards, mic rule

Written and tested by Claude (Dec 24, 2026) on a scratch copy of the Studio. Base: Studio 1e670fa (S-406 must be built).

## What it adds
- `partWords.ts`: the 76 Shifting Sands words with their endings, roots, base words and tile sounds.
- An ending (-tion, -sion, -ture, -able, -ible) is one tile and plays the ending. A root is one tile and plays the root. The rest is split into beats: in | spec | tion.
- Eight rule cards: three for endings, one that says what a root is, and four for the roots (two roots each). A root word shows the "what a root is" card first, then its own root card.
- The mic scores the ending and the rest of the word apart. A clear first part with no ending (inspect for inspection) opens the Sound check. Another ending (reader for readable) is a miss.
- Older words go down the same path as before.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `partWords.ts` | New file: copy it to src/data/partWords.ts |
| `BattleHUD.tsx.edits.txt` | src/components/BattleHUD.tsx, 1 block |
| `RuneForgePanel.tsx.edits.txt` | src/components/RuneForgePanel.tsx, 3 blocks |
| `audio.ts.edits.txt` | src/lib/audio.ts, 3 blocks |
| `ellSpanish.ts.edits.txt` | src/data/ellSpanish.ts, 1 block |
| `level1.ts.edits.txt` | src/data/level1.ts, 1 block |
| `speech.ts.edits.txt` | src/lib/speech.ts, 7 blocks |
| `tapCheck.ts.edits.txt` | src/lib/tapCheck.ts, 1 block |

Do not copy `S-415.patch` or `s415.test.mts`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files. They apply on Studio 1e670fa in every order with S-404, S-412 and S-414. S-413 must be built before S-416.
- `s415.test.mts`: 6 of 6. All 2,077 older words keep their tiles, sounds and speech keys.
- 7,792 saved checker answers from older words, three modes each: 0 different.
- Robot voices, 485 Shifting Sands answers: 176 of 180 right readings credited (8 of them by the Sound check); 6 of 290 wrong readings pass.
- Headless Chrome: `w7l4_words_play.py`, 31 of 31 at 1366 x 768 and 1093 x 614.
- Not tested: a real mic, audio by ear, a Chromebook.
