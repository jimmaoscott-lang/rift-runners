# Balance Lab Results: Archive

Older runs, in their original order. Moved December 2, 2026.

## Run after S-27 and S-28, and four-roll check (November 30, 2026)

Studio abb7e51. Claude's check of Mr. Scott's pasted run (below).

**Compared with the sweep:** 46 of 48 target cells match the prediction exactly. W2-L4 Normal had no full prediction. W2-L4 Expert was predicted 100%W / 69%A, any 25% and came in 90%W / 58%A, any 25%. All 48 any-plan grades match the S-28 formula.

**Any-plan grades, same new targets:** before S-27: 10 green, 3 yellow, 35 red (4 cells with wins under 90%). Now: 32 green, 8 yellow, 8 red (1 cell under 90%: W2-L5 Expert, 80%).

**Four-roll check:** the Lab always uses one random roll (seed 101). Claude reran the 16 off cells with seeds 101, 202, 303 and 404 (raw data: docs/balance-sweeps/2026-11-30-four-seed.jsonl). One cell can swing from 44% to 97% between rolls (W1-L4 Hard at 0.50). Green cells were not rerolled.

- More than 10 points off on the four-roll average: W1-L4 Hard (78, target 49), W1-L5 Hard (23, target 49), W2-L4 Normal (83, target 62), W2-L5 Normal (78, target 62), W3-L1 Normal (47, target 61), W3-L2 Normal (87, target 61).
- The other 10 flagged cells average within 10 points. No change needed before playtests.
- W2-L5 Expert at 0.35: good plans win 80, 100, 80, 60%. At 0.31: 100, 100, 100, 90%, any 50%.
- **Do not apply the Lab's two suggestions.** Full-size runs of W1-L4 Hard 0.59 give 80, 60, 90, 80% wins, and W2-L4 Normal 0.42 gives 80% wins on seed 101. The suggestion search uses 45 random plans and its own seeds; the table uses 200. Its estimates do not hold up.
- Health alone looks unable to fix W1-L4 Hard, W2-L4 Normal and W3-L2 Normal: good plans start losing before any-plan reaches target (or results turn unstable).
- Candidates for Opus: W1-L5 Hard 0.47 (any 39, wins 90 to 100%), W3-L1 Normal 0.45 (any 54, one roll 90% wins).

```
w1-l2 hard   0.57  t 49.6 | any avg   60 [43, 71, 70, 55] | wins [100, 100, 100, 100] | seed101 anchor 100
w1-l2 hard   0.6   t 49.6 | any avg   48 [28, 68, 56, 42] | wins [100, 100, 100, 100] | seed101 anchor 100
w1-l2 hard   0.63  t 49.6 | any avg   36 [18, 57, 43, 28] | wins [100, 100, 100, 100] | seed101 anchor 100
w1-l3 expert 0.68  t 26.7 | any avg   40 [43, 38, 35, 42] | wins [100, 100, 100, 100] | seed101 anchor 98
w1-l3 expert 0.7   t 26.7 | any avg   31 [36, 27, 30, 30] | wins [100, 100, 100, 100] | seed101 anchor 82
w1-l3 expert 0.72  t 26.7 | any avg   24 [30, 22, 21, 22] | wins [100, 100, 100, 100] | seed101 anchor 85
w1-l4 expert 0.65  t 26.5 | any avg   27 [32, 16, 36, 24] | wins [100, 100, 100, 90] | seed101 anchor 89
w1-l4 expert 0.67  t 26.5 | any avg   22 [24, 14, 31, 17] | wins [100, 100, 80, 100] | seed101 anchor 82
w1-l4 hard   0.5   t 48.9 | any avg   78 [96, 97, 74, 44] | wins [100, 90, 100, 100] | seed101 anchor 86
w1-l4 hard   0.54  t 48.9 | any avg   69 [90, 95, 62, 28] | wins [80, 100, 80, 90] | seed101 anchor 61
w1-l4 hard   0.57  t 48.9 | any avg   59 [86, 91, 43, 17] | wins [70, 60, 90, 80] | seed101 anchor 53
w1-l4 hard   0.59  t 48.9 | any avg   54 [80, 89, 36, 10] | wins [80, 60, 90, 80] | seed101 anchor 64
w1-l5 expert 0.55  t 26.4 | any avg   31 [41, 22, 27, 33] | wins [90, 100, 100, 90] | seed101 anchor 74
w1-l5 expert 0.57  t 26.4 | any avg   24 [33, 18, 21, 26] | wins [100, 90, 100, 100] | seed101 anchor 84
w1-l5 hard   0.47  t 48.6 | any avg   39 [56, 55, 32, 13] | wins [90, 100, 100, 100] | seed101 anchor 77
w1-l5 hard   0.5   t 48.6 | any avg   23 [37, 34, 14, 7] | wins [100, 100, 100, 100] | seed101 anchor 76
w2-l1 expert 0.55  t 26.2 | any avg   31 [37, 34, 27, 26] | wins [100, 100, 100, 100] | seed101 anchor 96
w2-l1 expert 0.57  t 26.2 | any avg   24 [28, 25, 21, 22] | wins [100, 100, 100, 100] | seed101 anchor 81
w2-l1 expert 0.59  t 26.2 | any avg   18 [22, 18, 14, 18] | wins [100, 100, 100, 100] | seed101 anchor 80
w2-l1 normal 0.6   t 63.1 | any avg   67 [74, 57, 85, 53] | wins [100, 100, 100, 100] | seed101 anchor 100
w2-l1 normal 0.63  t 63.1 | any avg   59 [70, 47, 79, 40] | wins [90, 100, 100, 100] | seed101 anchor 78
w2-l2 expert 0.5   t 26.1 | any avg   29 [31, 27, 22, 36] | wins [100, 90, 100, 100] | seed101 anchor 70
w2-l2 expert 0.52  t 26.1 | any avg   24 [28, 23, 19, 28] | wins [100, 100, 100, 100] | seed101 anchor 61
w2-l3 hard   0.42  t 47.5 | any avg   50 [36, 65, 43, 54] | wins [100, 100, 100, 100] | seed101 anchor 80
w2-l3 hard   0.45  t 47.5 | any avg   40 [28, 53, 36, 43] | wins [100, 100, 100, 90] | seed101 anchor 64
w2-l4 normal 0.37  t 61.9 | any avg   83 [92, 76, 83, 82] | wins [100, 100, 100, 100] | seed101 anchor 89
w2-l4 normal 0.42  t 61.9 | any avg   67 [85, 56, 57, 70] | wins [80, 100, 100, 100] | seed101 anchor 73
w2-l4 normal 0.44  t 61.9 | any avg   59 [80, 49, 47, 61] | wins [80, 100, 100, 100] | seed101 anchor 75
w2-l5 expert 0.31  t 25.6 | any avg   50 [53, 48, 52, 47] | wins [100, 100, 100, 90] | seed101 anchor 69
w2-l5 expert 0.33  t 25.6 | any avg   42 [42, 41, 45, 38] | wins [80, 100, 80, 60] | seed101 anchor 68
w2-l5 expert 0.35  t 25.6 | any avg   32 [34, 33, 33, 30] | wins [80, 100, 80, 60] | seed101 anchor 68
w2-l5 normal 0.45  t 61.5 | any avg   78 [73, 77, 79, 85] | wins [100, 100, 100, 100] | seed101 anchor 96
w2-l5 normal 0.47  t 61.5 | any avg   74 [67, 71, 75, 82] | wins [100, 90, 100, 100] | seed101 anchor 92
w3-l1 expert 0.38  t 25.5 | any avg   25 [24, 31, 23, 23] | wins [100, 100, 100, 100] | seed101 anchor 99
w3-l1 expert 0.4   t 25.5 | any avg   21 [21, 22, 22, 18] | wins [100, 100, 100, 100] | seed101 anchor 95
w3-l1 normal 0.45  t 61.2 | any avg   54 [56, 64, 49, 49] | wins [100, 90, 100, 100] | seed101 anchor 100
w3-l1 normal 0.48  t 61.2 | any avg   47 [48, 55, 41, 44] | wins [100, 100, 100, 100] | seed101 anchor 96
w3-l2 normal 0.35  t 60.8 | any avg   87 [91, 84, 88, 84] | wins [100, 100, 100, 100] | seed101 anchor 84
w3-l2 normal 0.37  t 60.8 | any avg   83 [88, 79, 82, 82] | wins [40, 100, 100, 100] | seed101 anchor 31
w3-l2 normal 0.39  t 60.8 | any avg   77 [82, 73, 77, 76] | wins [50, 100, 100, 100] | seed101 anchor 31
```

Pasted run:

