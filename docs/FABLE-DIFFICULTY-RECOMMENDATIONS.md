# Fable Review: Setting Difficulty From What We Measure

Written by Claude Fable on December 12, 2026, answering `docs/FABLE-DIFFICULTY.md`. Studio read at db7252d (new ground) and da28daf (old ground). No game code was changed. All numbers below come from runs I made myself or from the 152 saved runs.

## 1. The short answer

- The robot can win Furnace Core Expert at 0.22. Its best plan wins 80% of runs. The **score** reads zero because of how the score is built, so the score and Mr. Scott disagree, while the robot's play and Mr. Scott mostly agree.
- The robot also has one real flaw: on two tight maps (Ironrift Crossing and The Furnace Core) almost half of its tower spots sit on ground that reaches no road.
- **Do not ship S-192.** Keep today's health everywhere for now.
- Use Mr. Scott's plan: pin Expert to his two approved levels, then step Hard, Normal and Easy down from Expert. Section 3 gives the numbers.
- Fix the robot's spot list and replace the mix score before any new level is tuned.

## 2. Findings

### A. The mix score has a cliff in it (very sure)

The "good plan" is the plan ranked at the 75% mark of every plan the robot tried. If fewer than 1 in 4 of those plans win, the good plan is a losing plan and scores 0. If more than 1 in 4 win, it scores near 100. A small health change flips it.

Furnace Core Expert on the new ground, 4 Lab seeds, shipped robot:

| Health | Mix score | Share of all plans that win | Best plan wins / Anchor left |
|---|---|---|---|
| 0.16 | 1.10 | 49% | 100 / 100 |
| 0.175 (S-192) | 0.96 | 44% | 100 / 95 |
| 0.19 | 0.75 | 36% | 100 / 90 |
| 0.20 | 0.34 | 27% | 100 / 85 |
| 0.21 | 0.23 | 20% | 100 / 62 |
| **0.22 (approved)** | **0.00** | 10% | 80 / 33 |
| 0.235 | 0.00 | 3% | 10 / 4 |

The mix score falls from 0.75 to 0 across a 16% health change. The middle column falls smoothly. At 0.175 the best plan wins every run with 95% of the Anchor left, which is far easier than what Mr. Scott approved.

The same cliff hit Crucible Bastion Expert (score 0.01, best plan still 100 / 93) and The Mirror Shoals Expert (score 0.01, best plan 100 / 84). In the saved runs, the Hard and Expert moves come mostly from the good plan part; the Easy and Normal moves come mostly from the random plan part.

### B. The robot wastes spots on dead ground on two maps (very sure)

When the rings find fewer than 30 spots, the robot adds a 20 px grid scan. The scan fills the list in reading order (top left first) and takes ground that reaches no road.

| Map | Robot tower spots | Spots that reach no road | Useful spots a person has |
|---|---|---|---|
| Ironrift Crossing (W2-L3) | 35 | 15 | 46 |
| The Furnace Core (W2-L5) | 34 | 14 | 32 |
| The other 17 maps | 25 to 35 | 0 to 2 | 36 to 206 |

The rune pads on Furnace Core work: 11 of 12 are in the robot's list, and its best plan builds on them. The pads are cleared as a suspect.

I tested a repaired spot list on a scratch copy (6 px scan, best road reach first, dead ground dropped). Ironrift Crossing then scored the same as before the ground fix on all four difficulties (old 1.96, 1.58, 0.76, 0.95; repaired 1.97, 1.59, 0.75, 0.99). **All four Ironrift cuts in S-192 came from the robot flaw.**

### C. Furnace Core really did get tighter (sure)

With the repaired spots, Furnace Core recovered only part of the way: Easy random plans win 46% (was 69% on the old ground), Normal 6% (was 22%). The old ground let towers stand 50 px from the road in tight groups; the new ground has 22 useful spots near the road. Expert is still winnable and approved. Normal and Easy have not been played and may now be too hard for a student who reads well but picks towers casually.

### D. The two approved Expert levels are far apart on the robot's scale (sure)

| Approved Expert level | Share of all plans that win | Best plan | Health headroom before the robot's best plan starts losing |
|---|---|---|---|
| The Furnace Core 0.22 | 7 to 10% | 80 / 33 | about 4% |
| Mistveil Gorge 0.213 | 45 to 50% | 100 / 98 | about 35% |

