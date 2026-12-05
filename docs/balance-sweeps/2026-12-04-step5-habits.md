# Robot fix plan step 5: better robot habits (scratch test, December 4, 2026)

Claude (Opus) tested each habit on a scratch copy of Studio 1326f08 (robot v2.4). The Studio repo was only read. Tools: `tools/studio-tests/step5_patch.py` (every habit behind a switch), `step5.ts` (one Lab cell per line, Lab main settings, target reader), `s5run.sh`, `repatch.sh`. Raw output: `docs/balance-sweeps/step5-raw/`.

Columns in the raw files: any = random plans win (each plan on its own word roll), railPl = share of random plans with a Rail Turret, noRailWin = wins among random plans with no Rail (count), best = best plan wins/Anchor over 5 rolls, good = 75th percentile plan, left = average crystals left at the end of a random plan, noRailBest = best plan without a Rail over 5 rolls.

## Habit by habit (20 cells: W1-L5, W2-L3, W3-L1, W3-L2, W3-L3)

| Habit | Idea | Result | Kept? |
|---|---|---|---|
| Counters from the damage code (armor answer at 60%) | 21, 22 | First non-Rail random plans on W3-L2 and W3-L3 (8 to 25 of 200); W2-L3 still all Rail | Yes, with the 50% line below |
| Armor answered at 50% damage | 21 | W2-L3 gets 4 to 17 non-Rail plans; best without Rail wins W2-L3 Normal and Hard | Yes |
| Softer pick among good counters (45% line, weight by score) | 21 | More non-Rail plans on W2-L3 and W3-L2 (up to 39); small moves elsewhere | Yes |
| Finish one tower before the next | 18 | Random plans clearly weaker (W1-L5 Easy 83 to 58, W3-L3 Easy 70 to 41); best plans weaker too | No |
| Slows just ahead of the damage | 19 | No steady gain; up on some cells, down on others | No |
| Kill zone first | 20 | Random plans win up 3 to 10 points on most cells (W3-L1 Normal 26 to 37, W3-L2 Expert 3 to 8) | Yes |
| Search flips specialties and targeting | 23, 24 | Random plans unchanged (search only); best plans found without Rails on three Easy cells | Yes |
| Spend leftovers (3 reserve towers, built once every tower is maxed) | found Dec 4 | Unspent crystals cut about in half; random plans win up on most cells | Yes |
| Search starts from the 16 test plans | 33 | Best without Rail now found where the random plans had none (W3-L1 Normal 0 to 100 wins) | Yes |
| Best plan of each style (best without Rail row) | 34 | Shows the best no-Rail plan for every Rail level | Yes |
| About 100 placement spots | 31 | W3-L2 and W3-L3 only (free placement): no steady gain (W3-L2 Easy best 100 to 80 wins; W3-L3 Normal best Anchor 79 to 100) | No, stays at 50 |

## Full run: today's robot (v2.4) against the new robot (all kept habits), Lab seeds 101 and 202