```
Rift Runners Balance Lab Results
Robot: Plays like Mr. Scott
Grading: Ramp
Bot: Skilled student (Hero Powers + counter-aware buying, 5 word-roll seeds per cell)
Reading model: Starts at column accuracy, +5% after each wave (cap 95%; 100% stays 100%)
Ramp (best plans, Anchor left): Easy 95 | Normal 95, -0.5 per level and per world | Hard 92, -1.5 per level and per world | Expert 86, -1.5 per level and per world, kept 70 to 85
Any plan wins (random plans that win; W1-L1 to W8-L5): Easy 95 to 80% | Normal 65 to 50% | Hard 50 to 36% | Expert 27 to 21% (about 1 to 2, 2 to 3, 3 to 5 and 8 to 12 tries)
Markers: first [G/Y/R] is the ramp (G within 5 pts, Y within 10, R beyond or wins under 90%); second is any plan wins
Suggestion bounds: startCrystals 1x to 2x, balance 0.10 to 1.20

W1-L1 (World 1: The Thornwood Level 1: Thornwood Edge) | startCrystals 105 | balance E 0.7 / N 1 / H 0.8 / X 1.05
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 100%A [G] any 92% [G]     100%W / 100%A                     100%W / 100%A                     100%W / 100%A                     
Normal   100%W / 78%A                      100%W / 100%A [G] any 57% [G]     70%W / 61%A                       100%W / 100%A                     
Hard     70%W / 65%A                       50%W / 41%A                       100%W / 100%A [Y] any 47% [G]     100%W / 100%A                     
Expert   0%W / 0%A                         0%W / 0%A                         80%W / 67%A                       100%W / 100%A [R] any 25% [G]     
  Easy target 95.0% Anchor (got 100%, G) | any plan wins target 95.0% (got 92%, G)
  Normal target 95.0% Anchor (got 100%, G) | any plan wins target 65.0% (got 57%, G)
  Hard target 92.0% Anchor (got 100%, Y) | any plan wins target 50.0% (got 47%, G)
  Expert target 85.0% Anchor (got 100%, R) | any plan wins target 27.0% (got 25%, G)

W1-L2 (World 1: The Thornwood Level 2: Bramble Crossing) | startCrystals 140 | balance E 0.6 / N 0.95 / H 0.6 / X 0.9
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 100%A [G] any 97% [G]     100%W / 100%A                     100%W / 100%A                     100%W / 100%A                     
Normal   90%W / 89%A                       100%W / 100%A [Y] any 62% [G]     100%W / 100%A                     100%W / 100%A                     
Hard     50%W / 50%A                       100%W / 95%A                      100%W / 100%A [Y] any 28% [R]     100%W / 100%A                     
Expert   0%W / 0%A                         0%W / 0%A                         50%W / 35%A                       100%W / 100%A [R] any 27% [G]     
  Easy target 95.0% Anchor (got 100%, G) | any plan wins target 94.6% (got 97%, G)
  Normal target 94.5% Anchor (got 100%, Y) | any plan wins target 64.6% (got 62%, G)
  Hard target 90.5% Anchor (got 100%, Y) | any plan wins target 49.6% (got 28%, R)
  Expert target 84.5% Anchor (got 100%, R) | any plan wins target 26.8% (got 27%, G)
Suggested changes for red target cells:
  Hard @ Starts at 80% (Too hard): Needs wave redesign (most leaked: Bramble Stalker)

W1-L3 (World 1: The Thornwood Level 3: Hollow Bridge) | startCrystals 155 | balance E 0.5 / N 0.75 / H 0.65 / X 0.7
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 100%A [G] any 91% [G]     100%W / 100%A                     100%W / 100%A                     100%W / 100%A                     
Normal   100%W / 71%A                      100%W / 97%A [G] any 73% [G]      100%W / 100%A                     100%W / 100%A                     
Hard     0%W / 0%A                         30%W / 10%A                       100%W / 83%A [Y] any 49% [G]      100%W / 94%A                      
Expert   0%W / 0%A                         0%W / 0%A                         30%W / 12%A                       100%W / 82%A [G] any 36% [R]      
  Easy target 95.0% Anchor (got 100%, G) | any plan wins target 94.2% (got 91%, G)
  Normal target 94.0% Anchor (got 97%, G) | any plan wins target 64.2% (got 73%, G)
  Hard target 89.0% Anchor (got 83%, Y) | any plan wins target 49.3% (got 49%, G)
  Expert target 83.0% Anchor (got 82%, G) | any plan wins target 26.7% (got 36%, R)
Suggested changes for red target cells:
  Expert @ Starts at 100% (Too easy): Needs wave redesign (most leaked: Bramble Stalker)

W1-L4 (World 1: The Thornwood Level 4: Sunless Ruins) | startCrystals 205 | balance E 0.55 / N 0.75 / H 0.5 / X 0.65
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 91%A [G] any 98% [G]      100%W / 99%A                      100%W / 100%A                     100%W / 100%A                     
Normal   100%W / 87%A                      100%W / 87%A [Y] any 61% [G]      100%W / 88%A                      100%W / 100%A                     
Hard     50%W / 34%A                       80%W / 47%A                       100%W / 86%A [G] any 96% [R]      100%W / 99%A                      
Expert   0%W / 0%A                         0%W / 0%A                         30%W / 12%A                       100%W / 89%A [Y] any 32% [Y]      
  Easy target 95.0% Anchor (got 91%, G) | any plan wins target 93.8% (got 98%, G)
  Normal target 93.5% Anchor (got 87%, Y) | any plan wins target 63.8% (got 61%, G)
  Hard target 87.5% Anchor (got 86%, G) | any plan wins target 48.9% (got 96%, R)
  Expert target 81.5% Anchor (got 89%, Y) | any plan wins target 26.5% (got 32%, Y)
Suggested changes for red target cells:
  startCrystals: 205, balance: { easy: 0.55, normal: 0.75, hard: 0.59, expert: 0.65 }
  Hard @ Starts at 80% (Too easy): startCrystals 205 -> 205, balance 0.50 -> 0.59 (est 100%W / 57%A, any 47% Target)

W1-L5 (World 1: The Thornwood Level 5: Thornking's Heart) | startCrystals 440 | balance E 0.6 / N 0.7 / H 0.5 / X 0.55
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 100%A [G] any 98% [G]     90%W / 90%A                       100%W / 100%A                     100%W / 100%A                     
Normal   90%W / 81%A                       100%W / 99%A [Y] any 73% [G]      100%W / 100%A                     100%W / 100%A                     
Hard     50%W / 31%A                       50%W / 38%A                       100%W / 76%A [Y] any 37% [Y]      100%W / 100%A                     
Expert   0%W / 0%A                         0%W / 0%A                         30%W / 17%A                       90%W / 74%A [Y] any 41% [R]       
  Easy target 95.0% Anchor (got 100%, G) | any plan wins target 93.5% (got 98%, G)
  Normal target 93.0% Anchor (got 99%, Y) | any plan wins target 63.5% (got 73%, G)
  Hard target 86.0% Anchor (got 76%, Y) | any plan wins target 48.6% (got 37%, Y)
  Expert target 80.0% Anchor (got 74%, Y) | any plan wins target 26.4% (got 41%, R)
Suggested changes for red target cells:
  Expert @ Starts at 100% (Too easy): Needs wave redesign (most leaked: Ironbark Brute)

W2-L1 (World 2: The Sunken Foundry Level 1: Ashgate Outpost) | startCrystals 225 | balance E 0.5 / N 0.6 / H 0.5 / X 0.55
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 82%A [R] any 94% [G]      90%W / 86%A                       100%W / 100%A                     100%W / 100%A                     
Normal   90%W / 85%A                       100%W / 100%A [Y] any 74% [Y]     100%W / 100%A                     100%W / 100%A                     
Hard     10%W / 3%A                        50%W / 38%A                       90%W / 81%A [Y] any 53% [G]       100%W / 96%A                      
Expert   0%W / 0%A                         0%W / 0%A                         60%W / 24%A                       100%W / 96%A [R] any 37% [R]      
  Easy target 95.0% Anchor (got 82%, R) | any plan wins target 93.1% (got 94%, G)
  Normal target 94.5% Anchor (got 100%, Y) | any plan wins target 63.1% (got 74%, Y)
  Hard target 90.5% Anchor (got 81%, Y) | any plan wins target 48.2% (got 53%, G)
  Expert target 84.5% Anchor (got 96%, R) | any plan wins target 26.2% (got 37%, R)
Suggested changes for red target cells:
  Expert @ Starts at 100% (Too easy): Needs wave redesign (most leaked: Rift Bat)

W2-L2 (World 2: The Sunken Foundry Level 2: Smelter Causeway) | startCrystals 245 | balance E 0.2 / N 0.45 / H 0.35 / X 0.5
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 100%A [G] any 94% [G]     100%W / 100%A                     100%W / 100%A                     100%W / 100%A                     
Normal   100%W / 95%A                      100%W / 99%A [Y] any 62% [G]      100%W / 100%A                     100%W / 100%A                     
Hard     20%W / 8%A                        90%W / 49%A                       100%W / 90%A [G] any 52% [G]      100%W / 100%A                     
Expert   0%W / 0%A                         0%W / 0%A                         80%W / 44%A                       100%W / 70%A [R] any 31% [Y]      
  Easy target 95.0% Anchor (got 100%, G) | any plan wins target 92.7% (got 94%, G)
  Normal target 94.0% Anchor (got 99%, Y) | any plan wins target 62.7% (got 62%, G)
  Hard target 89.0% Anchor (got 90%, G) | any plan wins target 47.8% (got 52%, G)
  Expert target 83.0% Anchor (got 70%, R) | any plan wins target 26.1% (got 31%, Y)

W2-L3 (World 2: The Sunken Foundry Level 3: Ironrift Crossing) | startCrystals 255 | balance E 0.45 / N 0.5 / H 0.45 / X 0.55
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 97%A [G] any 87% [G]      100%W / 100%A                     100%W / 100%A                     100%W / 100%A                     
Normal   100%W / 85%A                      100%W / 100%A [Y] any 68% [G]     100%W / 97%A                      100%W / 100%A                     
Hard     0%W / 0%A                         50%W / 34%A                       100%W / 64%A [R] any 28% [Y]      100%W / 100%A                     
Expert   0%W / 0%A                         0%W / 0%A                         80%W / 24%A                       100%W / 65%A [R] any 25% [G]      
  Easy target 95.0% Anchor (got 97%, G) | any plan wins target 92.3% (got 87%, G)
  Normal target 93.5% Anchor (got 100%, Y) | any plan wins target 62.3% (got 68%, G)
  Hard target 87.5% Anchor (got 64%, R) | any plan wins target 47.5% (got 28%, Y)
  Expert target 81.5% Anchor (got 65%, R) | any plan wins target 25.9% (got 25%, G)

W2-L4 (World 2: The Sunken Foundry Level 4: Crucible Bastion) | startCrystals 440 | balance E 0.35 / N 0.37 / H 0.3 / X 0.4
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 89%A [Y] any 93% [G]      100%W / 100%A                     100%W / 100%A                     100%W / 100%A                     
Normal   100%W / 100%A                     100%W / 89%A [G] any 92% [R]      100%W / 100%A                     100%W / 100%A                     
Hard     20%W / 7%A                        80%W / 51%A                       100%W / 96%A [Y] any 56% [G]      100%W / 99%A                      
Expert   0%W / 0%A                         0%W / 0%A                         40%W / 21%A                       90%W / 58%A [R] any 25% [G]       
  Easy target 95.0% Anchor (got 89%, Y) | any plan wins target 91.9% (got 93%, G)
  Normal target 93.0% Anchor (got 89%, G) | any plan wins target 61.9% (got 92%, R)
  Hard target 86.0% Anchor (got 96%, Y) | any plan wins target 47.1% (got 56%, G)
  Expert target 80.0% Anchor (got 58%, R) | any plan wins target 25.8% (got 25%, G)
Suggested changes for red target cells:
  startCrystals: 440, balance: { easy: 0.35, normal: 0.42, hard: 0.30, expert: 0.40 }
  Normal @ Starts at 60% (Too easy): startCrystals 440 -> 440, balance 0.37 -> 0.42 (est 100%W / 95%A, any 56% Target)

W2-L5 (World 2: The Sunken Foundry Level 5: The Furnace Core) | startCrystals 440 | balance E 0.4 / N 0.45 / H 0.3 / X 0.35
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 99%A [G] any 93% [G]      100%W / 100%A                     100%W / 99%A                      100%W / 100%A                     
Normal   90%W / 81%A                       100%W / 96%A [G] any 73% [Y]      100%W / 98%A                      100%W / 98%A                      
Hard     40%W / 15%A                       90%W / 63%A                       100%W / 77%A [Y] any 56% [G]      100%W / 77%A                      
Expert   0%W / 0%A                         10%W / 1%A                        20%W / 11%A                       80%W / 68%A [R] any 34% [R]       
  Easy target 95.0% Anchor (got 99%, G) | any plan wins target 91.5% (got 93%, G)
  Normal target 92.5% Anchor (got 96%, G) | any plan wins target 61.5% (got 73%, Y)
  Hard target 84.5% Anchor (got 77%, Y) | any plan wins target 46.8% (got 56%, G)
  Expert target 78.5% Anchor (got 68%, R) | any plan wins target 25.6% (got 34%, R)
Suggested changes for red target cells:
  Expert @ Starts at 100% (Too hard): Needs wave redesign (most leaked: Cinder Imp)

W3-L1 (World 3: The Silver Spires Level 1: Dawnbreak Terrace) | startCrystals 520 | balance E 0.35 / N 0.48 / H 0.3 / X 0.4
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 100%A [G] any 88% [G]     100%W / 100%A                     100%W / 100%A                     100%W / 100%A                     
Normal   60%W / 60%A                       100%W / 96%A [G] any 48% [Y]      100%W / 100%A                     100%W / 100%A                     
Hard     70%W / 59%A                       100%W / 92%A                      100%W / 100%A [R] any 37% [G]     100%W / 100%A                     
Expert   0%W / 0%A                         30%W / 20%A                       100%W / 74%A                      100%W / 95%A [R] any 21% [Y]      
  Easy target 95.0% Anchor (got 100%, G) | any plan wins target 91.2% (got 88%, G)
  Normal target 94.0% Anchor (got 96%, G) | any plan wins target 61.2% (got 48%, Y)
  Hard target 89.0% Anchor (got 100%, R) | any plan wins target 46.4% (got 37%, G)
  Expert target 83.0% Anchor (got 95%, R) | any plan wins target 25.5% (got 21%, Y)

W3-L2 (World 3: The Silver Spires Level 2: Stonewatch Pass) | startCrystals 520 | balance E 0.2 / N 0.35 / H 0.3 / X 0.43
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 96%A [G] any 96% [G]      100%W / 100%A                     100%W / 100%A                     100%W / 100%A                     
Normal   100%W / 73%A                      100%W / 84%A [Y] any 91% [R]      100%W / 100%A                     100%W / 100%A                     
Hard     60%W / 40%A                       100%W / 99%A                      90%W / 82%A [Y] any 54% [G]       100%W / 100%A                     
Expert   0%W / 0%A                         10%W / 5%A                        30%W / 21%A                       100%W / 78%A [G] any 22% [G]      
  Easy target 95.0% Anchor (got 96%, G) | any plan wins target 90.8% (got 96%, G)
  Normal target 93.5% Anchor (got 84%, Y) | any plan wins target 60.8% (got 91%, R)
  Hard target 87.5% Anchor (got 82%, Y) | any plan wins target 46.1% (got 54%, G)
  Expert target 81.5% Anchor (got 78%, G) | any plan wins target 25.3% (got 22%, G)
Suggested changes for red target cells:
  Normal @ Starts at 60% (Too easy): Needs wave redesign (most leaked: Cinder Imp)
```

