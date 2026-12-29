# S-524: Heart of the Rift battle orders, the last Rift Seal, and a Seal screen that keeps its buttons in sight

Written and tested by Claude (Dec 29, 2026) on a scratch copy of the Studio. Base: Studio 95635ad with S-523.

## What it adds
- 48 battle orders, 12 for each lock. The last Rift Seal, "The Last Rift": 61, 107 and 149 words with 3, 4 and 5 questions.
- `RiftSealScreen.tsx`, for every Seal: the text scrolls in its own box, the title and the buttons stay on the screen, "More below" shows while there is more, and the sentence to read comes into view.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `RiftSealScreen.tsx.edits.txt` | src/components/RiftSealScreen.tsx, 3 blocks |
| `battleOrders.ts.edits.txt` | src/data/battleOrders.ts, 2 blocks |
| `riftSeal.ts.edits.txt` | src/data/riftSeal.ts, 2 blocks |

Do not copy `S-524.patch` or `s522_524.test.mts`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files.
- `s522_524.test.mts`: 11 of 11. Run it from the Studio root with BASE and DOC set.
- `seal_aloud.py`: before this, the first 4 of 12 sentences (long, 1366 x 768) and the first 2 of 8 (normal, 1093 x 614) were off the screen while reading aloud. After it, every sentence and the Next button show at 1366 x 768, 1093 x 614 and 1093 x 500, on the World 3, 7 and 8 Seals.