| Cell | Target | Today 101 / 202 | New 101 / 202 | Rail in random plans today / new | Best plan today / new (W/A) | Best without Rail new | Unspent today / new |
|---|---|---|---|---|---|---|---|
| W1-L1 easy | 95 | 95 / 96 | 94 / 97 | 0 / 0 | 100/100 / 100/100 | - | 1145 / 431 |
| W1-L1 normal | 65 | 56 / 59 | 62 / 63 | 0 / 0 | 100/100 / 100/100 | - | 87 / 58 |
| W1-L1 hard | 50 | 39 / 46 | 50 / 42 | 0 / 0 | 100/100 / 100/100 | - | 69 / 55 |
| W1-L1 expert | 27 | 31 / 28 | 28 / 33 | 0 / 0 | 100/100 / 100/100 | - | 49 / 39 |
| W1-L2 easy | 95 | 96 / 96 | 93 / 96 | 0 / 0 | 100/100 / 100/100 | - | 1198 / 507 |
| W1-L2 normal | 65 | 66 / 62 | 73 / 71 | 0 / 0 | 100/99 / 100/100 | - | 82 / 67 |
| W1-L2 hard | 50 | 50 / 47 | 63 / 64 | 0 / 0 | 100/100 / 100/100 | - | 67 / 64 |
| W1-L2 expert | 27 | 28 / 27 | 56 / 53 | 0 / 0 | 100/100 / 100/100 | - | 51 / 54 |
| W1-L3 easy | 94 | 92 / 96 | 85 / 90 | 0 / 0 | 100/100 / 100/100 | - | 1547 / 658 |
| W1-L3 normal | 64 | 66 / 63 | 44 / 48 | 0 / 0 | 100/73 / 100/99 | - | 108 / 58 |
| W1-L3 hard | 49 | 49 / 48 | 35 / 33 | 0 / 0 | 100/96 / 100/98 | - | 79 / 57 |
| W1-L3 expert | 27 | 28 / 24 | 16 / 14 | 0 / 0 | 100/90 / 100/100 | - | 56 / 44 |
| W1-L4 easy | 94 | 96 / 93 | 86 / 84 | 0 / 0 | 100/82 / 100/88 | - | 454 / 124 |
| W1-L4 normal | 64 | 66 / 74 | 51 / 48 | 0 / 0 | 100/95 / 100/94 | - | 304 / 91 |
| W1-L4 hard | 49 | 38 / 49 | 36 / 30 | 0 / 0 | 100/94 / 100/85 | - | 141 / 65 |
| W1-L4 expert | 27 | 27 / 23 | 15 / 14 | 0 / 0 | 100/97 / 100/95 | - | 84 / 45 |
| W1-L5 easy | 93 | 95 / 94 | 93 / 92 | 0 / 0 | 100/100 / 100/91 | - | 537 / 144 |
| W1-L5 normal | 63 | 64 / 63 | 53 / 54 | 0 / 0 | 100/100 / 100/100 | - | 140 / 57 |
| W1-L5 hard | 49 | 54 / 55 | 51 / 46 | 0 / 0 | 100/98 / 100/94 | - | 98 / 48 |
| W1-L5 expert | 26 | 29 / 25 | 30 / 27 | 0 / 0 | 100/81 / 100/100 | - | 66 / 47 |
| W2-L1 easy | 93 | 92 / 90 | 96 / 96 | 0 / 0 | 100/82 / 100/78 | - | 732 / 337 |
| W2-L1 normal | 63 | 65 / 74 | 80 / 80 | 0 / 0 | 100/100 / 100/90 | - | 114 / 85 |
| W2-L1 hard | 48 | 52 / 48 | 68 / 70 | 0 / 0 | 100/97 / 100/100 | - | 125 / 89 |
| W2-L1 expert | 26 | 27 / 23 | 56 / 56 | 0 / 0 | 100/100 / 100/100 | - | 64 / 78 |
| W2-L2 easy | 93 | 81 / 83 | 97 / 96 | 100 / 100 | 100/100 / 100/100 | 100/100 | 431 / 133 |
| W2-L2 normal | 63 | 51 / 51 | 77 / 78 | 100 / 100 | 100/100 / 100/99 | 100/97 | 109 / 91 |
| W2-L2 hard | 48 | 32 / 36 | 51 / 51 | 100 / 100 | 100/92 / 100/99 | 100/76 | 67 / 68 |
| W2-L2 expert | 26 | 14 / 11 | 14 / 15 | 100 / 98 | 100/98 / 100/99 | 20/4 | 63 / 53 |
| W2-L3 easy | 92 | 80 / 85 | 98 / 96 | 100 / 90 | 100/100 / 100/100 | 100/100 | 1527 / 710 |
| W2-L3 normal | 62 | 54 / 51 | 74 / 73 | 100 / 93 | 100/95 / 100/100 | 100/100 | 193 / 97 |
| W2-L3 hard | 47 | 18 / 23 | 27 / 26 | 100 / 96 | 100/96 / 100/85 | 0/0 | 62 / 56 |
| W2-L3 expert | 26 | 4 / 4 | 7 / 10 | 100 / 97 | 100/84 / 100/86 | 0/0 | 63 / 50 |
| W2-L4 easy | 92 | 83 / 84 | 83 / 83 | 100 / 100 | 100/79 / 100/100 | 100/100 | 1796 / 850 |
| W2-L4 normal | 62 | 32 / 27 | 25 / 26 | 100 / 100 | 80/74 / 100/95 | 100/92 | 170 / 80 |
| W2-L4 hard | 47 | 22 / 25 | 19 / 19 | 100 / 100 | 100/88 / 100/86 | 40/28 | 103 / 59 |
| W2-L4 expert | 26 | 2 / 2 | 1 / 0 | 100 / 100 | 100/87 / 100/82 | 0/0 | 57 / 43 |
| W2-L5 easy | 92 | 74 / 79 | 67 / 66 | 100 / 100 | 80/70 / 100/100 | 60/58 | 278 / 71 |
| W2-L5 normal | 62 | 32 / 28 | 16 / 10 | 100 / 100 | 100/98 / 100/96 | 20/3 | 108 / 50 |
| W2-L5 hard | 47 | 11 / 10 | 5 / 5 | 100 / 100 | 100/81 / 100/73 | 0/0 | 57 / 46 |
| W2-L5 expert | 26 | 2 / 0 | 0 / 0 | 100 / 100 | 100/97 / 100/86 | 0/0 | 44 / 41 |
| W3-L1 easy | 91 | 89 / 85 | 90 / 86 | 100 / 100 | 100/100 / 100/100 | 100/100 | 3211 / 2076 |
| W3-L1 normal | 61 | 38 / 45 | 35 / 29 | 100 / 100 | 100/90 / 100/100 | 100/100 | 187 / 76 |
| W3-L1 hard | 46 | 23 / 21 | 18 / 17 | 100 / 100 | 100/100 / 100/100 | 80/51 | 69 / 49 |
| W3-L1 expert | 25 | 1 / 1 | 1 / 0 | 100 / 100 | 100/92 / 100/97 | 0/0 | 48 / 39 |
| W3-L2 easy | 91 | 88 / 89 | 96 / 95 | 100 / 91 | 100/71 / 100/94 | 80/72 | 1463 / 800 |
| W3-L2 normal | 61 | 22 / 19 | 23 / 23 | 100 / 89 | 100/100 / 80/63 | 100/87 | 149 / 84 |
| W3-L2 hard | 46 | 11 / 13 | 14 / 14 | 100 / 94 | 100/100 / 100/100 | 40/40 | 81 / 62 |
| W3-L2 expert | 25 | 2 / 4 | 4 / 4 | 100 / 94 | 100/100 / 100/100 | 0/0 | 50 / 52 |
| W3-L3 easy | 90 | 86 / 80 | 78 / 72 | 100 / 91 | 100/100 / 100/100 | 100/96 | 1476 / 576 |
| W3-L3 normal | 60 | 31 / 33 | 24 / 24 | 100 / 94 | 100/100 / 100/79 | 60/56 | 123 / 63 |
| W3-L3 hard | 46 | 15 / 19 | 10 / 12 | 100 / 93 | 100/100 / 100/100 | 0/0 | 82 / 52 |
| W3-L3 expert | 25 | 2 / 3 | 2 / 1 | 100 / 95 | 100/100 / 100/100 | 0/0 | 55 / 47 |

