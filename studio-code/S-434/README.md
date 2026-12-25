# S-434: Keeper Throne words, locks and scenes

Written and tested by Claude (Dec 25, 2026) on a scratch copy of the Studio. Base: Studio 28b7d43.

## What it adds
- World 7 Level 5 (the World 7 boss level): 64 real words, 12 made-up words, four locks (-ed, -ly, re-, -tion with -sion), one from each older World 7 level.
- Every word entry (tiles, choices, rule card) is the one already built on Vault Gate, Rune Hall, Gilded Crypt or Shifting Sands, so there are no new cards and no new mic rules. The mic rules are kept by word, so they work here with no change.
- Scene captions with Spanish, and the boss level mark on the title page.
- The map, tower ground, towers and waves are Shifting Sands' until S-437 and S-438.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `TitleScreen.tsx.edits.txt` | src/components/TitleScreen.tsx, 1 block |
| `buildGround.ts.edits.txt` | src/data/buildGround.ts, 1 block |
| `ellSpanish.ts.edits.txt` | src/data/ellSpanish.ts, 1 block |
| `level1.ts.edits.txt` | src/data/level1.ts, 6 blocks |
| `sprites.ts.edits.txt` | src/game/sprites.ts, 1 block |

Do not copy `S-434.patch`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files.
- `s434_435.test.mts` (in S-435): 8 of 8.
- Headless Chrome, `w7l5_words_play.py`: 15 words missed on purpose, their cards and tiles, the mic with a stand-in for the speech worker, one Battle Order: all pass at 1366 x 768 and 1093 x 614.
- Not tested: a real mic, audio by ear, a Chromebook.
