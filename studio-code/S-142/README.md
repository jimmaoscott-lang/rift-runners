# S-142: Power Plan step 5 (long-range damage fix D and Piercing Rail hits 3 in the real game, World 1 to 3 health retuned once)

Tested on Studio b21e770. Report: `docs/balance-sweeps/2026-12-09-step5-retune.md`. Tools and raw results: `tools/power-plan/step5/`.

## What it does, in plain words
1. **Long-range towers hit a little softer (fix D, approved by Mr. Scott Dec 5).** A tower that reaches farther than 8.6 spends more time with creatures in range, so its damage per shot comes down to match. These are exactly the numbers the Balance Lab has used for Worlds 4 to 8 since Dec 5; now the real game has them too, so no tower changes strength between World 3 and World 4.
2. **Piercing Rail hits up to 3 creatures in a line (was 4).** Its card text says 3.
3. **One health retune for all 16 levels of Worlds 1 to 3**, so each level and difficulty plays about as hard as it does today, judged by the Lab robot on 4 seeds.
4. **The Power Plan stops cutting built towers itself** (they now carry D in the game data). Without this, the Lab would count D twice.

## Tower numbers (damage per shot; range, speed and price unchanged)
| Tower | Before | After |
|---|---|---|
| Archer Tower level 3 (range 8.8) | 15 | 14.5 |
| Sharpshooter Tower (Archer A, range 11.8) | 32 | 20.8 |
| Volley Tower (Archer B, range 9.2) | 11 | 10 |
| Inferno Mortar (Ember A, range 10.8) | 50 | 36.5 |
| Storm Conduit (Tesla A, range 8.8) | 31 | 30 |
| Overcharge Beam (Tesla B, range 9.2) | 25 | 22.7 |
| Rail Turret level 2 (range 9.6) | 28.9 | 24.7 |
| Rail Turret level 3 (range 10.6) | 39.9 | 29.9 |
| Piercing Rail (Rail A, range 11.8) | 52.7, pierce 4 | 34.3, pierce 3 |
| Shatter Coil (Rail B, range 11) | 69.7 | 49.7 |

Rounded to 0.1 from the Lab's own formula. The Power Plan's copies differ from the Lab's old unrounded values by at most 0.17%.

## Files
| File here | Goes to | Edits |
|---|---|---|
| `level1.ts.edits.txt` | `src/data/level1.ts` | 19: tower numbers above, the Piercing Rail card text, 14 balance lines |
| `plannedLevels.ts.edits.txt` | `src/balance/planned/plannedLevels.ts` | 1: buildPowerPlanDefenders copies built towers as they are |
| `healths.json` | (reference) | the new health table |

## New health (easy, normal, hard, expert)
| Level | Before | After |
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

W1-L2 and W1-L3 do not change. Expert drops most in Worlds 2 and 3 (7 to 27%), where the Sharpshooter, Inferno Mortar and Rails carried the most.

## Tested
- Lint and build pass on b21e770 with both edits files. Each edits file rebuilds the tested file byte for byte.
- After the edits, the Power Plan's built towers equal the game's DEFENDERS exactly (`tools/power-plan/step5/diffD.mts` prints nothing).
- Power Plan spot checks (8 seeds): W6-L1 Hard control unchanged in every headline number; W5-L2 Hard, W4-L1 Expert, W4-L5 Hard and W5-L1 Hard move only within seed noise; no rule 3 call flips (W5-L1 Hard without Rail 85 against control 98; W4-L5 Hard without Rail 98 against 95). Lab result hashes change because of rounding: W6-L1 Hard control at 0.287 gives b9fed53516430346, W5-L2 Hard control at 0.378 gives 302d3df5a4630a0c.
- Level 1 play-through (`tools/studio-tests/s90_92_report.py`) at 1366 x 768 and 1093 x 614: 45 of 46. The one miss (Golem total in the defender bar) fails the same way on unchanged b21e770 in this run; the Golem did no work that game.
- Not checked headless: how it feels, audio, a real mic. Mr. Scott plays one Expert level per world after the sync.
