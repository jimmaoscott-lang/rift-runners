# S-368: Ending tiles, five rule cards and the ending Sound check

Written and tested by Claude (Dec 22, 2026) on a scratch copy of the Studio. Base: Studio 8f84675.

## What it adds
- **`endingWords.ts`** (new): splits a World 7 word into base and ending, and knows how the ending sounds (/s/, /z/, /iz/, /t/, /d/, /id/, /ing/).
- **Tiles** (`audio.ts`, `RuneForgePanel.tsx`): the base tile plays the base word's own clip; the ending tile plays its sound in that word.
- **Mic** (`speech.ts`, `tapCheck.ts`): when only the base is heard, the two-choice Sound check opens (the word or its base) and no miss is counted.
- **Rule cards** (`level1.ts`): -s and -es, -ed, -ing, doubling, drop e, with Spanish tips (`ellSpanish.ts`, draft for the Spanish teacher review). Three lock colors (`BattleHUD.tsx`).

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `endingWords.ts` | src/data/endingWords.ts, new file, copy whole |
| `BattleHUD.tsx.edits.txt` | src/components/BattleHUD.tsx, 1 block |
| `RuneForgePanel.tsx.edits.txt` | src/components/RuneForgePanel.tsx, 3 blocks |
| `audio.ts.edits.txt` | src/lib/audio.ts, 6 blocks |
| `ellSpanish.ts.edits.txt` | src/data/ellSpanish.ts, 1 block |
| `level1.ts.edits.txt` | src/data/level1.ts, 1 block |
| `speech.ts.edits.txt` | src/lib/speech.ts, 8 blocks |
| `tapCheck.ts.edits.txt` | src/lib/tapCheck.ts, 3 blocks |

Do not copy `S-368.patch` or `s368.test.mts`.

## Tests (scratch copy)
- Lint and build pass. The edit files of all five folders applied in order to 8f84675 give exactly the tested files.
- `s368.test.mts` 10 of 10 (run it on S-368 alone: after S-369 its "unchanged levels" check reports Overlord Spire, which gains a next level).
- Mic replay, 1,551 saved lines: 0 answers changed.
- Not tested: a real mic, audio by ear, a Chromebook.