## Run after S-26 (Ramp grading), November 30, 2026

Pasted by Mr. Scott from Builder Mode, Balance Lab, Copy results. Built at db8d5a7. Balance as before S-27.

```
Rift Runners Balance Lab Results
Robot: Plays like Mr. Scott
Grading: Ramp
Bot: Skilled student (Hero Powers + counter-aware buying, 5 word-roll seeds per cell)
Reading model: Starts at column accuracy, +5% after each wave (cap 95%; 100% stays 100%)
Ramp (best plans, Anchor left): Easy 95 | Normal 95, -0.5 per level and per world | Hard 92, -1.5 per level and per world | Expert 86, -1.5 per level and per world, kept 70 to 85
Any plan wins (random plans that win; W1-L1 to W8-L5): Easy 90 to 75% | Normal 60 to 40% | Hard 30 to 15% | Expert 10 to 2%
Markers: first [G/Y/R] is the ramp (G within 5 pts, Y within 10, R beyond or wins under 90%); second is any plan wins
Suggestion bounds: startCrystals 1x to 2x, balance 0.10 to 1.20

W1-L1 (World 1: The Thornwood Level 1: Thornwood Edge) | startCrystals 105 | balance 1.0 (default)
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 100%A [G] any 50% [R]     100%W / 100%A                     100%W / 100%A                     100%W / 100%A                     
Normal   100%W / 78%A                      100%W / 100%A [G] any 57% [G]     70%W / 61%A                       100%W / 100%A                     
Hard     0%W / 0%A                         30%W / 18%A                       90%W / 85%A [Y] any 26% [G]       100%W / 100%A                     
Expert   0%W / 0%A                         0%W / 0%A                         100%W / 85%A                      100%W / 95%A [Y] any 34% [R]      
  Easy target 95.0% Anchor (got 100%, G) | any plan wins target 90.0% (got 50%, R)
  Normal target 95.0% Anchor (got 100%, G) | any plan wins target 60.0% (got 57%, G)
  Hard target 92.0% Anchor (got 85%, Y) | any plan wins target 30.0% (got 26%, G)
  Expert target 85.0% Anchor (got 95%, Y) | any plan wins target 10.0% (got 34%, R)

W1-L2 (World 1: The Thornwood Level 2: Bramble Crossing) | startCrystals 140 | balance E 1 / N 0.8 / H 0.7 / X 1
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 100%A [G] any 59% [R]     60%W / 39%A                       100%W / 100%A                     100%W / 100%A                     
Normal   100%W / 100%A                     100%W / 93%A [G] any 85% [R]      100%W / 100%A                     100%W / 100%A                     
Hard     60%W / 34%A                       90%W / 78%A                       100%W / 96%A [G] any 8% [R]       100%W / 99%A                      
Expert   0%W / 0%A                         0%W / 0%A                         10%W / 10%A                       100%W / 99%A [R] any 14% [Y]      
  Easy target 95.0% Anchor (got 100%, G) | any plan wins target 89.6% (got 59%, R)
  Normal target 94.5% Anchor (got 93%, G) | any plan wins target 59.5% (got 85%, R)
  Hard target 90.5% Anchor (got 96%, G) | any plan wins target 29.6% (got 8%, R)
  Expert target 84.5% Anchor (got 99%, R) | any plan wins target 9.8% (got 14%, Y)
Suggested changes for red target cells:
  Expert @ Starts at 100% (Too easy): Needs wave redesign (most leaked: Thornback)

W1-L3 (World 1: The Thornwood Level 3: Hollow Bridge) | startCrystals 155 | balance E 0.4 / N 0.4 / H 0.4 / X 0.4
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 97%A [G] any 96% [G]      100%W / 100%A                     100%W / 100%A                     100%W / 100%A                     
Normal   100%W / 100%A                     100%W / 100%A [Y] any 99% [R]     100%W / 100%A                     100%W / 100%A                     
Hard     90%W / 72%A                       100%W / 100%A                     100%W / 99%A [Y] any 100% [R]     100%W / 100%A                     
Expert   30%W / 13%A                       100%W / 69%A                      100%W / 100%A                     100%W / 92%A [Y] any 99% [R]      
  Easy target 95.0% Anchor (got 97%, G) | any plan wins target 89.2% (got 96%, G)
  Normal target 94.0% Anchor (got 100%, Y) | any plan wins target 59.0% (got 99%, R)
  Hard target 89.0% Anchor (got 99%, Y) | any plan wins target 29.2% (got 100%, R)
  Expert target 83.0% Anchor (got 92%, Y) | any plan wins target 9.6% (got 99%, R)

W1-L4 (World 1: The Thornwood Level 4: Sunless Ruins) | startCrystals 205 | balance E 0.4 / N 0.4 / H 0.44 / X 0.4
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 96%A [G] any 100% [Y]     100%W / 100%A                     100%W / 100%A                     100%W / 100%A                     
Normal   80%W / 76%A                       100%W / 93%A [G] any 98% [R]      100%W / 100%A                     100%W / 100%A                     
Hard     70%W / 58%A                       90%W / 76%A                       100%W / 93%A [G] any 99% [R]      100%W / 99%A                      
Expert   30%W / 12%A                       100%W / 77%A                      100%W / 91%A                      100%W / 100%A [R] any 98% [R]     
  Easy target 95.0% Anchor (got 96%, G) | any plan wins target 88.8% (got 100%, Y)
  Normal target 93.5% Anchor (got 93%, G) | any plan wins target 58.5% (got 98%, R)
  Hard target 87.5% Anchor (got 93%, G) | any plan wins target 28.8% (got 99%, R)
  Expert target 81.5% Anchor (got 100%, R) | any plan wins target 9.4% (got 98%, R)
Suggested changes for red target cells:
  startCrystals: 205, balance: { easy: 0.40, normal: 0.40, hard: 0.44, expert: 0.60 }
  Expert @ Starts at 100% (Too easy): startCrystals 205 -> 205, balance 0.40 -> 0.60 (est 100%W / 84%A Target)

W1-L5 (World 1: The Thornwood Level 5: Thornking's Heart) | startCrystals 440 | balance E 0.4 / N 0.4 / H 0.45 / X 0.4
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 100%A [G] any 99% [Y]     100%W / 100%A                     100%W / 100%A                     100%W / 100%A                     
Normal   100%W / 100%A                     100%W / 100%A [Y] any 100% [R]    100%W / 100%A                     100%W / 100%A                     
Hard     80%W / 53%A                       80%W / 70%A                       100%W / 86%A [G] any 66% [R]      100%W / 100%A                     
Expert   30%W / 27%A                       90%W / 73%A                       100%W / 89%A                      100%W / 99%A [R] any 95% [R]      
  Easy target 95.0% Anchor (got 100%, G) | any plan wins target 88.5% (got 99%, Y)
  Normal target 93.0% Anchor (got 100%, Y) | any plan wins target 57.9% (got 100%, R)
  Hard target 86.0% Anchor (got 86%, G) | any plan wins target 28.5% (got 66%, R)
  Expert target 80.0% Anchor (got 99%, R) | any plan wins target 9.2% (got 95%, R)
Suggested changes for red target cells:
  Expert @ Starts at 100% (Too easy): Needs wave redesign (most leaked: Rift Wisp)

W2-L1 (World 2: The Sunken Foundry Level 1: Ashgate Outpost) | startCrystals 225 | balance E 0.25 / N 0.25 / H 0.25 / X 0.25
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 100%A [G] any 100% [Y]    100%W / 100%A                     100%W / 100%A                     100%W / 100%A                     
Normal   100%W / 100%A                     100%W / 100%A [Y] any 100% [R]    100%W / 99%A                      100%W / 100%A                     
Hard     60%W / 60%A                       100%W / 96%A                      100%W / 99%A [Y] any 99% [R]      100%W / 100%A                     
Expert   100%W / 92%A                      100%W / 90%A                      100%W / 100%A                     100%W / 100%A [R] any 100% [R]    
  Easy target 95.0% Anchor (got 100%, G) | any plan wins target 88.1% (got 100%, Y)
  Normal target 94.5% Anchor (got 100%, Y) | any plan wins target 57.4% (got 100%, R)
  Hard target 90.5% Anchor (got 99%, Y) | any plan wins target 28.1% (got 99%, R)
  Expert target 84.5% Anchor (got 100%, R) | any plan wins target 9.0% (got 100%, R)
Suggested changes for red target cells:
  startCrystals: 225, balance: { easy: 0.25, normal: 0.25, hard: 0.25, expert: 0.55 }
  Expert @ Starts at 100% (Too easy): startCrystals 225 -> 225, balance 0.25 -> 0.55 (est 100%W / 80%A Target)

W2-L2 (World 2: The Sunken Foundry Level 2: Smelter Causeway) | startCrystals 245 | balance E 0.25 / N 0.25 / H 0.25 / X 0.25
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 96%A [G] any 91% [G]      100%W / 100%A                     100%W / 100%A                     100%W / 100%A                     
Normal   100%W / 99%A                      100%W / 99%A [G] any 90% [R]      100%W / 98%A                      100%W / 100%A                     
Hard     100%W / 76%A                      100%W / 94%A                      100%W / 99%A [R] any 85% [R]      100%W / 100%A                     
Expert   70%W / 40%A                       100%W / 74%A                      100%W / 99%A                      100%W / 99%A [R] any 96% [R]      
  Easy target 95.0% Anchor (got 96%, G) | any plan wins target 87.7% (got 91%, G)
  Normal target 94.0% Anchor (got 99%, G) | any plan wins target 56.9% (got 90%, R)
  Hard target 89.0% Anchor (got 99%, R) | any plan wins target 27.7% (got 85%, R)
  Expert target 83.0% Anchor (got 99%, R) | any plan wins target 8.8% (got 96%, R)
Suggested changes for red target cells:
  startCrystals: 245, balance: { easy: 0.25, normal: 0.25, hard: 0.31, expert: 0.43 }
  Hard @ Starts at 80% (Too easy): startCrystals 245 -> 245, balance 0.25 -> 0.31 (est 100%W / 89%A Target)
  Expert @ Starts at 100% (Too easy): startCrystals 245 -> 245, balance 0.25 -> 0.43 (est 100%W / 86%A Target)

W2-L3 (World 2: The Sunken Foundry Level 3: Ironrift Crossing) | startCrystals 255 | balance E 0.25 / N 0.25 / H 0.25 / X 0.25
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 100%A [G] any 98% [Y]     100%W / 99%A                      100%W / 100%A                     100%W / 100%A                     
Normal   100%W / 100%A                     100%W / 97%A [G] any 99% [R]      100%W / 95%A                      100%W / 100%A                     
Hard     100%W / 77%A                      100%W / 99%A                      100%W / 100%A [R] any 97% [R]     100%W / 100%A                     
Expert   90%W / 72%A                       100%W / 87%A                      100%W / 100%A                     100%W / 99%A [R] any 99% [R]      
  Easy target 95.0% Anchor (got 100%, G) | any plan wins target 87.3% (got 98%, Y)
  Normal target 93.5% Anchor (got 97%, G) | any plan wins target 56.4% (got 99%, R)
  Hard target 87.5% Anchor (got 100%, R) | any plan wins target 27.3% (got 97%, R)
  Expert target 81.5% Anchor (got 99%, R) | any plan wins target 8.6% (got 99%, R)
Suggested changes for red target cells:
  startCrystals: 255, balance: { easy: 0.25, normal: 0.25, hard: 0.31, expert: 0.25 }
  Hard @ Starts at 80% (Too easy): startCrystals 255 -> 255, balance 0.25 -> 0.31 (est 100%W / 89%A Target)
  Expert @ Starts at 100% (Too easy): Needs wave redesign (most leaked: Cinder Imp)

W2-L4 (World 2: The Sunken Foundry Level 4: Crucible Bastion) | startCrystals 440 | balance E 0.25 / N 0.25 / H 0.25 / X 0.25
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 100%A [G] any 98% [Y]     100%W / 100%A                     100%W / 100%A                     100%W / 100%A                     
Normal   100%W / 96%A                      100%W / 100%A [Y] any 100% [R]    100%W / 100%A                     100%W / 100%A                     
Hard     70%W / 43%A                       90%W / 78%A                       100%W / 98%A [R] any 77% [R]      100%W / 100%A                     
Expert   20%W / 10%A                       60%W / 43%A                       100%W / 83%A                      100%W / 99%A [R] any 75% [R]      
  Easy target 95.0% Anchor (got 100%, G) | any plan wins target 86.9% (got 98%, Y)
  Normal target 93.0% Anchor (got 100%, Y) | any plan wins target 55.9% (got 100%, R)
  Hard target 86.0% Anchor (got 98%, R) | any plan wins target 26.9% (got 77%, R)
  Expert target 80.0% Anchor (got 99%, R) | any plan wins target 8.4% (got 75%, R)
Suggested changes for red target cells:
  startCrystals: 440, balance: { easy: 0.25, normal: 0.25, hard: 0.31, expert: 0.37 }
  Hard @ Starts at 80% (Too easy): startCrystals 440 -> 440, balance 0.25 -> 0.31 (est 100%W / 83%A Target)
  Expert @ Starts at 100% (Too easy): startCrystals 440 -> 440, balance 0.25 -> 0.37 (est 100%W / 81%A Target)

W2-L5 (World 2: The Sunken Foundry Level 5: The Furnace Core) | startCrystals 440 | balance E 0.15 / N 0.25 / H 0.25 / X 0.25
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 99%A [G] any 100% [Y]     100%W / 100%A                     100%W / 100%A                     100%W / 100%A                     
Normal   100%W / 100%A                     100%W / 100%A [Y] any 97% [R]     100%W / 100%A                     100%W / 99%A                      
Hard     100%W / 83%A                      100%W / 89%A                      100%W / 99%A [R] any 81% [R]      100%W / 99%A                      
Expert   60%W / 52%A                       60%W / 53%A                       90%W / 64%A                       100%W / 92%A [R] any 79% [R]      
  Easy target 95.0% Anchor (got 99%, G) | any plan wins target 86.5% (got 100%, Y)
  Normal target 92.5% Anchor (got 100%, Y) | any plan wins target 55.4% (got 97%, R)
  Hard target 84.5% Anchor (got 99%, R) | any plan wins target 26.5% (got 81%, R)
  Expert target 78.5% Anchor (got 92%, R) | any plan wins target 8.2% (got 79%, R)
Suggested changes for red target cells:
  startCrystals: 440, balance: { easy: 0.15, normal: 0.25, hard: 0.31, expert: 0.25 }
  Hard @ Starts at 80% (Too easy): startCrystals 440 -> 440, balance 0.25 -> 0.31 (est 100%W / 84%A Target)
  Expert @ Starts at 100% (Too easy): Needs wave redesign (most leaked: Cinder Imp)

W3-L1 (World 3: The Silver Spires Level 1: Dawnbreak Terrace) | startCrystals 520 | balance E 0.58 / N 0.54 / H 0.49 / X 0.43
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 98%A [G] any 21% [R]      100%W / 100%A                     100%W / 100%A                     100%W / 100%A                     
Normal   60%W / 60%A                       100%W / 99%A [G] any 36% [Y]      100%W / 100%A                     100%W / 100%A                     
Hard     0%W / 0%A                         20%W / 14%A                       50%W / 38%A [R] any 0% [R]        100%W / 81%A                      
Expert   0%W / 0%A                         0%W / 0%A                         70%W / 45%A                       80%W / 56%A [R] any 10% [G]       
  Easy target 95.0% Anchor (got 98%, G) | any plan wins target 86.2% (got 21%, R)
  Normal target 94.0% Anchor (got 99%, G) | any plan wins target 54.9% (got 36%, Y)
  Hard target 89.0% Anchor (got 38%, R) | any plan wins target 26.2% (got 0%, R)
  Expert target 83.0% Anchor (got 56%, R) | any plan wins target 7.9% (got 10%, G)
Suggested changes for red target cells:
  Hard @ Starts at 80% (Too hard): Needs wave redesign (most leaked: Gale Wraith)
  Expert @ Starts at 100% (Too hard): Needs wave redesign (most leaked: Gale Wraith)

W3-L2 (World 3: The Silver Spires Level 2: Stonewatch Pass) | startCrystals 520 | balance E 0.58 / N 0.54 / H 0.49 / X 0.43
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     50%W / 50%A [R] any 31% [R]       100%W / 100%A                     100%W / 100%A                     100%W / 100%A                     
Normal   40%W / 15%A                       100%W / 90%A [G] any 47% [G]      100%W / 96%A                      100%W / 100%A                     
Hard     0%W / 0%A                         0%W / 0%A                         50%W / 36%A [R] any 11% [Y]       100%W / 90%A                      
Expert   0%W / 0%A                         10%W / 5%A                        30%W / 21%A                       100%W / 78%A [G] any 22% [R]      
  Easy target 95.0% Anchor (got 50%, R) | any plan wins target 85.8% (got 31%, R)
  Normal target 93.5% Anchor (got 90%, G) | any plan wins target 54.4% (got 47%, G)
  Hard target 87.5% Anchor (got 36%, R) | any plan wins target 25.8% (got 11%, Y)
  Expert target 81.5% Anchor (got 78%, G) | any plan wins target 7.7% (got 22%, R)
Suggested changes for red target cells:
  startCrystals: 520, balance: { easy: 0.10, normal: 0.54, hard: 0.40, expert: 0.43 }
  Easy @ Starts at 40% (Too hard): startCrystals 520 -> 520, balance 0.58 -> 0.10 (est 100%W / 100%A Target)
  Hard @ Starts at 80% (Too hard): startCrystals 520 -> 520, balance 0.49 -> 0.40 (est 100%W / 84%A Target)
```

