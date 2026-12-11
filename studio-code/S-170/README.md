# S-170: The Mirror Shoals waves and draft health

Written and tested by Claude (December 11, 2026) on c5ed3b8 plus S-166, S-167 and S-169.

## What it adds
- The level's own 7 waves from the brief (`tools/power-plan/step8w4l2/waves_final.json`): both rifts from Wave 1 (Mr. Scott, Dec 11), the Mirror Crab and the Deep Lurker each meet the student alone first. Labels: intro, intro, normal, test, normal, spike, spike.
- Start crystals 580. Draft health: Easy 0.25, Normal 0.33, Hard 0.285, Expert 0.30. One wave set for every difficulty.

## Files
| File | Edits |
|---|---|
| `level1.ts.edits.txt` | 1 |
| `S-170.patch` | reference diff |

Test: `studio-code/S-169/s169_170.test.ts`.

## Lab check (real code, brief's sketched map as a stand-in, seeds 101 and 202)
| | Easy | Normal | Hard | Expert |
|---|---|---|---|---|
| Brief (mix, random wins) | 1.69, 72% | 1.45, 46% | 0.97, 12% | 0.69, 4% |
| Real code | 1.73, 73% | 1.39, 52% | 0.81, 9% | 0.49, 5% |

Random-plan wins match. The mix on Hard and Expert is lower because the real word list rolls differently (with the brief's word file the real code gives Hard 0.95 and Expert 0.58). Laser and creature numbers are identical to the brief's. Balance is draft until the real map is traced; stage 6 reruns it and stage 7 tunes it.