Both felt right, with several attempts each. So "feels right" covers a wide robot range, or people handle Mistveil's challenge worse than the robot does. Two plays cannot settle which. Counting attempts will (Section 5).

### E. The score is noisy on Hard and Expert (sure)

I reran 7 cells with four different Lab seeds, same health, same ground. Three moved by more than the 0.06 tolerance: Sunless Ruins Expert 1.02 to 0.74, Mistveil Gorge Expert 0.94 to 1.05, Hollow Bridge Normal 1.49 to 1.42. The saved runs show a 1% health change moves the Expert score by 0.03 (typical) to 0.50 (at a cliff). The 0.06 tolerance is tighter than the noise. Twenty of the 39 moves in S-192 are 8% or smaller and sit inside that noise.

### F. Where the pieces of the score carry signal (sure)

- Random plans win: useful on Easy (59 to 99%) and Normal (22 to 83%). Near zero on Expert (12 of 19 levels at 10% or less), so it says little there.
- Best plan: 100% wins on almost every cell. Useful only as a floor ("can this be won at all").
- Share of all plans that win: moves smoothly with health on every difficulty I swept. This is the best single number.
- Four levels score Hard as harder than Expert for the robot (Mistveil Gorge 22 against 45, The Silver Crown, Stormspire Keep, Saltglass Shore). Hard may be out of step with Expert there.

### G. Other suspects

- The spot cap (35 per map): the robot's best 16 spots have 74 to 92% of the road reach of the best 16 a person could pick. A small handicap on every map, fairly even, so it does not explain the disagreement. Fairly sure.
- Water closed on The Mirror Shoals: a real ground change. The repaired robot scores it the same as the shipped robot (Easy random plans 62% down to 33%). Sure.
- Selling, rebuilding and learning across attempts: not tested. The robot does none of these.

## 3. The method

Mr. Scott's idea, made checkable: **Expert is the anchor. People set it. The robot carries it to other levels and steps the other difficulties down.**

**Step 1. Repair the robot (one prompt, prewritten code).**
- Spot list: fine scan, best road reach first, no spot that reaches no road.
- Report the share of all plans that win ("winning plans") next to random plans win and best plan.
- Retire the mix score and the 75% mark plan.
- Use 8 Lab seeds on Hard and Expert.

**Step 2. Pin Expert to the two approved levels.**
Winning plans on Expert should land between Furnace Core (10%) and Mistveil Gorge (45%), aiming at 25 to 30%. The best plan must win at least 80% of runs. A rough rule from both sweeps: 1% more health takes away about 1 point of winning plans.

**Step 3. Step the other difficulties down from Expert.**

| Difficulty | Winning plans target | Also required |
|---|---|---|
| Expert | 25 to 30% (10 to 45 allowed) | best plan wins 80% or more |
| Hard | 40 to 50%, always above that level's Expert | best plan wins 95% or more |
| Normal | 60 to 70% | random plans win 30% or more |
| Easy | 85 to 95% | random plans win 70% or more |

Today's middle values are 42, 44, 67 and 90, so this keeps the shape Mr. Scott has been playing and fixes Hard where it has slipped under Expert.

**Step 4. Change health only for a real difference.** A cell moves when it is outside its range by more than 10 points on 8 seeds. Smaller gaps are noise.

**Step 5. Play locks it.** A played and approved cell is never moved by the robot on the same ground. Per level, before health is locked: one Expert play and one Normal play, three lines back each (attempts until the first win, Anchor left, how it felt). Targets: Expert first win on try 2 to 5; Normal a win on try 1 or 2. This fits stage 8 of the level workflow as it stands. (Dec 13: Mr. Scott dropped the three lines; he reports only problems.)

**What would change this plan:**
- If attempt counts show Mistveil won in 2 tries and Furnace Core in 6, narrow the Expert range toward Furnace Core (10 to 25%).
- If a level with the repaired robot shows winning plans under 5% and people still win in 3 tries, the robot's plan search is the limit there. Set that level's Hard and Expert by play alone.
- If Normal plays keep feeling hard at 60 to 70%, raise the Normal and Easy targets.

## 4. The cells

**S-192: ship none of it.** Today's health stays on all 76 cells until the robot is repaired.

