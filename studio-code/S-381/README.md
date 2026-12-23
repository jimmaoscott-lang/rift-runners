# S-381: Seven more endings, seven rule cards and the ending Sound check

Written and tested by Claude (Dec 23, 2026) on a scratch copy of the Studio. Base: Studio 0c465c4 with the Rune Hall code prompts before this one (S-381, S-382, S-386, S-387, S-388, in that order; S-383 to S-385 are audio only).

## What it adds
- **Endings** (`endingWords.ts`): -er, -est, -ly, -ful, -less, -ness and -ment, with double the letter, drop e and change y to i. The base tile plays the base word (happi plays "happy"); the ending tile plays the ending.
- **Mic** (`speech.ts`, `tapCheck.ts`): when only the base is heard, the two-choice Sound check opens and no miss is counted. A soft or dropped last t in -est and -ment passes ("bigges" for biggest), because many people talk that way. Both weak vowels are accepted in -est, -less, -ness and -ment.
- **-er against -est** (corrected Dec 23): the checker writes "faster" even when the student said "fastest", so the game reads the checker's guesses for the last sound. An r vowel, or a plain "uh", is -er. A front vowel or an s there is -est: no pass, and the Sound check offers faster and fastest (the base when the word has no -est choice).
- **More slips stopped** (later on Dec 23, from real checker replies): "quick-lie" for quickly is a plain long i miss, whatever the long e scored (it reached 79). "Happy" for happier opens the Sound check with happy and happier. "Explore" for explorer needs the er vowel itself, since the base already ends in r. In the easier mic modes, a low score can no longer pass "big" for bigger.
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

Do not copy `S-381.patch`, `s381.test.mts` or `ending_replies.json`.

## Tests (scratch copy)
- Lint and build pass. The edit files of all five folders applied in order to 0c465c4 give exactly the tested files.
- `s381.test.mts` 20 of 20. It includes 453 real replies of the speech worker to robot voices and Leda clips (`ending_replies.json`). In all four mic modes: 47 readings of -est or -ly for an -er word, none pass; 127 "lie" readings of -ly, none pass; 85 base readings of an -er word, one passes (one voice's "explore" gets the same reply as explorer); 77 right -ly endings, all pass; 102 right -er endings, all pass but one British "explorer", which gets the Sound check. The earlier code fails four of these tests.
- Mic replay, 1,551 saved lines: 0 answers changed.
- Not tested: a real mic, audio by ear, a Chromebook.