## Fixed targets, proposed by Claude (replaced by the ramp above) (November 29, 2026; waiting on Mr. Scott)

Replaces comparing every level to W1-L1. The robot tests many plans and reports its best, so its wins stay near 100% on every difficulty; Anchor left separates them. Every Expert level aims at W3-L2 Expert (100%W / 78%A), per Mr. Scott's clarification.

| Difficulty | Robot reads | Wins | Anchor left |
|---|---|---|---|
| Easy | 40% | 100% | 90 to 100% |
| Normal | 60% | 100% | 85 to 100% |
| Hard | 80% | 90 to 100% | 80 to 92% |
| Expert | 100% | 90 to 100% | 70 to 85% |

Grades: G inside the range, Y within 10 points of it, R beyond Scored with tools/studio-tests/regrade_targets.py on the S-23 run below:

```
W1-L1
  Easy    100%W  100%A  [G] 
  Normal  100%W  100%A  [G] 
  Hard     90%W   85%A  [G] 
  Expert  100%W   95%A  [Y] too easy

W1-L2
  Easy    100%W  100%A  [G] 
  Normal  100%W   93%A  [G] 
  Hard    100%W   96%A  [Y] too easy
  Expert  100%W   99%A  [R] too easy

W1-L3
  Easy    100%W   97%A  [G] 
  Normal  100%W  100%A  [G] 
  Hard    100%W   99%A  [Y] too easy
  Expert  100%W   92%A  [Y] too easy

W1-L4
  Easy    100%W   96%A  [G] 
  Normal  100%W   93%A  [G] 
  Hard    100%W   93%A  [Y] too easy
  Expert  100%W  100%A  [R] too easy

W1-L5
  Easy    100%W  100%A  [G] 
  Normal  100%W  100%A  [G] 
  Hard    100%W   86%A  [G] 
  Expert  100%W   99%A  [R] too easy

W2-L1
  Easy    100%W  100%A  [G] 
  Normal  100%W  100%A  [G] 
  Hard    100%W   99%A  [Y] too easy
  Expert  100%W  100%A  [R] too easy

W2-L2
  Easy    100%W   96%A  [G] 
  Normal  100%W   99%A  [G] 
  Hard    100%W   99%A  [Y] too easy
  Expert  100%W   99%A  [R] too easy

W2-L3
  Easy    100%W  100%A  [G] 
  Normal  100%W   97%A  [G] 
  Hard    100%W  100%A  [Y] too easy
  Expert  100%W   99%A  [R] too easy

W2-L4
  Easy    100%W  100%A  [G] 
  Normal  100%W  100%A  [G] 
  Hard    100%W   98%A  [Y] too easy
  Expert  100%W   99%A  [R] too easy

W2-L5
  Easy    100%W   99%A  [G] 
  Normal  100%W  100%A  [G] 
  Hard    100%W   99%A  [Y] too easy
  Expert  100%W   92%A  [Y] too easy

W3-L1
  Easy    100%W   98%A  [G] 
  Normal  100%W   99%A  [G] 
  Hard     50%W   38%A  [R] too hard
  Expert   80%W   56%A  [R] too hard (past ceiling)

W3-L2
  Easy     50%W   50%A  [R] too hard
  Normal  100%W   90%A  [G] 
  Hard     50%W   36%A  [R] too hard
  Expert  100%W   78%A  [G] 
```

