# S-208: The Leviathan Deep, Expert health 0.20

Written and tested by Claude (December 13, 2026) on a scratch copy of the Studio at 46316dc. Nothing was pushed to the Studio.

## What it changes
`src/data/level1.ts`, the `W4_LEVEL5.balance` line: Expert 0.115 becomes 0.2 (Mr. Scott's decision, Dec 13: he won at the dial's 174%, the same as 0.20, with the Anchor at 9 of 20). Easy 0.06, Normal 0.07 and Hard 0.095 stay.

## Files
| File | What to do |
|---|---|
| `level1.ts.edits.txt` | 1 edit: the `W4_LEVEL5.balance` line, with one comment line above it |
| `S-208.patch` | reference diff |

## Tests (scratch copy, all four prompts applied)
- Lint and build pass. The edit chain S-208 to S-211 applied to a clean 46316dc gives exactly the tested files.
- Lab at Expert 0.20 (8 seeds), after S-209 and S-210: winning plans 2%, best robot plan 23% wins. Mr. Scott's own plan (S-210): 5 of 8 wins, Anchor 4.6 of 20 on average. His real play: won, Anchor 9.
