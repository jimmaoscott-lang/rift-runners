# S-478: Hydra Pools word parts: new words and lock names

Written and tested by Claude (Dec 27, 2026) on a scratch copy of the Studio. Base: Studio 7ba812d.

## What it adds
- 44 more words in the two word tables (the prefix words of Rift Edge and the Greek words of Null Field), so their tiles, rule cards and mic rule are the ones already built.
- A level can give its own name to a lock that holds two older locks (con-, in-).
- Nothing shows until S-480 adds the level.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `BattleHUD.tsx.edits.txt` | src/components/BattleHUD.tsx, 1 block |
| `TitleScreen.tsx.edits.txt` | src/components/TitleScreen.tsx, 1 block |
| `greekWords.ts.edits.txt` | src/data/greekWords.ts, 2 blocks |
| `latinWords.ts.edits.txt` | src/data/latinWords.ts, 2 blocks |
| `level1.ts.edits.txt` | src/data/level1.ts, 1 block |
| `metrics.ts.edits.txt` | src/lib/metrics.ts, 1 block |
| `tapCheck.ts.edits.txt` | src/lib/tapCheck.ts, 1 block |

Do not copy `S-478.patch`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files.
- `s478_480.test.mts` (in S-480, run after S-480): 13 of 13.
- 31,434 saved mic readings of older words, old code against new: 0 different.
- 1,272 robot readings of the 32 new words. Without the one voice that misreads sound tags: 182 of 217 right readings pass, 30 open the Sound check, 5 miss. First part left off: 0 pass.
- Not tested: a real student voice, audio by ear, a Chromebook.