## Run after S-23 (Robot: Plays like Mr. Scott), November 29, 2026

Pasted by Mr. Scott from Builder Mode, Balance Lab, Copy results. Built at 324e92d.

```
Rift Runners Balance Lab Results
Robot: Plays like Mr. Scott
Bot: Skilled student (Hero Powers + counter-aware buying, 5 word-roll seeds per cell)
Reading model: Starts at column accuracy, +5% after each wave (cap 95%; 100% stays 100%)
W1-L1 targets: Easy (40%): 100%W / 100%A | Normal (60%): 100%W / 100%A | Hard (80%): 90%W / 85%A | Expert (100%): 100%W / 95%A
Expert ceiling (W3-L2 @ 100%): 100%W / 78%A (harder Expert cells marked Too hard)
Markers: [G] Within 10 pts of W1-L1, [Y] Within 20 pts, [R] Beyond 20 pts
Suggestion bounds: startCrystals 1x to 2x, balance 0.10 to 1.20

W1-L1 (World 1: The Thornwood Level 1: Thornwood Edge) | startCrystals 105 | balance 1.0 (default)
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 100%A [G]   100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   100%W / 78%A        100%W / 100%A [G]   70%W / 61%A         100%W / 100%A       
Hard     0%W / 0%A           30%W / 18%A         90%W / 85%A [G]     100%W / 100%A       
Expert   0%W / 0%A           0%W / 0%A           100%W / 85%A        100%W / 95%A [G]    

W1-L2 (World 1: The Thornwood Level 2: Bramble Crossing) | startCrystals 140 | balance E 1 / N 0.8 / H 0.7 / X 1
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 100%A [G]   60%W / 39%A         100%W / 100%A       100%W / 100%A       
Normal   100%W / 100%A       100%W / 93%A [G]    100%W / 100%A       100%W / 100%A       
Hard     60%W / 34%A         90%W / 78%A         100%W / 96%A [Y]    100%W / 99%A        
Expert   0%W / 0%A           0%W / 0%A           10%W / 10%A         100%W / 99%A [G]    

W1-L3 (World 1: The Thornwood Level 3: Hollow Bridge) | startCrystals 155 | balance E 0.4 / N 0.4 / H 0.4 / X 0.4
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 97%A [G]    100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   100%W / 100%A       100%W / 100%A [G]   100%W / 100%A       100%W / 100%A       
Hard     90%W / 72%A         100%W / 100%A       100%W / 99%A [Y]    100%W / 100%A       
Expert   30%W / 13%A         100%W / 69%A        100%W / 100%A       100%W / 92%A [G]    

W1-L4 (World 1: The Thornwood Level 4: Sunless Ruins) | startCrystals 205 | balance E 0.4 / N 0.4 / H 0.44 / X 0.4
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 96%A [G]    100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   80%W / 76%A         100%W / 93%A [G]    100%W / 100%A       100%W / 100%A       
Hard     70%W / 58%A         90%W / 76%A         100%W / 93%A [G]    100%W / 99%A        
Expert   30%W / 12%A         100%W / 77%A        100%W / 91%A        100%W / 100%A [G]   

W1-L5 (World 1: The Thornwood Level 5: Thornking's Heart) | startCrystals 440 | balance E 0.4 / N 0.4 / H 0.45 / X 0.4
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 100%A [G]   100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   100%W / 100%A       100%W / 100%A [G]   100%W / 100%A       100%W / 100%A       
Hard     80%W / 53%A         80%W / 70%A         100%W / 86%A [G]    100%W / 100%A       
Expert   30%W / 27%A         90%W / 73%A         100%W / 89%A        100%W / 99%A [G]    

W2-L1 (World 2: The Sunken Foundry Level 1: Ashgate Outpost) | startCrystals 225 | balance E 0.25 / N 0.25 / H 0.25 / X 0.25
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 100%A [G]   100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   100%W / 100%A       100%W / 100%A [G]   100%W / 99%A        100%W / 100%A       
Hard     60%W / 60%A         100%W / 96%A        100%W / 99%A [Y]    100%W / 100%A       
Expert   100%W / 92%A        100%W / 90%A        100%W / 100%A       100%W / 100%A [G]   

W2-L2 (World 2: The Sunken Foundry Level 2: Smelter Causeway) | startCrystals 245 | balance E 0.25 / N 0.25 / H 0.25 / X 0.25
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 96%A [G]    100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   100%W / 99%A        100%W / 99%A [G]    100%W / 98%A        100%W / 100%A       
Hard     100%W / 76%A        100%W / 94%A        100%W / 99%A [Y]    100%W / 100%A       
Expert   70%W / 40%A         100%W / 74%A        100%W / 99%A        100%W / 99%A [G]    

W2-L3 (World 2: The Sunken Foundry Level 3: Ironrift Crossing) | startCrystals 255 | balance E 0.25 / N 0.25 / H 0.25 / X 0.25
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 100%A [G]   100%W / 99%A        100%W / 100%A       100%W / 100%A       
Normal   100%W / 100%A       100%W / 97%A [G]    100%W / 95%A        100%W / 100%A       
Hard     100%W / 77%A        100%W / 99%A        100%W / 100%A [Y]   100%W / 100%A       
Expert   90%W / 72%A         100%W / 87%A        100%W / 100%A       100%W / 99%A [G]    

W2-L4 (World 2: The Sunken Foundry Level 4: Crucible Bastion) | startCrystals 440 | balance E 0.25 / N 0.25 / H 0.25 / X 0.25
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 100%A [G]   100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   100%W / 96%A        100%W / 100%A [G]   100%W / 100%A       100%W / 100%A       
Hard     70%W / 43%A         90%W / 78%A         100%W / 98%A [Y]    100%W / 100%A       
Expert   20%W / 10%A         60%W / 43%A         100%W / 83%A        100%W / 99%A [G]    

W2-L5 (World 2: The Sunken Foundry Level 5: The Furnace Core) | startCrystals 440 | balance E 0.15 / N 0.25 / H 0.25 / X 0.25
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 99%A [G]    100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   100%W / 100%A       100%W / 100%A [G]   100%W / 100%A       100%W / 99%A        
Hard     100%W / 83%A        100%W / 89%A        100%W / 99%A [Y]    100%W / 99%A        
Expert   60%W / 52%A         60%W / 53%A         90%W / 64%A         100%W / 92%A [G]    

W3-L1 (World 3: The Silver Spires Level 1: Dawnbreak Terrace) | startCrystals 520 | balance E 0.58 / N 0.54 / H 0.49 / X 0.43
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 98%A [G]    100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   60%W / 60%A         100%W / 99%A [G]    100%W / 100%A       100%W / 100%A       
Hard     0%W / 0%A           20%W / 14%A         50%W / 38%A [R]     100%W / 81%A        
Expert   0%W / 0%A           0%W / 0%A           70%W / 45%A         80%W / 56%A [R]     
Suggested changes for red target cells:
  startCrystals: 520, balance: { easy: 0.58, normal: 0.54, hard: 0.49, expert: 0.35 }
  Hard @ Starts at 80% (Too hard): Needs wave redesign (most leaked: Gale Wraith)
  Expert @ Starts at 100% (Too hard): startCrystals 520 -> 520, balance 0.43 -> 0.35 (est 100%W / 99%A Target)

W3-L2 (World 3: The Silver Spires Level 2: Stonewatch Pass) | startCrystals 520 | balance E 0.58 / N 0.54 / H 0.49 / X 0.43
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     50%W / 50%A [R]     100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   40%W / 15%A         100%W / 90%A [G]    100%W / 96%A        100%W / 100%A       
Hard     0%W / 0%A           0%W / 0%A           50%W / 36%A [R]     100%W / 90%A        
Expert   0%W / 0%A           10%W / 5%A          30%W / 21%A         100%W / 78%A [Y]
```

Newest at the top. Pasted by Mr. Scott from the Studio Balance Lab (Copy results). Claude reads these and writes the apply prompts.

## Run 5 (partial): W1-L5 only (Nov 28)

Several cells differ from Run 4 although no new Studio commit is on GitHub (head a6f92b9). An unsynced change in AI Studio, possibly S-18, is the likely reason (inference).

```
W1-L5 (pasted alone, Nov 28, 10:23 PM) | startCrystals 440 | balance E 0.4 / N 0.4 / H 0.45 / X 0.4
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%
Easy     100%W / 100%A [G]   100%W / 99%A        100%W / 100%A       100%W / 100%A
Normal   100%W / 100%A       100%W / 98%A [G]    100%W / 100%A       100%W / 100%A
Hard     30%W / 12%A         90%W / 70%A         100%W / 79%A [Y]    100%W / 100%A
Expert   0%W / 0%A           80%W / 64%A         100%W / 89%A        100%W / 96%A [G]
```

## Run 4: pasted by Mr. Scott after S-14 and S-15, all levels (Nov 28)

Claude's read: all 80 World 2 cells match Run 3 exactly (18 target cells green, 2 yellow: W2-L4 Normal and Hard). World 1 matches Run 2 except W1-L2 Normal, which S-13 moved from red to green. W3-L1 is still red on all four target cells. Its suggestions (0.10 to 0.20) are not approved to apply yet. This run covers all levels.

