# Balance Lab results, Dec 2 2026 (for the wave redesign)

Use this file to start the wave redesign chat.

- The full run below was made after S-43 (W2-L4 Normal 0.51).
- W1-L4 changed after that run. Its current result (Hard 0.60) is in the section at the bottom and replaces the W1-L4 section of the full run.
- Decision (Mr. Scott, Dec 2): W1-L4 Hard stays at 0.60 until its Rift Splitter waves are redesigned. Tries at 0.63, 0.57 and 0.60 swung too much to tune it by balance alone.

## Cells to redesign

- Hard: W1-L4 (Rift Splitter), W1-L2 (Bramble Stalker)
- Expert: W1-L3, W1-L5, W2-L1, W2-L2, W2-L3, W2-L4, W2-L5, W3-L1

## Full run (after S-43)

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

W1-L4 (World 1: The Thornwood Level 4: Sunless Ruins) | startCrystals 205 | balance E 0.55 / N 0.75 / H 0.63 / X 0.65
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 91%A [G] any 98% [G]      100%W / 99%A                      100%W / 100%A                     100%W / 100%A                     
Normal   100%W / 87%A                      100%W / 87%A [Y] any 61% [G]      100%W / 88%A                      100%W / 100%A                     
Hard     0%W / 0%A                         50%W / 28%A                       90%W / 74%A [R] any 45% [G]       100%W / 99%A                      
Expert   0%W / 0%A                         0%W / 0%A                         30%W / 12%A                       100%W / 89%A [Y] any 32% [Y]      
  Easy target 95.0% Anchor (got 91%, G) | any plan wins target 93.8% (got 98%, G)
  Normal target 93.5% Anchor (got 87%, Y) | any plan wins target 63.8% (got 61%, G)
  Hard target 87.5% Anchor (got 74%, R) | any plan wins target 48.9% (got 45%, G)
  Expert target 81.5% Anchor (got 89%, Y) | any plan wins target 26.5% (got 32%, Y)

