# S-488: a short first sound in an l or r blend opens the Sound check

Written and tested by Claude (Dec 27, 2026) on a scratch copy of the Studio. Base: Studio 7ba812d. The Hydra Pools prompts (S-478 to S-487) do not touch `src/lib/speech.ts`, so S-488 fits before or after any of them.

## Why
Mr. Scott's Sheet data (Dec 26 night, every word read right): 39 of 826 words were refused, and bl words were the largest group (8). On the mic test page he read blast and blend 13 times right. Five were refused. In each, the whole word scored 85 to 95 and only the b was weak (44 to 68), with the checker's first guess for it another sound (p, l or g). At the same scores with a first guess of b, the word passed. His planned wrong reading "last" passed too (b 72). He had to stress the b to be sure of a pass.

## What it changes
- `speech.ts`, words that start with bl, cl, fl, gl, pl, sl, br, cr, dr, fr, gr, pr or tr. Today the word is a miss when the checker's first guess for the first sound is another sound and that sound scored under its limit (92 when the guess is the l or r, 95 for a near letter, 75 or 95 otherwise).
- New: that case is a doubt, never a miss, when all of these hold: the first sound scored 40 or more; the l or r scored 84 or more and was the checker's first guess for its place; the whole word scored 85 or more; the checker did not write the word without its first sound ("last" for blast) or without its l or r ("bast").
- A doubt is S-406's mark: the word passes with `doubt` on its diagnostic, and the Forge asks one Sound check with the word's own three choices (blast, last, fast). A right tap pays as a spoken read. A wrong tap is a normal miss.
- The mic test page, Rift Scan, Rift Seal and Voice Check read only pass or miss, so there these readings now pass.
- Nothing else changes: a first sound under 40, an l or r that is weak or heard as another sound, and every word that does not start with one of these blends score as before.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `speech.ts.edits.txt` | src/lib/speech.ts, 4 blocks |

Do not copy `S-488.patch` or `s488.test.mts`.

## Tests (scratch copy)
- Lint and build pass. The edits applied in order give exactly the tested file (`tools/studio-tests/w1w5-mic/s488_patch.py`, `tools/studio-tests/apply_edits_check.py`).
- `s488.test.mts` 7 of 7 on 15,246 saved checker replies (14,532 robot voice, 714 of Mr. Scott's marked tries), Spanish voice fit and grace on and off.
  - Words that do not start with an l or r blend (13,287 replies): outcome, note and Sound check mark the same.
  - Blend words (1,959 replies): the only change is a miss that becomes a pass with a Sound check.
  - Mr. Scott's right readings of blend words (60): refused 7 before, 3 after; 4 get the Sound check. Of his 5 refused readings of blast and blend on Dec 27, 4 are rescued. The fifth (b 44, l 79) is still a miss.
  - Robot voices, right readings (646): refused 166 before, 132 after.
  - Robot voices, wrong readings (1,242): none more passes plainly; 6 move from a miss to a Sound check.
  - A dropped first sound ("lap" for clap), 26 readings: 25 refused before, 24 after.
- Browser (`tools/studio-tests/w1w5-mic/s488_e2e.py`, fake mic, his saved replies): 60 of 60 lines pass at 1366 x 768, 1093 x 614 and 1093 x 500. A refused reading of blast and of blend now shows the Sound check; the right tap pays; a wrong tap is a miss; a clean reading forges at once.
- The limits (40, 84, 85) were set before the replay and not tuned on it.
- Not tested: a real student voice, a Chromebook, audio by ear, a battle with room noise.
- For later tests: after S-488, "older words on the mic" differs from Studio 7ba812d for blend words, by design. Compare against a copy with S-488 in.
