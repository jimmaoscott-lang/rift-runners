# S-212: The Leviathan Deep health (Normal 0.16, Hard 0.14, Expert 0.18); the Lab reads Expert at 95%

Written and tested by Claude (December 13, 2026) on a scratch copy of the Studio at 46316dc with S-208, S-209, S-210 and S-211 applied. Nothing was pushed to the Studio. Run it after S-211.

## What it changes
1. `src/data/level1.ts`, the `W4_LEVEL5.balance` line: Normal 0.07 to 0.16, Hard 0.095 to 0.14, Expert 0.2 (S-208) to 0.18. Easy stays 0.06. Mr. Scott approved these numbers on Dec 13 after the smart-plan trial and his dial plays.
2. `src/balance/labTypes.ts`: the Lab reads Expert at 95% (Mr. Scott's decision, Dec 13: an Expert player reads about 95% right on the first try). `TARGET_ACCURACY_BY_DIFF.expert` 1.0 to 0.95, and the top Lab column `LAB_ACCURACIES` 1.0 to 0.95, so every Expert cell keeps its place (index 3) and its seed. Robot version v3.1 to v3.2.

Not changed: the game's reading, speech, words, runes, locks, save data, every other level's health, the old "W1-L1" grade targets (an old Lab mode, measured at 100%). The sim's learning curve already holds 95% (it caps at 95%), so a 95% Expert reader stays at 95% all game.

## Files
| File | What to do |
|---|---|
| `level1.ts.edits.txt` | 1 edit: the `W4_LEVEL5.balance` line (two comment lines added) |
| `labTypes.ts.edits.txt` | 3 edits: robot version, the Lab columns, the Expert target |
| `S-212.patch` | reference diff |
| `s212.test.mts` | unit check: `NEW=<studio copy> node_modules/.bin/tsx s212.test.mts` |

## Tests (scratch copy)
- Lint and build pass. The chain S-208, S-209, S-210, S-211, S-212 applied to a clean 46316dc (with S-210's whole file) equals the tested files byte for byte.
- `s212.test.mts`: 9 of 9 (health, Lab targets and columns, Expert keeps index 3, robot v3.2, Mr. Scott's saved plan at Expert 0.18 with a 95% reader: 3 of 8, Anchor 3.0, the same as the trial table).
- Browser (`tools/studio-tests/w4l5/s212_play.py`), 1366 x 768 and 1093 x 614: 16 of 16. The level reads 0.06, 0.16, 0.14, 0.18; a Leviathan spawned in the real engine has 129 health on Normal and 288 on Expert (1,600 x difficulty x level health); no sideways scroll; console clean apart from the speech worker; the Balance Lab shows Robot v3.2.

## Lab numbers at the new health (8 seeds; Normal 60%, Hard 80%, Expert 95% reading)
Smart-plan trial plans (wins, average Anchor of 20):

| Plan | Normal 0.16 | Hard 0.14 | Expert 0.18 |
|---|---|---|---|
| Mr. Scott (saved plan) | 8/8, 20 | 8/8, 18 | 3/8, 3.0 |
| Helper 1 (Harpoons and Lasers) | 8/8, 20 | 7/8, 17.5 | 6/8, 10.3 |
| Helper 2 (Golem and Fog) | 8/8, 20 | 8/8, 17.8 | 2/8, 0.5 |
| Helper 3 (Frost and Mortars) | 8/8, 19.9 | 8/8, 19.8 | 7/8, 16.5 |
| Helper 4 (careless) | 8/8, 20 | 4/8, 10 | 0/8 |

Robot (`tools/difficulty/score.mts`, winning plans / random plans / best): Easy 0.06: 75 / 57 / 100,100. Normal 0.16: 54 / 20 / 100,99. Hard 0.14: 39 / 4 / 90,73. Expert 0.18: 3 / 0 / 45,20. The robot now only raises a floor alarm (Dec 13); these numbers are for the record.

The Lab ran about 0.02 harsher than the real engine for Mr. Scott's plan, so in the game his plan with a 95% reader should keep about half the Anchor at 0.18.

## Other levels
Every level's Expert Lab score moves a little (locked health does not). W4-L4 Expert 0.30: 36% to 34% winning plans, best plan 100/100 to 100/97. Saved golden plan sets read Expert at the Lab target, so their Expert lines will move after this sync; re-save them.