```
Rift Runners Balance Lab Results
Bot: Skilled student (Rally/Meteor/Freeze hero powers + counter-aware buying, 5 word-roll seeds per cell)
Reading model: Starts at column accuracy, +5% after each wave (cap 95%; 100% stays 100%)
W1-L1 targets: Easy (40%): 100%W / 100%A | Normal (60%): 100%W / 100%A | Hard (80%): 100%W / 95%A | Expert (100%): 100%W / 100%A
Markers: [G] Within 10 pts of W1-L1, [Y] Within 20 pts, [R] Beyond 20 pts
Suggestion bounds: startCrystals 1x to 2x, balance 0.10 to 1.20

W1-L1 (World 1: The Thornwood Level 1: Thornwood Edge) | startCrystals 105 | balance 1.0 (default)
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 100%A [G]   100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   100%W / 94%A        100%W / 100%A [G]   100%W / 84%A        100%W / 100%A       
Hard     0%W / 0%A           20%W / 14%A         100%W / 95%A [G]    100%W / 100%A       
Expert   0%W / 0%A           0%W / 0%A           90%W / 67%A         100%W / 100%A [G]   

W1-L2 (World 1: The Thornwood Level 2: Bramble Crossing) | startCrystals 140 | balance E 1 / N 0.8 / H 0.7 / X 1
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 100%A [G]   100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   100%W / 99%A        100%W / 97%A [G]    100%W / 100%A       100%W / 100%A       
Hard     0%W / 0%A           70%W / 53%A         100%W / 96%A [G]    100%W / 100%A       
Expert   0%W / 0%A           0%W / 0%A           10%W / 10%A         100%W / 80%A [Y]    

W1-L3 (World 1: The Thornwood Level 3: Hollow Bridge) | startCrystals 155 | balance E 0.4 / N 0.4 / H 0.4 / X 0.4
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 100%A [G]   100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   100%W / 100%A       100%W / 97%A [G]    100%W / 100%A       100%W / 100%A       
Hard     100%W / 65%A        90%W / 69%A         100%W / 98%A [G]    100%W / 100%A       
Expert   10%W / 3%A          50%W / 33%A         100%W / 98%A        100%W / 98%A [G]    

W1-L4 (World 1: The Thornwood Level 4: Sunless Ruins) | startCrystals 205 | balance E 0.4 / N 0.4 / H 0.44 / X 0.4
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 91%A [G]    100%W / 99%A        100%W / 100%A       100%W / 100%A       
Normal   80%W / 78%A         100%W / 98%A [G]    100%W / 99%A        100%W / 100%A       
Hard     40%W / 26%A         70%W / 43%A         100%W / 94%A [G]    100%W / 100%A       
Expert   0%W / 0%A           90%W / 55%A         100%W / 77%A        100%W / 88%A [Y]    

W1-L5 (World 1: The Thornwood Level 5: Thornking's Heart) | startCrystals 440 | balance E 0.4 / N 0.4 / H 0.45 / X 0.4
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     90%W / 81%A [Y]     100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   100%W / 93%A        100%W / 100%A [G]   100%W / 100%A       100%W / 100%A       
Hard     20%W / 14%A         60%W / 56%A         90%W / 79%A [Y]     100%W / 100%A       
Expert   30%W / 14%A         90%W / 71%A         70%W / 45%A         100%W / 95%A [G]    

W2-L1 (World 2: The Sunken Foundry Level 1: Ashgate Outpost) | startCrystals 225 | balance E 0.25 / N 0.25 / H 0.25 / X 0.25
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 100%A [G]   100%W / 93%A        100%W / 100%A       100%W / 100%A       
Normal   100%W / 95%A        100%W / 99%A [G]    100%W / 100%A       100%W / 100%A       
Hard     60%W / 57%A         100%W / 90%A        100%W / 100%A [G]   100%W / 100%A       
Expert   100%W / 78%A        100%W / 97%A        100%W / 99%A        100%W / 100%A [G]   

W2-L2 (World 2: The Sunken Foundry Level 2: Smelter Causeway) | startCrystals 245 | balance E 0.25 / N 0.25 / H 0.25 / X 0.25
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 90%A [G]    100%W / 96%A        100%W / 100%A       100%W / 100%A       
Normal   100%W / 97%A        100%W / 100%A [G]   100%W / 100%A       100%W / 100%A       
Hard     100%W / 80%A        100%W / 88%A        100%W / 96%A [G]    100%W / 99%A        
Expert   50%W / 46%A         100%W / 80%A        100%W / 97%A        100%W / 100%A [G]   

W2-L3 (World 2: The Sunken Foundry Level 3: Ironrift Crossing) | startCrystals 255 | balance E 0.25 / N 0.25 / H 0.25 / X 0.25
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 99%A [G]    100%W / 96%A        100%W / 100%A       100%W / 100%A       
Normal   100%W / 99%A        100%W / 99%A [G]    100%W / 100%A       100%W / 100%A       
Hard     90%W / 66%A         100%W / 92%A        100%W / 99%A [G]    100%W / 100%A       
Expert   40%W / 33%A         90%W / 72%A         100%W / 100%A       100%W / 100%A [G]   

W2-L4 (World 2: The Sunken Foundry Level 4: Crucible Bastion) | startCrystals 440 | balance E 0.25 / N 0.25 / H 0.25 / X 0.25
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 93%A [G]    100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   100%W / 99%A        100%W / 88%A [Y]    100%W / 100%A       100%W / 100%A       
Hard     10%W / 1%A          70%W / 53%A         100%W / 81%A [Y]    100%W / 100%A       
Expert   10%W / 1%A          10%W / 3%A          100%W / 68%A        100%W / 96%A [G]    

W2-L5 (World 2: The Sunken Foundry Level 5: The Furnace Core) | startCrystals 440 | balance E 0.15 / N 0.25 / H 0.25 / X 0.25
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 99%A [G]    100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   100%W / 97%A        100%W / 98%A [G]    100%W / 100%A       100%W / 100%A       
Hard     40%W / 25%A         100%W / 91%A        100%W / 98%A [G]    100%W / 100%A       
Expert   10%W / 2%A          90%W / 63%A         90%W / 76%A         100%W / 90%A [G]    

W3-L1 (World 3: The Silver Spires Level 1: Dawnbreak Terrace) | startCrystals 520 | balance E 0.58 / N 0.54 / H 0.49 / X 0.43
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     20%W / 17%A [R]     100%W / 93%A        100%W / 99%A        100%W / 100%A       
Normal   0%W / 0%A           40%W / 14%A [R]     100%W / 76%A        100%W / 100%A       
Hard     0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       0%W / 0%A           
Expert   0%W / 0%A           0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       
Suggested changes for red target cells:
  startCrystals: 520, balance: { easy: 0.10, normal: 0.10, hard: 0.20, expert: 0.10 }
  Easy @ Starts at 40% (Too hard): startCrystals 520 -> 520, balance 0.58 -> 0.10 (est 100%W / 100%A Target)
  Normal @ Starts at 60% (Too hard): startCrystals 520 -> 520, balance 0.54 -> 0.10 (est 100%W / 100%A Target)
  Hard @ Starts at 80% (Lost): startCrystals 520 -> 520, balance 0.49 -> 0.20 (est 100%W / 96%A Target)
  Expert @ Starts at 100% (Lost): startCrystals 520 -> 520, balance 0.43 -> 0.10 (est 100%W / 100%A Target)
```

## Run 3: Claude's sim of S-14 plus S-15, World 2 (Nov 28)

Not a pasted run. Claude ran the Studio's own Lab code headlessly (tools/studio-tests/lab_variant.ts) on commit e9698c7. A baseline run of W2-L1 matched Run 2 exactly. Settings tested: Cinder Imp slowResist 0.5 with no fire resist; balance 0.25 on every World 2 level (W2-L5 Easy 0.15); W2-L4 and W2-L5 start with 440 crystals.

Claude's read: every World 2 target cell is green or yellow, none red. Hard and Expert still lose at low reading accuracy, which is intended.

What the experiments showed (all with the real Lab bot):
- Cinder Imp resist change alone (slow 0.5, no fire): almost no change. World 2 Hard and Expert stayed at 0% wins.
- 35% fewer Cinder Imps alone: almost no change.
- Original Cinder Imps with balance 0.25: W2-L1 to W2-L3 all green. So Cinder Imps were the top leak only because they are the most numerous creature. The real cause: World 2 never got the health cut World 1 got (1.0 against World 1's 0.40).
- W2-L4 and W2-L5 at balance 0.40 or 0.25 with their old 265 and 280 start crystals: Hard and Expert still red. At 0.15 they turn green, and at 0.25 with 440 start crystals they turn green. Claude picked 0.25 plus 440, so creatures keep some weight and tower choice still matters.
- The Lab's "Needs wave redesign" notes for W2-L4 and W2-L5 came from its 0.40 suggestion floor (S-16 lowers it to 0.10).

```
Rift Runners Balance Lab Results
Bot: Skilled student (Rally/Meteor/Freeze hero powers + counter-aware buying, 5 word-roll seeds per cell)
Reading model: Starts at column accuracy, +5% after each wave (cap 95%; 100% stays 100%)
W1-L1 targets: Easy (40%): 100%W / 100%A | Normal (60%): 100%W / 100%A | Hard (80%): 100%W / 95%A | Expert (100%): 100%W / 100%A
Markers: [G] Within 10 pts of W1-L1, [Y] Within 20 pts, [R] Beyond 20 pts
Suggestion bounds: startCrystals 1x to 2x, balance 0.40 to 1.20

W2-L1 (World 2: The Sunken Foundry Level 1: Ashgate Outpost) | startCrystals 225 | balance E 0.25 / N 0.25 / H 0.25 / X 0.25
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 100%A [G]   100%W / 93%A        100%W / 100%A       100%W / 100%A       
Normal   100%W / 95%A        100%W / 99%A [G]    100%W / 100%A       100%W / 100%A       
Hard     60%W / 57%A         100%W / 90%A        100%W / 100%A [G]   100%W / 100%A       
Expert   100%W / 78%A        100%W / 97%A        100%W / 99%A        100%W / 100%A [G]   

W2-L2 (World 2: The Sunken Foundry Level 2: Smelter Causeway) | startCrystals 245 | balance E 0.25 / N 0.25 / H 0.25 / X 0.25
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 90%A [G]    100%W / 96%A        100%W / 100%A       100%W / 100%A       
Normal   100%W / 97%A        100%W / 100%A [G]   100%W / 100%A       100%W / 100%A       
Hard     100%W / 80%A        100%W / 88%A        100%W / 96%A [G]    100%W / 99%A        
Expert   50%W / 46%A         100%W / 80%A        100%W / 97%A        100%W / 100%A [G]   

W2-L3 (World 2: The Sunken Foundry Level 3: Ironrift Crossing) | startCrystals 255 | balance E 0.25 / N 0.25 / H 0.25 / X 0.25
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 99%A [G]    100%W / 96%A        100%W / 100%A       100%W / 100%A       
Normal   100%W / 99%A        100%W / 99%A [G]    100%W / 100%A       100%W / 100%A       
Hard     90%W / 66%A         100%W / 92%A        100%W / 99%A [G]    100%W / 100%A       
Expert   40%W / 33%A         90%W / 72%A         100%W / 100%A       100%W / 100%A [G]

W2-L4 (World 2: The Sunken Foundry Level 4: Crucible Bastion) | startCrystals 440 | balance E 0.25 / N 0.25 / H 0.25 / X 0.25
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 93%A [G]    100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   100%W / 99%A        100%W / 88%A [Y]    100%W / 100%A       100%W / 100%A       
Hard     10%W / 1%A          70%W / 53%A         100%W / 81%A [Y]    100%W / 100%A       
Expert   10%W / 1%A          10%W / 3%A          100%W / 68%A        100%W / 96%A [G]    

W2-L5 (World 2: The Sunken Foundry Level 5: The Furnace Core) | startCrystals 440 | balance E 0.15 / N 0.25 / H 0.25 / X 0.25
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 99%A [G]    100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   100%W / 97%A        100%W / 98%A [G]    100%W / 100%A       100%W / 100%A       
Hard     40%W / 25%A         100%W / 91%A        100%W / 98%A [G]    100%W / 100%A       
Expert   10%W / 2%A          90%W / 63%A         90%W / 76%A         100%W / 90%A [G]
```

## Run 2: after S-12, all levels (Nov 28)

Claude's read: W1-L3 all green (Mr. Scott's W1-L3 Hard playtest felt great). W1-L4 Expert yellow, fine. W1-L5 Easy and Hard yellow, but in real play W1-L5 started with 520 crystals, not 440 (bug, S-13), and felt too easy. W1-L2 Normal @ 60% still red at 72% Anchor (S-13 sets 0.80). World 2 and W3-L1 unchanged from Run 1 (no S-12 changes there).