| Cells | S-192 wanted | Call | Why |
|---|---|---|---|
| Furnace Core Expert, Mistveil Gorge Expert | cut 20%, hold | **Locked** | Played and approved |
| Ironrift Crossing, all four | cut 3 to 27% | Hold | Robot flaw (finding B) |
| Thornking's Heart Easy; Mistveil Gorge Easy, Normal | cut 27%; raise 10 to 13% | Hold | Back to the old score with the repaired robot |
| Crucible Bastion Expert, Mirror Shoals Expert | cut 10%, 17% | Hold | Score cliff; best plan still wins 100% |
| The 20 cells moving 8% or less | small moves | Hold | Inside the noise |
| Furnace Core Normal, Easy | cut 28%, 27% | **Play first** | Really tighter. If Normal feels too hard, try about 0.27 (Normal) and 0.15 (Easy) |
| Mirror Shoals Normal, Easy | cut 41%, 54% | **Play** | Water closed; random plans fell by almost half. S-192's cuts look too deep |
| Siren Reef Normal, Easy | cut 14%, 28% | Play if time | Smaller drop of the same kind |
| Dawnbreak Terrace Expert | cut 7% | Play | Best plan now wins 60 to 75%; may be past Furnace Core |
| Furnace Core Hard | cut 21% | Hold, play later | Winning plans 15%, harder than its own Expert range |

**Play order for Mr. Scott:**
1. The Furnace Core, Normal
2. The Mirror Shoals, Normal
3. Dawnbreak Terrace, Expert
4. The Furnace Core, Easy
5. The Mirror Shoals, Easy
6. Siren Reef, Normal

