# Power Plan step 5 (December 9, 2026, Opus): fix D and pierce 3 in the real game, one World 1 to 3 retune

Session run by Mr. Scott. Studio b21e770, scratch copies only. Prewritten code: `studio-code/S-142/`. Prompt: S-142. Tools and raw results: `tools/power-plan/step5/`.

## Why
The Balance Lab's Worlds 4 to 8 numbers were tested with fix D (long-range damage matched to time in reach) on the built towers and Piercing Rail hitting 3 in a line. The real game still had the old damage and pierce 4. Built as it was, World 4 would make those towers change strength between worlds and its numbers would not hold (Locked plan, call 5).

## 1. What changes
The Lab's own cut (`buildPowerPlanDefenders(true)` at b21e770) touched 10 numbers on 4 towers: Archer level 3, Sharpshooter, Volley, Inferno Mortar, Storm Conduit, Overcharge Beam, Rail levels 2 and 3, Piercing Rail (also pierce 4 to 3) and Shatter Coil. Those values, rounded to 0.1, go into `DEFENDERS` in level1.ts, and the Power Plan stops cutting built towers. Table in `studio-code/S-142/README.md`.

## 2. Retune method
Same as fix round 4 (`tools/power-plan/round4/retune_cell.mts`): score today's game (b21e770) and the new game with the Lab robot (Mr. Scott mode, random plans plus top plans), score = random-plan wins + (good plan win + good plan Anchor) / 2, then bisect health from 0.45x to 1.25x until the new score is within 0.06 of today's. This time every cell ran on all four Lab seeds (101, 202, 303, 404) from the start, so no separate holdout pass. 64 cells, 4 at a time, about 80 minutes.

Results (`results/retune4.jsonl`):
- 63 of 64 cells within 0.06 of today's score (W2-L1 Hard and Expert, W3-L3 Expert and W3-L6 Expert sit at 0.057 to 0.059).
- W3-L1 Expert is a cliff: 0.195 scores 0.56, 0.196 scores 0.39 against a target of 0.48. Set to 0.196 (the harder side).
- W2-L3 Easy: the bisection's first step landed at 0.192 (a 28% cut) on a cell that is nearly maxed. Checked by hand: 0.245 scores 1.956 against 1.966. Set to 0.245.
- Shape on Expert: in several World 2 and 3 Expert cells the share of random plans that win goes up a little (W3-L6 7 to 15%, W3-L5 4 to 11%) while the good plan's Anchor goes down. That is the intended effect of D: the long-range carry plan is less dominant, more plans can win, and the top plan has less spare.

## 3. New health
| Level | Before (easy, normal, hard, expert) | After |
|---|---|---|
| W1-L1 | 0.507, 1, 0.773, 1.05 | 0.507, 0.966, 0.773, 1.05 |
| W1-L2 | 0.6, 0.804, 0.67, 0.9 | 0.6, 0.804, 0.67, 0.9 |
| W1-L3 | 0.363, 0.686, 0.55, 0.696 | 0.363, 0.686, 0.55, 0.696 |
| W1-L4 | 0.399, 0.647, 0.615, 0.611 | 0.399, 0.625, 0.615, 0.569 |
| W1-L5 | 0.435, 0.639, 0.447, 0.483 | 0.435, 0.596, 0.417, 0.483 |
| W2-L1 | 0.363, 0.477, 0.389, 0.492 | 0.363, 0.477, 0.357, 0.459 |
| W2-L2 | 0.2, 0.327, 0.337, 0.44 | 0.2, 0.282, 0.303, 0.41 |
| W2-L3 | 0.265, 0.414, 0.374, 0.445 | 0.245, 0.414, 0.371, 0.407 |
| W2-L4 | 0.182, 0.353, 0.228, 0.283 | 0.157, 0.305, 0.197, 0.213 |
| W2-L5 | 0.208, 0.406, 0.24, 0.283 | 0.18, 0.323, 0.211, 0.22 |
| W3-L1 | 0.13, 0.289, 0.177, 0.262 | 0.13, 0.255, 0.153, 0.196 |
| W3-L2 | 0.118, 0.289, 0.184, 0.21 | 0.118, 0.269, 0.172, 0.193 |
| W3-L3 | 0.2, 0.373, 0.225, 0.302 | 0.2, 0.322, 0.194, 0.219 |
| W3-L4 | 0.166, 0.319, 0.24, 0.24 | 0.166, 0.275, 0.207, 0.213 |
| W3-L5 | 0.224, 0.356, 0.21, 0.276 | 0.224, 0.317, 0.186, 0.228 |
| W3-L6 | 0.177, 0.34, 0.247, 0.276 | 0.177, 0.329, 0.213, 0.228 |

## 4. Checks
- Lint and build pass; edits files rebuild the tested files byte for byte.
- Power Plan: built towers equal the game's numbers (`diffD.mts` empty after the patch). Spot checks on 8 seeds: no rule 3 call flips on the two closest cells (W4-L5 Hard, W5-L1 Hard). Hashes change from rounding (new: W6-L1 Hard control 0.287 b9fed53516430346, W5-L2 Hard control 0.378 302d3df5a4630a0c).
- Level 1 play-through 45 of 46 at both sizes, same as unchanged b21e770 in this run (Golem total check depends on the Golem doing work).
- Not checked: game feel, audio, real mic. Mr. Scott's Expert play is the final word (Power Plan rule 7).
