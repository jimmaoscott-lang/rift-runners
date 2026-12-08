# S-139: Fix round 4 numbers (Rail hits 15% less hard, kill crystal cap, one health retune for Worlds 1 to 3)

Tested on Studio 897dc1a. Full report: `docs/balance-sweeps/2026-12-08-fix-round-4.md`. Tools and raw results: `tools/power-plan/round4/`.

## What it does, in plain words
1. **Rail hits 15% less hard.** Every Rail damage number is multiplied by 0.85 (23, 34, 47, 62, 82 become 19.6, 28.9, 39.9, 52.7, 69.7). Range, speed and the rest stay the same. This reaches the real game and the Balance Lab's Power Plan.
2. **Kill crystal cap (Mr. Scott, Dec 4 and Dec 8).** Kills pay at most 40 crystals a wave in Worlds 1 to 3. Once a wave's kills have paid the cap, kills pay nothing more until the next wave starts. The cap grows 15% a world after World 3 (46, 53, 61, 70, 80), so Worlds 4 to 8 get theirs with no new code. The floating "+N" only shows when a kill actually paid.
3. **Numbers for the kill gauge.** The battle snapshot now carries `waveKillCrystals` (paid so far this wave) and `waveKillCap` (the cap). S-140 builds the gauge that shows them. Nothing new shows on screen from S-139 alone.
4. **One health retune for all 16 levels of Worlds 1 to 3** (all four difficulties), so each cell plays about as hard as it did before the Rail cut and the cap, judged by the Lab's own robot. W3-L5 and W3-L6 get their own balance (they used to share W3-L3's).

## Files
| File here | Goes to | Edits |
|---|---|---|
| `level1.ts.edits.txt` | `src/data/level1.ts` | 18: Rail damage (2) and 16 balance lines |
| `sim.ts.edits.txt` | `src/balance/sim.ts` | 3: `WAVE_KILL_CAP` and `waveKillCapForWorld`, the cap outside Power Plan rules, the kill pay line |
| `CanvasBattleEngine.ts.edits.txt` | `src/game/CanvasBattleEngine.ts` | 7: import, counter, wave reset, capped kill pay, floating text, two snapshot fields |
| `App.tsx.edits.txt` | `src/App.tsx` | 1: the starting snapshot gets the two new fields |

## New health (easy, normal, hard, expert)
| Level | Before | After |
|---|---|---|
| W1-L1 | 0.70, 1.0, 0.80, 1.05 | 0.507, 1.00, 0.773, 1.05 |
| W1-L2 | 0.60, 0.87, 0.63, 0.90 | 0.60, 0.804, 0.67, 0.90 |
| W1-L3 | 0.50, 0.81, 0.59, 0.72 | 0.363, 0.686, 0.55, 0.696 |
| W1-L4 | 0.55, 0.75, 0.66, 0.65 | 0.399, 0.647, 0.615, 0.611 |
| W1-L5 | 0.60, 0.74, 0.48, 0.56 | 0.435, 0.639, 0.447, 0.483 |
| W2-L1 | 0.50, 0.60, 0.45, 0.57 | 0.363, 0.477, 0.389, 0.492 |
| W2-L2 | 0.20, 0.45, 0.39, 0.53 | 0.20, 0.327, 0.337, 0.44 |
| W2-L3 | 0.45, 0.57, 0.45, 0.56 | 0.265, 0.414, 0.374, 0.445 |
| W2-L4 | 0.35, 0.51, 0.30, 0.39 | 0.182, 0.353, 0.228, 0.283 |
| W2-L5 | 0.40, 0.56, 0.33, 0.39 | 0.208, 0.406, 0.24, 0.283 |
| W3-L1 | 0.35, 0.44, 0.30, 0.40 | 0.13, 0.289, 0.177, 0.262 |
| W3-L2 | 0.20, 0.44, 0.28, 0.31 | 0.118, 0.289, 0.184, 0.21 |
| W3-L3 | 0.34, 0.49, 0.31, 0.38 | 0.20, 0.373, 0.225, 0.302 |
| W3-L4 | 0.32, 0.44, 0.33, 0.355 | 0.166, 0.319, 0.24, 0.24 |
| W3-L5 | (W3-L3's) | 0.224, 0.356, 0.21, 0.276 |
| W3-L6 | (W3-L3's) | 0.177, 0.34, 0.247, 0.276 |

Health drops most in Worlds 2 and 3 because that is where kills used to pay the most. The level is about as hard as before; the crystals now come from reading.

## Tested
- Lint and build pass on 897dc1a with all edits applied. Each edits file rebuilds the tested file byte for byte.
- `waveKillCapForWorld` gives 40 40 40 46 53 61 70 80 for Worlds 1 to 8.
- Level 1 play-through in headless Chrome (`tools/studio-tests/s90_92_report.py`, 1366 x 768): 46 of 46 checks pass.
- Money split at the new health (robot's top 5 plans, 8 seeds, reading accuracy 0.6 on Normal and 1.0 on Expert): reading pays 69 to 74% of crystals on W2-L2, W2-L4, W3-L1, W3-L4 and W3-L6 Normal, and 80% on W3-L4 Expert. Before, W2-L2 Normal was 51% and W3-L1 Normal 32%.
- A player who never reads loses every time on those levels (2 to 6 waves). Before, the robot with no reading won W2-L2 Normal 90% of the time.
- Difficulty match: each cell scored against today's game on Lab seeds 101 and 202, then checked on new seeds 303 and 404; the 12 cells that drifted were redone on all four seeds. W3-L5 Hard is the noisiest cell and may still run a little easy.

## What the Lab will show after this
- Real-level Lab hashes change (intended).
- The Power Plan gets the Rail cut. Worlds 4, 5 and 7 pass their Rail alarm at x0.85. Items left that are not about the Rail: W5-L2 Rocket, W8-L4 Nova, W7-L1 and W6-L2 newest tower, W4-L5 thin.
