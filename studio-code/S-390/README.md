# S-390: World 6 mic rule, a clearly wrong sound no longer passes

Written and tested by Claude (Dec 23, 2026) on a scratch copy of the Studio. Base: Studio 0c465c4 plus S-381. The six edits also fit 0c465c4 alone, and S-382, S-386, S-387 and S-388 still fit after them.

## What it adds
- `speech.ts`: a new function, `clearSoundSwap`, used by the two World 6 checks (two-part words and long words). The old checks average the scores in each part of a word, so one wrong sound hardly moved the result. The new step reads the checker's first guess for every sound. A sound that is clearly another sound makes the word a miss.
- Left alone on purpose: weak vowels after the first beat, t and d, s and z, j and ch, l and w, short e and short i, a p, t or k right after s, clipped first sounds and soft last sounds. With the Spanish voice fit on, the sounds Spanish does not keep apart are left alone too.
- A swapped consonant is named as a consonant miss, so it does not count toward Voice Check.
- World 7 words built on a World 6 base (expanding) use the same step for the base.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `speech.ts.edits.txt` | src/lib/speech.ts, 6 blocks |

Do not copy `S-390.patch` or `s390.test.mts`.

## Tests (scratch copy)
- Lint and build pass. The edits applied in order give exactly the tested file.
- `s390.test.mts` 7 of 7, on saved checker replies (`tools/robot-voice-test/2026-12-23` and `2026-12-23-world6`). World 6 real words: wrong readings that pass fall from 39 of 40 to 11; right readings credited go from 169 to 163 of 171. Easier mic and voice fit: 39 to 18.
- Worlds 1 to 5: 0 answers changed. Mr. Scott's saved mic tries, 1,551 lines: 0 changed. Rune Hall: 106 right and 3 wrong, as before. `s381.test.mts` 20 of 20.
- Not tested: a real voice, a Chromebook, and a set of new words after the last adjustment (see Test 169).
