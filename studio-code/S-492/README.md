# S-492: autonomy on the mic, late sentences, and cards that cover a word

Written and tested by Claude (Dec 27, 2026) on a scratch copy of the Studio. Base: Studio a655d2b. It fits with S-491 in or not.

## What it adds
- autonomy passes on the mic when its first sound is said lightly (uh-TON-uh-mee). No other word's rule changes.
- The recorded sentence is fetched while the student reads, and it can never play over the next word.
- A battle order or a scout report waits for the word on screen to be forged, at most 12 seconds. It can never open over an open mic.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `speech.ts.edits.txt` | src/lib/speech.ts, 1 block |
| `PhraseCard.tsx.edits.txt` | src/components/PhraseCard.tsx, 2 blocks |
| `RuneForgePanel.tsx.edits.txt` | src/components/RuneForgePanel.tsx, 2 blocks |

Do not copy `S-492.patch`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files, with and without S-491.
- Live checker, robot voices: uh-TON-uh-mee 0 of 3 before, 3 of 3 after. economy, automatic and two other wrong readings: still refused, 12 of 12.
- 32,046 older scored readings: 0 different.
- `s492_play.py`: see Test 222.