```
Rift Runners Balance Lab Results
Bot: Skilled student (Rally/Meteor/Freeze hero powers + counter-aware buying, 5 word-roll seeds per cell)
Reading model: Starts at column accuracy, +5% after each wave (cap 95%; 100% stays 100%)
W1-L1 targets: Easy (40%): 100%W / 100%A | Normal (60%): 100%W / 100%A | Hard (80%): 100%W / 95%A | Expert (100%): 100%W / 100%A
Markers: [G] Within 10 pts of W1-L1, [Y] Within 20 pts, [R] Beyond 20 pts
Suggestion bounds: startCrystals 1x to 2x, balance 0.40 to 1.20

W1-L1 (World 1: The Thornwood Level 1: Thornwood Edge) | startCrystals 105 | balance 1.0 (default)
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 100%A [G]   100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   100%W / 94%A        100%W / 100%A [G]   100%W / 84%A        100%W / 100%A       
Hard     0%W / 0%A           20%W / 14%A         100%W / 95%A [G]    100%W / 100%A       
Expert   0%W / 0%A           0%W / 0%A           90%W / 67%A         100%W / 100%A [G]   

W1-L2 (World 1: The Thornwood Level 2: Bramble Crossing) | startCrystals 140 | balance E 1 / N 1 / H 0.7 / X 1
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 100%A [G]   100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   100%W / 84%A        100%W / 72%A [R]    100%W / 99%A        100%W / 100%A       
Hard     0%W / 0%A           70%W / 53%A         100%W / 96%A [G]    100%W / 100%A       
Expert   0%W / 0%A           0%W / 0%A           10%W / 10%A         100%W / 80%A [Y]    
Suggested changes for red target cells:
  startCrystals: 140, balance: { easy: 1.00, normal: 0.40, hard: 0.70, expert: 1.00 }
  Normal @ Starts at 60% (Too hard): startCrystals 140 -> 140, balance 1.00 -> 0.40 (est 100%W / 100%A Target)

W1-L3 (World 1: The Thornwood Level 3: Hollow Bridge) | startCrystals 155 | balance E 0.4 / N 0.4 / H 0.4 / X 0.4
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 100%A [G]   100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   100%W / 100%A       100%W / 97%A [G]    100%W / 100%A       100%W / 100%A       
Hard     100%W / 65%A        90%W / 69%A         100%W / 98%A [G]    100%W / 100%A       
Expert   10%W / 3%A          50%W / 33%A         100%W / 98%A        100%W / 98%A [G]    

W1-L4 (World 1: The Thornwood Level 4: Sunless Ruins) | startCrystals 205 | balance E 0.4 / N 0.4 / H 0.44 / X 0.4
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 91%A [G]    100%W / 99%A        100%W / 100%A       100%W / 100%A       
Normal   80%W / 78%A         100%W / 98%A [G]    100%W / 99%A        100%W / 100%A       
Hard     40%W / 26%A         70%W / 43%A         100%W / 94%A [G]    100%W / 100%A       
Expert   0%W / 0%A           90%W / 55%A         100%W / 77%A        100%W / 88%A [Y]    

W1-L5 (World 1: The Thornwood Level 5: Thornking's Heart) | startCrystals 440 | balance E 0.4 / N 0.4 / H 0.45 / X 0.4
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     90%W / 81%A [Y]     100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   100%W / 93%A        100%W / 100%A [G]   100%W / 100%A       100%W / 100%A       
Hard     20%W / 14%A         60%W / 56%A         90%W / 79%A [Y]     100%W / 100%A       
Expert   30%W / 14%A         90%W / 71%A         70%W / 45%A         100%W / 95%A [G]    

W2-L1 (World 2: The Sunken Foundry Level 1: Ashgate Outpost) | startCrystals 225 | balance 1.0 (default)
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     40%W / 29%A [R]     70%W / 61%A         100%W / 99%A        100%W / 100%A       
Normal   0%W / 0%A           20%W / 15%A [R]     100%W / 74%A        100%W / 100%A       
Hard     0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       0%W / 0%A           
Expert   0%W / 0%A           0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       
Suggested changes for red target cells:
  startCrystals: 225, balance: { easy: 0.40, normal: 0.40, hard: 0.40, expert: 0.40 }
  Easy @ Starts at 40% (Too hard): startCrystals 225 -> 225, balance 1.00 -> 0.40 (est 100%W / 98%A Target)
  Normal @ Starts at 60% (Too hard): startCrystals 225 -> 225, balance 1.00 -> 0.40 (est 100%W / 98%A Target)
  Hard @ Starts at 80% (Lost): startCrystals 225 -> 225, balance 1.00 -> 0.40 (est 100%W / 93%A Target)
  Expert @ Starts at 100% (Lost): startCrystals 225 -> 225, balance 1.00 -> 0.40 (est 100%W / 96%A Target)

W2-L2 (World 2: The Sunken Foundry Level 2: Smelter Causeway) | startCrystals 245 | balance 1.0 (default)
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     10%W / 4%A [R]      40%W / 14%A         100%W / 61%A        100%W / 97%A        
Normal   0%W / 0%A           0%W / 0%A [R]       20%W / 3%A          100%W / 93%A        
Hard     0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       0%W / 0%A           
Expert   0%W / 0%A           0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       
Suggested changes for red target cells:
  startCrystals: 490, balance: { easy: 1.00, normal: 0.40, hard: 0.40, expert: 0.40 }
  Easy @ Starts at 40% (Too hard): Needs wave redesign (most leaked: Cinder Imp)
  Normal @ Starts at 60% (Lost): startCrystals 245 -> 340, balance 1.00 -> 0.40 (est 100%W / 97%A Target)
  Hard @ Starts at 80% (Lost): startCrystals 245 -> 490, balance 1.00 -> 0.40 (est 100%W / 93%A Target)
  Expert @ Starts at 100% (Lost): startCrystals 245 -> 420, balance 1.00 -> 0.40 (est 100%W / 93%A Target)

W2-L3 (World 2: The Sunken Foundry Level 3: Ironrift Crossing) | startCrystals 255 | balance 1.0 (default)
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     0%W / 0%A [R]       50%W / 38%A         100%W / 80%A        100%W / 100%A       
Normal   0%W / 0%A           0%W / 0%A [R]       50%W / 40%A         100%W / 93%A        
Hard     0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       0%W / 0%A           
Expert   0%W / 0%A           0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       
Suggested changes for red target cells:
  startCrystals: 510, balance: { easy: 0.48, normal: 0.40, hard: 0.45, expert: 0.40 }
  Easy @ Starts at 40% (Lost): startCrystals 255 -> 255, balance 1.00 -> 0.48 (est 100%W / 100%A Target)
  Normal @ Starts at 60% (Lost): startCrystals 255 -> 255, balance 1.00 -> 0.40 (est 100%W / 100%A Target)
  Hard @ Starts at 80% (Lost): startCrystals 255 -> 510, balance 1.00 -> 0.45 (est 100%W / 93%A Target)
  Expert @ Starts at 100% (Lost): startCrystals 255 -> 340, balance 1.00 -> 0.40 (est 100%W / 91%A Target)

W2-L4 (World 2: The Sunken Foundry Level 4: Crucible Bastion) | startCrystals 265 | balance 1.0 (default)
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     0%W / 0%A [R]       0%W / 0%A           0%W / 0%A           0%W / 0%A           
Normal   0%W / 0%A           0%W / 0%A [R]       0%W / 0%A           0%W / 0%A           
Hard     0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       0%W / 0%A           
Expert   0%W / 0%A           0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       
Suggested changes for red target cells:
  Easy @ Starts at 40% (Lost): Needs wave redesign (most leaked: Shieldbearer)
  Normal @ Starts at 60% (Lost): Needs wave redesign (most leaked: Cinder Imp)
  Hard @ Starts at 80% (Lost): Needs wave redesign (most leaked: Cinder Imp)
  Expert @ Starts at 100% (Lost): Needs wave redesign (most leaked: Cinder Imp)

W2-L5 (World 2: The Sunken Foundry Level 5: The Furnace Core) | startCrystals 280 | balance 1.0 (default)
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     0%W / 0%A [R]       0%W / 0%A           0%W / 0%A           0%W / 0%A           
Normal   0%W / 0%A           0%W / 0%A [R]       0%W / 0%A           0%W / 0%A           
Hard     0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       0%W / 0%A           
Expert   0%W / 0%A           0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       
Suggested changes for red target cells:
  startCrystals: 480, balance: { easy: 1.00, normal: 0.40, hard: 1.00, expert: 1.00 }
  Easy @ Starts at 40% (Lost): Needs wave redesign (most leaked: Cinder Imp)
  Normal @ Starts at 60% (Lost): startCrystals 280 -> 480, balance 1.00 -> 0.40 (est 100%W / 100%A Target)
  Hard @ Starts at 80% (Lost): Needs wave redesign (most leaked: Cinder Imp)
  Expert @ Starts at 100% (Lost): Needs wave redesign (most leaked: Cinder Imp)

W3-L1 (World 3: The Silver Spires Level 1: Dawnbreak Terrace) | startCrystals 520 | balance E 0.58 / N 0.54 / H 0.49 / X 0.43
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     10%W / 10%A [R]     100%W / 83%A        100%W / 99%A        100%W / 98%A        
Normal   0%W / 0%A           40%W / 8%A [R]      100%W / 70%A        100%W / 84%A        
Hard     0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       0%W / 0%A           
Expert   0%W / 0%A           0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       
Suggested changes for red target cells:
  startCrystals: 700, balance: { easy: 0.58, normal: 0.40, hard: 0.49, expert: 0.43 }
  Easy @ Starts at 40% (Too hard): Needs wave redesign (most leaked: Gale Wraith)
  Normal @ Starts at 60% (Too hard): startCrystals 520 -> 700, balance 0.54 -> 0.40 (est 100%W / 96%A Target)
  Hard @ Starts at 80% (Lost): Needs wave redesign (most leaked: Gale Wraith)
  Expert @ Starts at 100% (Lost): Needs wave redesign (most leaked: Cinder Imp)
```

## Run 1: Prompt 6 Lab, all levels (Nov 28, before S-12)

