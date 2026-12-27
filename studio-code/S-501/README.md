# S-501: passage cards

Written and tested by Claude (Dec 27, 2026) on a scratch copy of the Studio. Base: Studio 0f2983e with S-500.

## What it adds
- `PassageCard.tsx`, `passageCard.ts`, `passages.ts`: a passage of three sentences, read three times, 2 to 4 words between reads. By mic one sentence at a time; by tap one sentence comes back with a word missing.
- `phraseCard.ts`: the quiet rule can take another waiting time and start again at the next sentence. A phrase card still waits 4 seconds.
- `RuneForgePanel.tsx`: a level that has passages gets them in place of phrase cards. No level has any until S-502.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `PassageCard.tsx` | New file: copy it whole to src/components/PassageCard.tsx |
| `RuneForgePanel.tsx.edits.txt` | src/components/RuneForgePanel.tsx, 13 blocks |
| `passageCard.ts` | New file: copy it whole to src/lib/passageCard.ts |
| `passages.ts` | New file: copy it whole to src/data/passages.ts |
| `phraseCard.ts.edits.txt` | src/lib/phraseCard.ts, 2 blocks |

Do not copy `S-501.patch`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files.
- `w8l4_words_play.py` after S-502: tap 24 of 24, mic 21 of 21 at 1366 x 768 and 1093 x 614.
- Hydra Pools sentence cards still pass (tap 16 of 16, mic 12 of 12).
