# Balance Lab Results

## Mr. Scott's wins (screenshots for the Lab robot)

### W3-L1 Dawnbreak Terrace, Hard, Nov 29: lost (in Wave 2)

End of Wave 1: Anchor 13/20 (7 lost), 60 crystals. Build: Rail Turret beside the Rift (upgraded), Archer Tower at the middle bend.

Second try: Rail Turret moved further down the first stretch, Archer inside the bend covering two passes. End of Wave 1: Anchor 16/20 (4 lost), 78 crystals. Lost in Wave 2 again.

Third try: Archer moved back inside the bend (covers more of the trail). Anchor 20/20 through Wave 3, 18/20 after Waves 4 and 5, lost in the Final Wave. Build: Rail Turret on the first stretch, second Rail at the top of the bend (Wave 2), Archers by the Anchor (two by Wave 3, a third at the far bend by Wave 4), third and fourth Rails near the Rift (Wave 4), Tesla Spire and Gravity Snare at the inner bend (Wave 5), fifth Rail at the far bend before the Final Wave with 393 crystals. Used Rally once before the Final Wave.

Read after try 3: with a Rail-heavy layout the wall moves from Wave 1 to the Final Wave. Waves 1 to 5 can be held almost clean; the Final Wave (18 Gale Wraiths, 13 Shieldbearers, 8 Weavers, 16 Shriekers, 6 Brutes, 7 Splitters, 26 Cinder Imps) is a big jump from Wave 6. Three losses so far fits the Hard tries-to-win target (3 to 5), so the fix is a gentler Final Wave on Hard (and a softer Wave 1 for students who open with Archers), with the rest of the level kept.

Tries 4 to 7 (Nov 29): about four more tries, no win. Seven losses in all, past the Hard target of 3 to 5 tries, from the player the Lab robot is modeled on. Verdict: W3-L1 Hard is not winnable as it stands for a strong player; the Final Wave is the main wall.

Claude's read: Wave 1 opens with 6 Gale Wraiths. They are fast (1.57), cost 2 Anchor each, shrug off a quarter of arrow damage and half of Tesla damage, so an Archer opening leaks them. The Lab agrees (Hard 50%W / 38%A, most leaked Gale Wraith; ramp target 89). Verdict: W3-L1 Hard is too hard, and the wall is Wave 1. The rebalance after S-26 fixes it, starting with fewer or slower Gale Wraiths in Wave 1 on Hard so a student has time to learn the counter.

### W1-L4 Sunless Ruins (map identified from screenshots), Hard, Nov 29: win with Anchor 19/20

Fluent between waves, building during waves. Lost 1 Anchor in Wave 1, then nothing. Hero powers charged and never used. Went into the Bonus Surge with 418 crystals.

Build by wave (end-of-wave screenshots):
- Wave 1: Stone Golem and Spike Pit together on the trail at the first bend; Ember Cannon on the stone circle beside them.
- Wave 2: Archer Tower beside the Rift, upgraded to Volley Tower.
- Wave 3: second Archer below it along the first stretch; second Ember on the far side of the Rift.
- Wave 4: third Archer, continuing the line down the first stretch.
- Final Wave: third Ember at the bottom of the Archer line, beside the Golem.
- Bonus: fourth Archer in the line.

Strategy for the robot: same kill box idea. Everything sits along the first quarter of the trail, from the Rift down to the first bend, with the Golem and Spike Pit holding creatures where every tower reaches. The back half of the map is never used.

Claude's read: the ramp target for W1-L4 Hard is 87.5% Anchor; he got 95% (19/20), and the Lab got 93%. Both say a little too easy (yellow). Two wins in a row without hero powers is a pattern: the powers are not needed on these levels.

### W2-L5 The Furnace Core, Expert, Nov 29: flawless win (Anchor 20/20)

Played with Fluent between waves, building during waves. No creature crossed the first bridge or reached the Golem. Hero powers were charged from Wave 2 on and never used.

Build by wave (from his screenshots):
- Wave 1: Tesla Spire on the pad beside the Rift (already level 3), Rail Turret on the first pad past the bridge.
- Wave 2: Tesla to Storm Conduit. Ember Cannon on the pad at the Rift.
- Wave 3: Stone Golem on the trail beside the Rail.
- Wave 4: second Tesla (Storm Conduit) and second Rail on the pads right after the Rail, where the trail starts to wind.
- Wave 5: Ember Cannon to Inferno Mortar; second Ember beside the first Rail.
- Final Wave: third Tesla behind the cluster, going to a specialty.

Strategy for the robot: a kill box at the mouth of the bridge. Every defender sits around the first 15% of the trail; the rest of the map is never used. Teslas (chain hits) plus Rails at the choke, the Golem holding them there, Ember behind.

Claude's read: the Lab's best plan on this cell is 100%W / 92%A, and the ramp target is 78.5, so the Lab already calls W2-L5 Expert too easy. A no-loss win without hero powers confirms it. The rebalance after S-26 should fix it. The bridge kill box is the same pattern his son used, so the robot must try it on every level (S-23 opening template 3c covers the first 45% of the trail; check after S-26 that it finds this build).

## Losing is part of the fun (Mr. Scott, November 29, 2026)

