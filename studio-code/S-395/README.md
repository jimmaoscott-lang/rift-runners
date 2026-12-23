# S-395: prefix tiles, five rule cards, lock colours

Written and tested by Claude (Dec 23, 2026) on a scratch copy of the Studio. Base: Studio ea4c66b.

## What it adds
- `prefixWords.ts`: a new file. One row per word with a prefix: its prefix, its base and the sound of every tile.
- The prefix is always the first tile and plays the prefix. A one-beat base plays the base word; a longer base is split into its beats.
- Five rule cards: what a prefix is (shown once), un-, re-, pre-, dis- with mis-. Spanish notes.
- The mic checks these words part by part, so a base alone (lock for unlock) is not a pass.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `BattleHUD.tsx.edits.txt` | src/components/BattleHUD.tsx, 1 block |
| `RuneForgePanel.tsx.edits.txt` | src/components/RuneForgePanel.tsx, 3 blocks |
| `audio.ts.edits.txt` | src/lib/audio.ts, 3 blocks |
| `ellSpanish.ts.edits.txt` | src/data/ellSpanish.ts, 1 block |
| `level1.ts.edits.txt` | src/data/level1.ts, 1 block |
| `prefixWords.ts` | new file: copy whole to src/data/prefixWords.ts |
| `speech.ts.edits.txt` | src/lib/speech.ts, 6 blocks |

Do not copy `S-395.patch` or `s395.test.mts`.

## Tests (scratch copy)
- Lint and build pass. The edit files of all six folders applied in order to ea4c66b give exactly the tested files.
- `s395.test.mts`: 5 of 5. 2,001 older words keep their tiles and cards.
- Mic replay: 1,551 saved lines give the same answer as before.
- Not tested: a real mic, audio by ear, a Chromebook.
