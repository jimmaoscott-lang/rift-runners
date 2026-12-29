# S-522: story cards

Written and tested by Claude (Dec 29, 2026) on a scratch copy of the Studio. Base: Studio 95635ad.

## What it adds
- `StoryCard.tsx`, `storyCard.ts`, `stories.ts`: a story told in parts that come in order, 2 to 4 words between two parts. A part is read once and then has one question about what it means. The place is kept on the device.
- `RuneForgePanel.tsx`: a level that has a story gets story cards. No level has one until S-523.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `StoryCard.tsx` | New file: copy it whole to src/components/StoryCard.tsx |
| `storyCard.ts` | New file: copy it whole to src/lib/storyCard.ts |
| `stories.ts` | New file: copy it whole to src/data/stories.ts |
| `RuneForgePanel.tsx.edits.txt` | src/components/RuneForgePanel.tsx, 13 blocks |

Do not copy `S-522.patch`.

## Tests (scratch copy)
- Lint and build pass. The edit files give exactly the tested files.
- `s522_524.test.mts` (in S-524) after S-524: 11 of 11.
- Headless Chrome after S-524, `w8l5_words_play.py`: every part passes at 1366 x 768 and 1093 x 614. With the largest text and Spanish on, the main button stays on the screen at 1093 x 614; at 1093 x 500 it is 22 pixels under the edge while a long part is being read (the Forge scrolls).
- Blackout Hollow keeps its passage cards.