W1-L5 (World 1: The Thornwood Level 5: Thornking's Heart) | startCrystals 440 | balance E 0.6 / N 0.7 / H 0.48 / X 0.55
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 100%A [G] any 98% [G]     90%W / 90%A                       100%W / 100%A                     100%W / 100%A                     
Normal   90%W / 81%A                       100%W / 99%A [Y] any 73% [G]      100%W / 100%A                     100%W / 100%A                     
Hard     50%W / 40%A                       70%W / 51%A                       100%W / 89%A [G] any 49% [G]      100%W / 100%A                     
Expert   0%W / 0%A                         0%W / 0%A                         30%W / 17%A                       90%W / 74%A [Y] any 41% [R]       
  Easy target 95.0% Anchor (got 100%, G) | any plan wins target 93.5% (got 98%, G)
  Normal target 93.0% Anchor (got 99%, Y) | any plan wins target 63.5% (got 73%, G)
  Hard target 86.0% Anchor (got 89%, G) | any plan wins target 48.6% (got 49%, G)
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

W2-L4 (World 2: The Sunken Foundry Level 4: Crucible Bastion) | startCrystals 440 | balance E 0.35 / N 0.51 / H 0.3 / X 0.4
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 89%A [Y] any 93% [G]      100%W / 100%A                     100%W / 100%A                     100%W / 100%A                     
Normal   100%W / 82%A                      100%W / 91%A [G] any 73% [Y]      100%W / 98%A                      100%W / 98%A                      
Hard     20%W / 7%A                        80%W / 51%A                       100%W / 96%A [Y] any 56% [G]      100%W / 99%A                      
Expert   0%W / 0%A                         0%W / 0%A                         40%W / 21%A                       90%W / 58%A [R] any 25% [G]       
  Easy target 95.0% Anchor (got 89%, Y) | any plan wins target 91.9% (got 93%, G)
  Normal target 93.0% Anchor (got 91%, G) | any plan wins target 61.9% (got 73%, Y)
  Hard target 86.0% Anchor (got 96%, Y) | any plan wins target 47.1% (got 56%, G)
  Expert target 80.0% Anchor (got 58%, R) | any plan wins target 25.8% (got 25%, G)

W2-L5 (World 2: The Sunken Foundry Level 5: The Furnace Core) | startCrystals 440 | balance E 0.4 / N 0.56 / H 0.3 / X 0.35
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 99%A [G] any 93% [G]      100%W / 100%A                     100%W / 99%A                      100%W / 100%A                     
Normal   100%W / 67%A                      100%W / 97%A [G] any 47% [Y]      100%W / 99%A                      100%W / 97%A                      
Hard     40%W / 15%A                       90%W / 63%A                       100%W / 77%A [Y] any 56% [G]      100%W / 77%A                      
Expert   0%W / 0%A                         10%W / 1%A                        20%W / 11%A                       80%W / 68%A [R] any 34% [R]       
  Easy target 95.0% Anchor (got 99%, G) | any plan wins target 91.5% (got 93%, G)
  Normal target 92.5% Anchor (got 97%, G) | any plan wins target 61.5% (got 47%, Y)
  Hard target 84.5% Anchor (got 77%, Y) | any plan wins target 46.8% (got 56%, G)
  Expert target 78.5% Anchor (got 68%, R) | any plan wins target 25.6% (got 34%, R)
Suggested changes for red target cells:
  Expert @ Starts at 100% (Too hard): Needs wave redesign (most leaked: Cinder Imp)

W3-L1 (World 3: The Silver Spires Level 1: Dawnbreak Terrace) | startCrystals 520 | balance E 0.35 / N 0.44 / H 0.3 / X 0.4
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 100%A [G] any 88% [G]     100%W / 100%A                     100%W / 100%A                     100%W / 100%A                     
Normal   80%W / 80%A                       100%W / 99%A [G] any 59% [G]      100%W / 95%A                      100%W / 100%A                     
Hard     70%W / 59%A                       100%W / 92%A                      100%W / 100%A [R] any 37% [G]     100%W / 100%A                     
Expert   0%W / 0%A                         30%W / 20%A                       100%W / 74%A                      100%W / 95%A [R] any 21% [Y]      
  Easy target 95.0% Anchor (got 100%, G) | any plan wins target 91.2% (got 88%, G)
  Normal target 94.0% Anchor (got 99%, G) | any plan wins target 61.2% (got 59%, G)
  Hard target 89.0% Anchor (got 100%, R) | any plan wins target 46.4% (got 37%, G)
  Expert target 83.0% Anchor (got 95%, R) | any plan wins target 25.5% (got 21%, Y)

W3-L2 (World 3: The Silver Spires Level 2: Stonewatch Pass) | startCrystals 520 | balance E 0.2 / N 0.45 / H 0.3 / X 0.43
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%                    
-------------------------------------------------------------------------------------------------------------------------------------------------
Easy     100%W / 96%A [G] any 96% [G]      100%W / 100%A                     100%W / 100%A                     100%W / 100%A                     
Normal   80%W / 70%A                       100%W / 100%A [Y] any 60% [G]     100%W / 97%A                      100%W / 100%A                     
Hard     60%W / 40%A                       100%W / 99%A                      90%W / 82%A [Y] any 54% [G]       100%W / 100%A                     
Expert   0%W / 0%A                         10%W / 5%A                        30%W / 21%A                       100%W / 78%A [G] any 22% [G]      
  Easy target 95.0% Anchor (got 96%, G) | any plan wins target 90.8% (got 96%, G)
  Normal target 93.5% Anchor (got 100%, Y) | any plan wins target 60.8% (got 60%, G)
  Hard target 87.5% Anchor (got 82%, Y) | any plan wins target 46.1% (got 54%, G)
  Expert target 81.5% Anchor (got 78%, G) | any plan wins target 25.3% (got 22%, G)```

## W1-L4 current result (Hard 0.60, after S-45)

```
W1-L4 (World 1: The Thornwood Level 4: Sunless Ruins) | startCrystals 205 | balance E 0.55 / N 0.75 / H 0.6 / X 0.65
Diff     Starts at 40%                     Starts at 60%                     Starts at 80%                     Starts at 100%
Easy     100%W / 91%A [G] any 98% [G]      100%W / 99%A                      100%W / 100%A                     100%W / 100%A
Normal   100%W / 87%A                      100%W / 87%A [Y] any 61% [G]      100%W / 88%A                      100%W / 100%A
Hard     0%W / 0%A                         90%W / 58%A                       80%W / 64%A [R] any 58% [G]       100%W / 99%A
Expert   0%W / 0%A                         0%W / 0%A                         30%W / 12%A                       100%W / 89%A [Y] any 32% [Y]
  Hard target 87.5% Anchor (got 64%, R) | any plan wins target 48.9% (got 58%, G)
  Suggested: Hard @ Starts at 80% (Too hard): Needs wave redesign (most leaked: Rift Splitter)

Earlier W1-L4 Hard tries: 0.63 = 74% Anchor (R), any 45% (G); 0.57 = 83% Anchor (G), any 71% (R).
```