```
Rift Runners Balance Lab Results
Bot: Skilled student (Rally/Meteor/Freeze hero powers + counter-aware buying, 5 word-roll seeds per cell)
Reading model: Starts at column accuracy, +5% after each wave (cap 95%; 100% stays 100%)
W1-L1 targets: Easy (40%): 100%W / 100%A | Normal (60%): 100%W / 100%A | Hard (80%): 100%W / 95%A | Expert (100%): 100%W / 100%A
Markers: [G] Within 10 pts of W1-L1, [Y] Within 20 pts, [R] Beyond 20 pts
Suggestion bounds: startCrystals 1x to 2x, balance 0.40 to 1.20

W1-L1 (World 1: The Thornwood Level 1: Thornwood Edge) | startCrystals 105 | balance 1.0 (default)
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 100%A [G]   100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   100%W / 94%A        100%W / 100%A [G]   100%W / 84%A        100%W / 100%A       
Hard     0%W / 0%A           20%W / 14%A         100%W / 95%A [G]    100%W / 100%A       
Expert   0%W / 0%A           0%W / 0%A           90%W / 67%A         100%W / 100%A [G]   

W1-L2 (World 1: The Thornwood Level 2: Bramble Crossing) | startCrystals 140 | balance 1.0 (default)
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     100%W / 100%A [G]   100%W / 100%A       100%W / 100%A       100%W / 100%A       
Normal   100%W / 84%A        100%W / 72%A [R]    100%W / 99%A        100%W / 100%A       
Hard     0%W / 0%A           0%W / 0%A           30%W / 19%A [R]     100%W / 100%A       
Expert   0%W / 0%A           0%W / 0%A           10%W / 10%A         100%W / 80%A [Y]    
Suggested changes for red target cells:
  startCrystals: 140, balance: { easy: 1.00, normal: 0.40, hard: 0.70, expert: 1.00 }
  Normal @ Starts at 60% (Too hard): startCrystals 140 -> 140, balance 1.00 -> 0.40 (est 100%W / 100%A Target)
  Hard @ Starts at 80% (Too hard): startCrystals 140 -> 140, balance 1.00 -> 0.70 (est 100%W / 97%A Target)

W1-L3 (World 1: The Thornwood Level 3: Hollow Bridge) | startCrystals 155 | balance 1.0 (default)
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     70%W / 54%A [R]     100%W / 99%A        100%W / 99%A        100%W / 100%A       
Normal   0%W / 0%A           90%W / 76%A [R]     100%W / 85%A        100%W / 100%A       
Hard     0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       50%W / 18%A         
Expert   0%W / 0%A           0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       
Suggested changes for red target cells:
  startCrystals: 155, balance: { easy: 0.40, normal: 0.40, hard: 0.40, expert: 0.40 }
  Easy @ Starts at 40% (Too hard): startCrystals 155 -> 155, balance 1.00 -> 0.40 (est 100%W / 100%A Target)
  Normal @ Starts at 60% (Too hard): startCrystals 155 -> 155, balance 1.00 -> 0.40 (est 100%W / 100%A Target)
  Hard @ Starts at 80% (Lost): startCrystals 155 -> 155, balance 1.00 -> 0.40 (est 100%W / 97%A Target)
  Expert @ Starts at 100% (Lost): startCrystals 155 -> 155, balance 1.00 -> 0.40 (est 100%W / 99%A Target)

W1-L4 (World 1: The Thornwood Level 4: Sunless Ruins) | startCrystals 205 | balance 1.0 (default)
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     50%W / 36%A [R]     90%W / 83%A         100%W / 99%A        100%W / 100%A       
Normal   0%W / 0%A           60%W / 35%A [R]     90%W / 71%A         100%W / 100%A       
Hard     0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       30%W / 13%A         
Expert   0%W / 0%A           0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       
Suggested changes for red target cells:
  startCrystals: 205, balance: { easy: 0.40, normal: 0.40, hard: 0.44, expert: 0.40 }
  Easy @ Starts at 40% (Too hard): startCrystals 205 -> 205, balance 1.00 -> 0.40 (est 100%W / 100%A Target)
  Normal @ Starts at 60% (Too hard): startCrystals 205 -> 205, balance 1.00 -> 0.40 (est 100%W / 100%A Target)
  Hard @ Starts at 80% (Lost): startCrystals 205 -> 205, balance 1.00 -> 0.44 (est 100%W / 96%A Target)
  Expert @ Starts at 100% (Lost): startCrystals 205 -> 205, balance 1.00 -> 0.40 (est 100%W / 100%A Target)

W1-L5 (World 1: The Thornwood Level 5: Thornking's Heart) | startCrystals 255 | balance 1.0 (default)
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     20%W / 9%A [R]      100%W / 42%A        100%W / 48%A        100%W / 99%A        
Normal   0%W / 0%A           0%W / 0%A [R]       50%W / 23%A         100%W / 72%A        
Hard     0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       0%W / 0%A           
Expert   0%W / 0%A           0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       
Suggested changes for red target cells:
  startCrystals: 440, balance: { easy: 0.40, normal: 0.40, hard: 0.45, expert: 0.40 }
  Easy @ Starts at 40% (Too hard): startCrystals 255 -> 255, balance 1.00 -> 0.40 (est 100%W / 96%A Target)
  Normal @ Starts at 60% (Lost): startCrystals 255 -> 255, balance 1.00 -> 0.40 (est 100%W / 99%A Target)
  Hard @ Starts at 80% (Lost): startCrystals 255 -> 440, balance 1.00 -> 0.45 (est 100%W / 97%A Target)
  Expert @ Starts at 100% (Lost): startCrystals 255 -> 440, balance 1.00 -> 0.40 (est 100%W / 100%A Target)

W2-L1 (World 2: The Sunken Foundry Level 1: Ashgate Outpost) | startCrystals 225 | balance 1.0 (default)
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     40%W / 29%A [R]     70%W / 61%A         100%W / 99%A        100%W / 100%A       
Normal   0%W / 0%A           20%W / 15%A [R]     100%W / 74%A        100%W / 100%A       
Hard     0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       0%W / 0%A           
Expert   0%W / 0%A           0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       
Suggested changes for red target cells:
  startCrystals: 225, balance: { easy: 0.40, normal: 0.40, hard: 0.40, expert: 0.40 }
  Easy @ Starts at 40% (Too hard): startCrystals 225 -> 225, balance 1.00 -> 0.40 (est 100%W / 98%A Target)
  Normal @ Starts at 60% (Too hard): startCrystals 225 -> 225, balance 1.00 -> 0.40 (est 100%W / 98%A Target)
  Hard @ Starts at 80% (Lost): startCrystals 225 -> 225, balance 1.00 -> 0.40 (est 100%W / 93%A Target)
  Expert @ Starts at 100% (Lost): startCrystals 225 -> 225, balance 1.00 -> 0.40 (est 100%W / 96%A Target)

W2-L2 (World 2: The Sunken Foundry Level 2: Smelter Causeway) | startCrystals 245 | balance 1.0 (default)
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     10%W / 4%A [R]      40%W / 14%A         100%W / 61%A        100%W / 97%A        
Normal   0%W / 0%A           0%W / 0%A [R]       20%W / 3%A          100%W / 93%A        
Hard     0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       0%W / 0%A           
Expert   0%W / 0%A           0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       
Suggested changes for red target cells:
  startCrystals: 490, balance: { easy: 1.00, normal: 0.40, hard: 0.40, expert: 0.40 }
  Easy @ Starts at 40% (Too hard): Needs wave redesign (most leaked: Cinder Imp)
  Normal @ Starts at 60% (Lost): startCrystals 245 -> 340, balance 1.00 -> 0.40 (est 100%W / 97%A Target)
  Hard @ Starts at 80% (Lost): startCrystals 245 -> 490, balance 1.00 -> 0.40 (est 100%W / 93%A Target)
  Expert @ Starts at 100% (Lost): startCrystals 245 -> 420, balance 1.00 -> 0.40 (est 100%W / 93%A Target)

W2-L3 (World 2: The Sunken Foundry Level 3: Ironrift Crossing) | startCrystals 255 | balance 1.0 (default)
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     0%W / 0%A [R]       50%W / 38%A         100%W / 80%A        100%W / 100%A       
Normal   0%W / 0%A           0%W / 0%A [R]       50%W / 40%A         100%W / 93%A        
Hard     0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       0%W / 0%A           
Expert   0%W / 0%A           0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       
Suggested changes for red target cells:
  startCrystals: 510, balance: { easy: 0.48, normal: 0.40, hard: 0.45, expert: 0.40 }
  Easy @ Starts at 40% (Lost): startCrystals 255 -> 255, balance 1.00 -> 0.48 (est 100%W / 100%A Target)
  Normal @ Starts at 60% (Lost): startCrystals 255 -> 255, balance 1.00 -> 0.40 (est 100%W / 100%A Target)
  Hard @ Starts at 80% (Lost): startCrystals 255 -> 510, balance 1.00 -> 0.45 (est 100%W / 93%A Target)
  Expert @ Starts at 100% (Lost): startCrystals 255 -> 340, balance 1.00 -> 0.40 (est 100%W / 91%A Target)

W2-L4 (World 2: The Sunken Foundry Level 4: Crucible Bastion) | startCrystals 265 | balance 1.0 (default)
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     0%W / 0%A [R]       0%W / 0%A           0%W / 0%A           0%W / 0%A           
Normal   0%W / 0%A           0%W / 0%A [R]       0%W / 0%A           0%W / 0%A           
Hard     0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       0%W / 0%A           
Expert   0%W / 0%A           0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       
Suggested changes for red target cells:
  Easy @ Starts at 40% (Lost): Needs wave redesign (most leaked: Shieldbearer)
  Normal @ Starts at 60% (Lost): Needs wave redesign (most leaked: Cinder Imp)
  Hard @ Starts at 80% (Lost): Needs wave redesign (most leaked: Cinder Imp)
  Expert @ Starts at 100% (Lost): Needs wave redesign (most leaked: Cinder Imp)

W2-L5 (World 2: The Sunken Foundry Level 5: The Furnace Core) | startCrystals 280 | balance 1.0 (default)
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     0%W / 0%A [R]       0%W / 0%A           0%W / 0%A           0%W / 0%A           
Normal   0%W / 0%A           0%W / 0%A [R]       0%W / 0%A           0%W / 0%A           
Hard     0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       0%W / 0%A           
Expert   0%W / 0%A           0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       
Suggested changes for red target cells:
  startCrystals: 480, balance: { easy: 1.00, normal: 0.40, hard: 1.00, expert: 1.00 }
  Easy @ Starts at 40% (Lost): Needs wave redesign (most leaked: Cinder Imp)
  Normal @ Starts at 60% (Lost): startCrystals 280 -> 480, balance 1.00 -> 0.40 (est 100%W / 100%A Target)
  Hard @ Starts at 80% (Lost): Needs wave redesign (most leaked: Cinder Imp)
  Expert @ Starts at 100% (Lost): Needs wave redesign (most leaked: Cinder Imp)

W3-L1 (World 3: The Silver Spires Level 1: Dawnbreak Terrace) | startCrystals 520 | balance E 0.58 / N 0.54 / H 0.49 / X 0.43
Diff     Starts at 40%       Starts at 60%       Starts at 80%       Starts at 100%      
-----------------------------------------------------------------------------------------
Easy     10%W / 10%A [R]     100%W / 83%A        100%W / 99%A        100%W / 98%A        
Normal   0%W / 0%A           40%W / 8%A [R]      100%W / 70%A        100%W / 84%A        
Hard     0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       0%W / 0%A           
Expert   0%W / 0%A           0%W / 0%A           0%W / 0%A           0%W / 0%A [R]       
Suggested changes for red target cells:
  startCrystals: 700, balance: { easy: 0.58, normal: 0.40, hard: 0.49, expert: 0.43 }
  Easy @ Starts at 40% (Too hard): Needs wave redesign (most leaked: Gale Wraith)
  Normal @ Starts at 60% (Too hard): startCrystals 520 -> 700, balance 0.54 -> 0.40 (est 100%W / 96%A Target)
  Hard @ Starts at 80% (Lost): Needs wave redesign (most leaked: Gale Wraith)
  Expert @ Starts at 100% (Lost): Needs wave redesign (most leaked: Cinder Imp)
```
