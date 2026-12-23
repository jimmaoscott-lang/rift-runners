# S-381: Seven more endings, seven rule cards and the ending Sound check

Written and tested by Claude (Dec 23, 2026) on a scratch copy of the Studio. Base: Studio 0c465c4 with the Rune Hall code prompts before this one (S-381, S-382, S-386, S-387, S-388, in that order; S-383 to S-385 are audio only).

## What it adds
- **Endings** (`endingWords.ts`): -er, -est, -ly, -ful, -less, -ness and -ment, with double the letter, drop e and change y to i. The base tile plays the base word (happi plays "happy"); the ending tile plays the ending.
- **Mic** (`speech.ts`, `tapCheck.ts`): when only the base is heard, or a final t is dropped ("fasses" for fastest), the two-choice Sound check opens and no miss is counted. Both weak vowels are accepted in -est, -less, -ness and -ment.
- **Rule cards** (`level1.ts`): seven new ones, with Spanish tips (`ellSpanish.ts`, draft for the Spanish teacher review). A fourth lock color (`BattleHUD.tsx`).

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `BattleHUD.tsx.edits.txt` | src/components/BattleHUD.tsx, 1 block |
| `audio.ts.edits.txt` | src/lib/audio.ts, 1 block |
| `ellSpanish.ts.edits.txt` | src/data/ellSpanish.ts, 1 block |
| `endingWords.ts.edits.txt` | src/data/endingWords.ts, 3 blocks |
| `level1.ts.edits.txt` | src/data/level1.ts, 1 block |
| `speech.ts.edits.txt` | src/lib/speech.ts, 4 blocks |
| `tapCheck.ts.edits.txt` | src/lib/tapCheck.ts, 2 blocks |

Do not copy `S-381.patch` or `s381.test.mts`.

## Tests (scratch copy)
- Lint and build pass. The edit files of all five folders applied in order to 0c465c4 give exactly the tested files.
- `s381.test.mts` 13 of 13.
- Mic replay, 1,551 saved lines: 0 answers changed.
- Not tested: a real mic, audio by ear, a Chromebook.
