# S-447: Latin prefix words: tiles, rule cards and the mic

Written and tested by Claude (Dec 25, 2026) on a scratch copy of the Studio. Base: Studio 02faa1d.

## What it adds
- Words with a Latin prefix split into the prefix and the rest (con | nect, sub | ma | rine). inter- is one tile.
- Six rule cards with Spanish notes: con- and com-; in- and im- (in); in- and im- (not); n turns to m; ex- and sub-; inter- and trans-.
- A mic rule for these words. It checks the prefix and the base. The base read with no prefix (port for import) opens the Sound check. The wrong prefix (export for import) is a miss.
- Nothing shows until S-448 adds the words.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `audio.ts.edits.txt` | src/lib/audio.ts, 3 blocks |
| `BattleHUD.tsx.edits.txt` | src/components/BattleHUD.tsx, 1 block |
| `ellSpanish.ts.edits.txt` | src/data/ellSpanish.ts, 1 block |
| `latinWords.ts` | new file: copy it whole to src/data/latinWords.ts |
| `level1.ts.edits.txt` | src/data/level1.ts, 1 block |
| `RuneForgePanel.tsx.edits.txt` | src/components/RuneForgePanel.tsx, 3 blocks |
| `speech.ts.edits.txt` | src/lib/speech.ts, 9 blocks |
| `tapCheck.ts.edits.txt` | src/lib/tapCheck.ts, 1 block |

Do not copy `S-447.patch`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files.
- `s447_449.test.mts` (in S-449, run after S-449): 12 of 12.
- 12,483 saved mic readings of older words, three mic settings each, old code against new: 0 different.
- 2,568 robot readings of the 64 words. Right readings: 511 pass, 32 open the Sound check, 7 miss, of 550. Plain human-like readings only: 244, 9 and 3, of 256. Wrong readings that forge: 252 of 1,475, mostly a soft last sound dropped. Prefix left off: 1 of 233 forges.
- Not tested: a real student voice, audio by ear, a Chromebook.