**Expert against the two anchors (repaired robot, today's health, 4 seeds, rough):**

| Winning plans | Levels | Meaning |
|---|---|---|
| 7 to 11% | Furnace Core, Dawnbreak Terrace | At the hard edge |
| 21 to 34% | Crucible Bastion, Mirror Shoals, Stonewatch Pass, Skyreach Bridge, Siren Reef | In the target |
| 40 to 52% | Ironrift Crossing, Saltglass Shore, Silver Crown, Mistveil Gorge, Smelter Causeway, Hollow Bridge, Thornking's Heart, Sunless Ruins, Stormspire Keep | Mistveil's level; a raise of 10 to 20% would bring them to the target |
| 56 to 75% | Thornwood Edge, Bramble Crossing, Ashgate Outpost | Easier than both anchors (first levels of Worlds 1 and 2) |

These are first guesses. Exact health comes from the repaired robot on 8 seeds, and from play.

## 5. What I could not check

- **A person's play.** I ran only the robot. The whole method rests on two Expert plays. Please count attempts from now on: tries until the first win, and the Anchor left.
- **Easy, Normal and Hard since the ground fix.** Nobody has played them. The play order above covers the riskiest ones.
- **The real mic and a Chromebook.** The robot reads at a set accuracy with no delay. A student on the mic earns crystals more slowly, which makes every level harder than the robot sees.
- **The repaired spot list inside the Studio.** I tested it on a scratch copy only. Claude should write it as prewritten code and rerun the Lab.
- **Whether the Dec 11 to 12 Mirror Shoals play was before or after the deep water closed.** If before, it needs one more play.
- **Selling, rebuilding and learning across attempts.** People do these and the robot does not.
- Most numbers here use 4 Lab seeds. Treat a gap under 10 points of winning plans, or under 0.15 of mix score, as noise.

## 6. Play results since this review (Mr. Scott, December 12)

- **The Furnace Core, Normal, health 0.323:** about 8 plays, no win. Read at 78% right the first time (stronger than the robot's Normal reader at 60%). Reached the final wave once. The second boss (The Iron Warden) ends most runs. His call: a little too difficult.
- What this means: finding C is confirmed by play. The target for Normal is a win on try 1 or 2, so this cell is well outside it.
- Next step for Claude: lower Furnace Core Normal to about 0.27 (repaired robot: winning plans 56%, best plan 95 / 92) and have him replay it once. If the second boss is still the wall, look at that boss wave before cutting health further. Furnace Core Easy likely needs the matching move (about 0.15); play it first.
- **The Furnace Core, Normal, dial test at Creature health 84% (equals 0.27):** won on the first try, 2 stars, read at 77% right the first time, about 11 waves, two bosses in the last wave. His call: challenging. He used tower strategies learned on Expert, so a student new to the level will find it harder than he did.
- Call: set Furnace Core Normal to 0.27. This play confirms the repaired robot's estimate.
- Word pay seen on screen: first try +18, second try +4, two misses +3. A word read on the second try pays under a quarter of a first try, so first try percent is the number that matters for income.
- Bonus waves on Furnace Core: he first thought the option did not appear after this win, then said he most likely clicked past it. No check needed unless it happens again.
- **The Mirror Shoals, Normal, health 0.33 (dials at default, confirmed by him):** won on the second attempt, Rift Anchor 14 of 20, read at 82% right the first time, 84 words. The bonus waves option appeared here.
- Call: hold Mirror Shoals Normal at 0.33. It meets the Normal target (a win on try 1 or 2). S-192's 41% cut would have made it far too easy. The robot's drop on this cell after the water closed did not show up in play.
- **Dawnbreak Terrace, Expert, health 0.196 (dials at default):** Mr. Scott lost about 3 times; his son won on his first try with the Rift Anchor at 18 of 20, using six towers grouped at the first bend.
- Call: hold Dawnbreak Terrace Expert at 0.196. One player needs several tries and a strong plan wins cleanly, which is the Expert target. It matches the robot's reading (best plan wins 60 to 75%), so the robot's best plan number tracked play on this cell.
- **The Furnace Core, Easy, health 0.18 (dials at default):** won on the first try, 3 stars, read at 61% right the first time, 98 words, 13 waves to close all the locks.
- Call: hold Furnace Core Easy at 0.18. S-192's 27% cut is not needed.
- Bonus waves on Furnace Core (he confirmed it is real, no mis-click): the level's data has `bonusSurgeWaves: 0`, so the option is switched off there. The same is true of Thornking's Heart (W1-L5); every other level has 3. Question for Mr. Scott: should the last level of Worlds 1 and 2 offer bonus waves like the rest? If yes, it is a two-number change in `src/data/level1.ts`.
- **Decision (Mr. Scott, December 12): bonus waves on for every level.** Set `bonusSurgeWaves` to 3 on Thornking's Heart (W1-L5) and The Furnace Core (W2-L5). Claude should add this to the decisions list in `AI-STUDIO.md` and have the prompt add it to the Studio `BUILD.md`.
- **Idea from Mr. Scott, his to confirm: bonus waves pay from kills.** After about 13 waves and 98 words, the reading work is done (every lock is closed). Fable's view: a good idea, and it fits the hard rules, because bonus waves are optional and come after the level is won, so reading stays the main income for the level itself. Suggested shape: no words required to send a bonus wave; kills pay more during bonus waves, plus a lump of crystals when the bonus starts; the word panel stays open so a student who wants to read for extra crystals still can. Bonus waves should not change stars or mastery. Claude sets the pay numbers with the Lab.
- **The Mirror Shoals, Easy, health 0.25 (dials at default):** won, Rift Anchor 20 of 20, read at 69% right the first time, 112 words, 16 waves to close all the locks. From about wave 13 he missed one word or none per round so the last lock would close.
- Call: hold Mirror Shoals Easy at 0.25. S-192's 54% cut is not needed.
- **Level length for a struggling reader (new finding, Claude's reading design call):** with misses, Easy ran 13 waves on Furnace Core and 16 on Mirror Shoals, 98 to 112 words, and the last lock closed only once he read almost everything right. A student at the Easy target reader (4 of 10 right) may not be able to close the locks at all, or may need far more waves. Check how the lock rule counts misses, and consider a cap on waves or a softer close rule on Easy and Normal.
- **Correction to The Mirror Shoals, Easy:** the win above was his second attempt. The first attempt was a loss, reading at about 70% right the first time (Fable reads his note as being about this level).
- Revised call: Mirror Shoals Easy is a little hard for Easy. An experienced player reading well above the Easy target reader lost once, and the repaired robot has random plans winning only 33% here (Easy target is 70% or more). Suggested: lower 0.25 to about 0.22 (dial test at Creature health 88% on the Easy row), far short of S-192's cut to 0.114. Confirm with one dial play before it ships.
