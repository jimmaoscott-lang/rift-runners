# S-406: World 6 mic rule, second pass. A doubtful sound opens the Sound check

Written and tested by Claude (Dec 24, 2026) on a scratch copy of the Studio. Base: Studio dfa11ff. S-404 still fits before or after it (both orders give the same file).

## What it adds
- `speech.ts`: a new function, `clearSoundDoubt`, used by the two World 6 checks (two-part words and long words) on a word that passed. It reads the checker's first guess for every sound. A doubt is a consonant after the first sound whose first guess is another consonant (98 or more) while the word's own sound scored under 90 and under 80 in the guesses, or a vowel whose first guess is a vowel that is not near it (85 or more).
- A doubt is never a miss. The word still scores as a pass, with a `doubt` mark on its diagnostic. In the Forge the mark opens the Sound check with the word's own three choices. A right tap pays as a spoken read. A wrong tap is a normal miss.
- Left alone, as in S-390: the first sound, the sound next door, t and d, s and z, j and ch, l and w, sh and ch, weak vowels after the first beat, every uh and er, vowels with r, and with the Spanish voice fit the pairs Spanish does not keep apart.
- Prefix words (Gilded Crypt) get no doubt mark until S-404's robot voice test.
- `tapCheck.ts`: the new reason name `unsure`, and one comment.
- Pass and miss do not change for any saved reply. The mic test page, Rift Scan, Rift Seal and Voice Check read only pass or miss, so they do not change.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `speech.ts.edits.txt` | src/lib/speech.ts, 11 blocks |
| `tapCheck.ts.edits.txt` | src/lib/tapCheck.ts, 2 blocks |

Do not copy `S-406.patch` or `s406.test.mts`.

## Tests (scratch copy)
- Lint and build pass. The edits applied in order give exactly the tested file (`tools/studio-tests/w6-mic/s406_patch.py`).
- `s406.test.mts` 9 of 9, on saved checker replies. Half of the Dec 24 words (picked by a hash of the word) were held back and never used to set the limits.
  - Tuning words: wrong readings that plainly pass fall from 29 of 64 to 14. 11 of 328 right readings get a Sound check.
  - Held-back words: 11 of 28 fall to 6. 8 of 201 right readings get a Sound check. No word is checked in 3 or more of 5 voices.
  - All 92 wrong readings: 40 plainly pass today, 20 after.
- Mr. Scott's real voice, 62 tries (Dec 24): 0 Sound checks. His 1,551 older lines: 0 changed. Worlds 1 to 5: no doubt mark.
- World 7 ending words: 0 of 135 right readings checked. World 6 made-up words: 5 of 41 right readings checked, 8 of 21 passing wrong readings checked (robot voices read made-up words poorly).
- Browser (`tools/studio-tests/w6-mic/s406_e2e.py`, fake mic, saved replies): 42 of 42 at 1366 x 768, 1093 x 614 and 1093 x 500.
- Not tested: a real student voice, a Chromebook, audio by ear.