Winning every time is boring; losing, then figuring out how to win, is the fun part. The ramp below grades the robot's best plans (a student who has figured the level out). Add a second measure: the share of all plans the robot tried that won, as a stand-in for a student's first try. Proposed tries until a first win: Easy 1 to 2, Normal 2 to 3, Hard 3 to 5, Expert 8 to 12 (W3-L2 Expert took Mr. Scott 10 to 12). Exact "any plan wins" targets get set from W3-L2 Expert once the Lab reports it (bot.ts already counts totalWins over allEvaluated; Copy results does not show it). Tries table OK'd by Mr. Scott. Measurement call (Claude, S-26): "any plan wins" uses the robot's 200 random plans per cell (bot.ts winRateRandom). The refined plans are tweaks of the best plans and would make first tries look too easy. S-26 grades it against the ranges below until W3-L2 Expert gives real numbers.

Feel per difficulty (Mr. Scott): Easy, just about any plan works if you play; Normal, a little strategy; Hard, a good strategy but a little forgiving; Expert, bring your A game. Claude's numbers for the share of all robot plans that win: Easy 75 to 90%, Normal 40 to 60%, Hard 15 to 30%, Expert 2 to 10%. Early levels sit at the top of each range, World 8 at the bottom. The best plan must still win on every level, with its Anchor on the ramp below.

## Difficulty ramp (proposed by Claude, OK'd by Mr. Scott November 29, 2026; Lab prompt S-26)

40 levels (8 worlds, 5 levels each in the Studio). Target is the Lab robot's average Anchor left; the robot should still win 90 to 100% of games on every difficulty. Lower Anchor means harder.

- Sawtooth: each level in a world is a bit harder; each new world starts easier than the last world's Level 5 but harder than its Level 1.
- Easy: flat, 95% on every level (green 90 to 100).
- Normal: starts 95, minus 0.5 per level and 0.5 per world (World 8 Level 5: 89.5).
- Hard: starts 92, minus 1.5 per level and 1.5 per world (W8-L5: 75.5).
- Expert: starts 86, minus 1.5 per level and 1.5 per world, kept between 70 and 85 so every Expert level stays about as hard as W3-L2 (Mr. Scott's Expert decision). W1-L1: 85; W3-L2: 81.5, near today's 78; W8-L5: 70.
- Grades: green within 5 points of the level's target, yellow within 10, red beyond, or under 90% wins.

S-23 run graded against the ramp (tools/studio-tests/regrade_ramp.py):

```

W1-L1
  Easy    100%W  100%A  target  95.0  [G] 
  Normal  100%W  100%A  target  95.0  [G] 
  Hard     90%W   85%A  target  92.0  [Y] too hard
  Expert  100%W   95%A  target  86.0  [Y] too easy

W1-L2
  Easy    100%W  100%A  target  95.0  [G] 
  Normal  100%W   93%A  target  94.5  [G] 
  Hard    100%W   96%A  target  90.5  [Y] too easy
  Expert  100%W   99%A  target  84.5  [R] too easy

W1-L3
  Easy    100%W   97%A  target  95.0  [G] 
  Normal  100%W  100%A  target  94.0  [Y] too easy
  Hard    100%W   99%A  target  89.0  [Y] too easy
  Expert  100%W   92%A  target  83.0  [Y] too easy

W1-L4
  Easy    100%W   96%A  target  95.0  [G] 
  Normal  100%W   93%A  target  93.5  [G] 
  Hard    100%W   93%A  target  87.5  [Y] too easy
  Expert  100%W  100%A  target  81.5  [R] too easy

W1-L5
  Easy    100%W  100%A  target  95.0  [G] 
  Normal  100%W  100%A  target  93.0  [Y] too easy
  Hard    100%W   86%A  target  86.0  [G] 
  Expert  100%W   99%A  target  80.0  [R] too easy

W2-L1
  Easy    100%W  100%A  target  95.0  [G] 
  Normal  100%W  100%A  target  94.5  [Y] too easy
  Hard    100%W   99%A  target  90.5  [Y] too easy
  Expert  100%W  100%A  target  84.5  [R] too easy

W2-L2
  Easy    100%W   96%A  target  95.0  [G] 
  Normal  100%W   99%A  target  94.0  [G] 
  Hard    100%W   99%A  target  89.0  [Y] too easy
  Expert  100%W   99%A  target  83.0  [R] too easy

W2-L3
  Easy    100%W  100%A  target  95.0  [G] 
  Normal  100%W   97%A  target  93.5  [G] 
  Hard    100%W  100%A  target  87.5  [R] too easy
  Expert  100%W   99%A  target  81.5  [R] too easy

W2-L4
  Easy    100%W  100%A  target  95.0  [G] 
  Normal  100%W  100%A  target  93.0  [Y] too easy
  Hard    100%W   98%A  target  86.0  [R] too easy
  Expert  100%W   99%A  target  80.0  [R] too easy

W2-L5
  Easy    100%W   99%A  target  95.0  [G] 
  Normal  100%W  100%A  target  92.5  [Y] too easy
  Hard    100%W   99%A  target  84.5  [R] too easy
  Expert  100%W   92%A  target  78.5  [R] too easy

W3-L1
  Easy    100%W   98%A  target  95.0  [G] 
  Normal  100%W   99%A  target  94.0  [G] 
  Hard     50%W   38%A  target  89.0  [R] too hard (wins under 90%)
  Expert   80%W   56%A  target  83.0  [R] too hard (wins under 90%)

W3-L2
  Easy     50%W   50%A  target  95.0  [R] too hard (wins under 90%)
  Normal  100%W   90%A  target  93.5  [G] 
  Hard     50%W   36%A  target  87.5  [R] too hard (wins under 90%)
  Expert  100%W   78%A  target  81.5  [G] 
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