Rail, Best plan and Unspent columns are seed 101. The new robot's best plan on W3-L2 Normal reads 100/100 on seed 202, so its 80/63 on seed 101 is search luck.

## Against the "robot is fixed" checks (docs/BOT-FIX-PLAN.md)

- Tries plans without Rails, and some win: partly. Random plans without a Rail now appear on W2-L3, W3-L2 and W3-L3 (3 to 11%), and the best plan without a Rail wins Easy and Normal on most Rail levels. W2-L2, W2-L4, W2-L5 and W3-L1 random plans still all buy a Rail; no rule forces it now, the damage numbers simply rank it first against their armored creatures. No Expert cell has a winning plan without a Rail except W2-L2 (20%). That is evidence for step 8 (the bigger Rail question).
- Two seeds agree within about 2 points: gap between seeds averages 2.0 points (today 3.1), largest 8 (today 11).
- Best plan at least as strong: average best Anchor 94.8% (today 93.8%) on seed 101, 95.7% (today 94.8%) on seed 202; cells where the best plan loses a roll on either seed: 1 (today 4).
- Unspent crystals: average 188 (today 375).
- Random plans win moves by -22 to +29 points per cell (average +1). World 1 and W2-L1 numbers move even with no Rail, because the robot now picks counters from the damage numbers. Expected; the step 7 retune uses the new robot, and the any-plan targets are re-picked first.
