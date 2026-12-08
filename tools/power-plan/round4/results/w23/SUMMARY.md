# Fix round 4, Worlds 2 and 3 (real levels with the Rail), December 8, 2026, Opus

Studio 897dc1a, scratch copies only. `rail_stack.mts search` (Lab robot, Mr. Scott mode, seed 1, 5 word rolls) on every Rail level and difficulty at Rail x1.0, x0.9, x0.85 and x0.8, at each level's current health. Raw lines: `search.txt`; plan files are in the scratch folder only, except `w3l4_expert_plans_r1.0.json`.

One search per cell, so single numbers are noisy (W2-L4 Normal reads worse at x0.9 than at x0.85). Read the pattern, not one cell.

Columns: optimal plan win/Anchor, good (75th) plan win/Anchor, Rails in the top plan.

| Cell | x1.0 | x0.9 | x0.85 | x0.8 |
|---|---|---|---|---|
| W2-L2 Expert | 100/100, 100/89 | 100/97, 100/62 | 100/78, 20/9 | 100/93, 60/30 |
| W2-L3 Expert | 100/90, 100/71 | 100/76, 80/27 | 100/71, 100/62 | 100/70, 0/0 |
| W2-L4 Expert | 100/85, 100/58 | 100/80, 100/62 | 100/76, 0/0 | 100/41, 0/0 |
| W2-L5 Expert | 100/92, 100/58 | 40/10, 0/0 | 80/20, 0/0 | 20/6, 0/0 |
| W3-L1 Expert | 100/96, 100/61 | 100/82, 40/12 | 100/100, 80/25 | 100/86, 0/0 |
| W3-L2 Expert | 100/100, 100/63 | 100/94, 100/17 | 100/94, 0/0 | 100/100, 80/37 |
| W3-L3 Expert | 100/96, 100/83 | 100/76, 80/24 | 100/83, 60/20 | 100/80, 100/46 |
| W3-L4 Expert | 100/100, 100/62 | 100/98, 20/7 | 100/77, 60/31 | 100/84, 100/24 |
| W3-L5 Expert | 100/100, 100/95 | 100/91, 100/92 | 100/96, 60/33 | 100/100, 100/77 |
| W3-L6 Expert | 100/99, 100/99 | 100/94, 100/96 | 100/94, 100/73 | 100/96, 100/67 |

Full table with Normal and Hard: `search.txt` (Normal barely moves; Hard moves on W2-L3, W2-L4 and W2-L5).

Mistveil Gorge Expert, fixed plans replayed over 8 seeds (the robot's top 20, all three Piercing Rails, Rail 86% of damage): Anchor 84 to 89 at x1.0, 32 to 73 at x0.85, 1 to 47 at x0.8; best no-Rail plans lose at every factor.

## What this means

1. Normal barely moves, so students on Normal feel little change.
2. Expert (and Hard on W2-L3 to W2-L5) gets much harder even at x0.9: the best plan mostly still wins, but the typical good plan collapses. The health on these levels was tuned with the Rail as the main answer.
3. Any cut therefore needs a health retune on Worlds 2 and 3 Hard and Expert (Power Plan step 5). The cut should be small: x0.9 or x0.85. Final pick waits for the Worlds 4 to 8 helper results.
