# Fable's answer: why W4-L5 Expert was so easy (Dec 13, 2026)

Studio read at 46316dc. No code changed in either repo. Scripts and the two layouts are in `docs/fable-w4l5-expert/tools/`.

## The short answer

- **Expert health 0.115 is too low for a person.** In the real game engine, Mr. Scott's two layouts win every run at 0.115 with the Anchor at 18 to 20 of 20. That matches his two plays (18 of 20, with and without the Golem and Fog).
- **The Golem is cleared as the cause.** The layout with no Golem and no Fog is just as easy at 0.115. The Mega Forge is cleared too (he read only between rounds, so no blast ever hit a wave).
- **The Lab's number was the wrong yardstick on this map.** "30% of plans win" was low because the robot's plans die in Waves 1 and 2, which a person's plans never do. The robot's own best plan won with the Anchor at 18, the same as Mr. Scott. The health was lowered to rescue bad robot plans, and that made a sensible plan a walk.
- **The Lab also has one real mistake:** it aims every Harpoon Gun at the strongest creature. The game aims it at the first. That makes Harpoon plans look much weaker in the Lab.
- **Fix:** raise Expert from 0.115 to **0.16**, play it once, then step to 0.17 or 0.18 if it is still easy.

## 1. What the screenshots show

| Screen | Phase | Anchor | What stands | Notes |
|---|---|---|---|---|
| 1 | Bonus 1 of 3, between rounds | 18/20 | West road: Laser, Harpoon, Rail, Golem, Fog. East road: Rail, Harpoon, Laser, Sentinel Lens, Golem, Fog. Most at 3 or 4 pips | 168 crystals unspent, all three locks done |
| 2 | Bonus 3 of 3, creatures arriving | 18/20 | Same towers | Lasers and Harpoons are doing the killing. 397 crystals unspent |
| 3 | End screen | | Laser 137, Harpoon 113, Golem 47 stops, Rail 32, Fog 30, Archer 10, Lens 0 | 3 Pirate Wraiths got past |
| New (Dec 13, second win) | Bonus 1 of 3 | 18/20 | No Golem, no Fog: 3 Harpoons, 2 Lasers, 2 Frost Totems, Lens, a Flak | Same result with a different plan |

- **Sentinel Lens 0 kills is a scoreboard bug.** The Lens shoots with the Archer's arrow, and the game books that arrow's kills to "Archer Tower" (`CanvasBattleEngine.ts` line 4884, `source: 'archer'`). The 10 Archer kills are the Lens's. Very sure: my engine runs with no Archer on the field show 9 to 26 "archer" kills.
- **Only 3 Wraiths leaked** because one Lens beside the east road shows every Wraith to two or three strong towers. They leaked in the bonus rounds, where creatures are tougher.
- **Bonus rounds do scale.** They replay the last three waves with health x1.42, x1.64, x1.86 and counts x1.16, x1.32, x1.48. No Leviathan. Holding them with no reading and no buying shows how much room the plan had.

## 2. Why the Lab number is too low for a person

Runs: the real engine in headless Chrome, stepped by a script (`tools/eng.py`), with Mr. Scott's layouts read off the screenshots (A = Golem and Fog, B = no Golem, no Fog). Words read only between rounds, 9 waves, Expert.

| Expert health | Layout A, real engine (Anchor at the win) | Layout B, real engine | Layout A, Lab | Layout B, Lab |
|---|---|---|---|---|
| 0.115 (now) | 4 of 4 wins, 18 to 20 | 4 of 4, 18 to 20 | 10 of 10, Anchor 11 | 7 of 10, Anchor 2 |
| 0.15 | 6 of 6, 8 to 14 | 6 of 6, 9 to 16 | | |
| 0.16 | 4 of 4, 8 to 16 | 4 of 4, 5 to 8 | 0 of 10 | 0 of 10 |
| 0.17 | 6 of 6, 10 to 16 | 5 of 6, 3 to 7 | | |
| 0.18 | 4 of 4, 9 to 14 | 0 of 4 | | |
| 0.20 | 4 of 4, 1 to 10 | 0 of 4 | 0 of 10 | 0 of 10 |
| 0.22 | 0 of 4 | 0 of 4 | | |

Lab score (winning plans, 8 seeds): 0.115 gives 30% (Test 101). **0.17 gives 1%, best plan 40 / 20.** The real engine wins 11 of 12 at 0.17 with his layouts. So on this level the Lab cannot be used to set Expert yet.

| Suspect | Verdict | How sure |
|---|---|---|
| a. A Golem on each road holds everything | **Small part.** The Golem and Fog are worth about 0.03 of health (A breaks at 0.22, B at 0.18). The level is easy without them | Sure (runs above, plus his second win) |
| b. Upgrades and specialties | **No.** The robot upgrades and buys specialties too; its best plan had 17 towers | Sure |
| c. Hero powers, Mega Forge | **No.** The Lab casts hero powers. The Lab does leave out the Mega Forge blast (25 damage to every creature), but he read between rounds, so it never mattered here. With reading during waves the blast killed 3 to 8 creatures a game | Sure |
| d. Lasers and Harpoons in the folds | **Yes, in part.** They are the right towers for these roads, and the Lab undersells the Harpoon (next row) | Sure |
| e1. **Harpoon aim** | **Real Lab mistake.** Game: `type === 'rail' ? 'strong' : 'first'` (`CanvasBattleEngine.ts` 2016). Lab: `getBehavior(type) === 'rail' ? 'strong' : 'first'` (`sim.ts` 1612; `bot.ts` 1543 and 2031). The Harpoon's behavior is 'rail', so the Lab makes it shoot Brutes while Eel Strikes and Mirror Crabs run past. With the aim fixed in the Lab, layout B at 0.115 goes from Anchor 2 to Anchor 12 | Very sure |
| e2. **The robot's plans die early** | **The main cause.** One Lab seed at 0.115: 198 of 200 random plans lost, 126 of them by the end of Wave 2, mostly to Reef Crabs with 39 health. Every robot plan opens with two Sentinel Lenses (180 of the 700 crystals), though Wraiths only use the east road, and spreads the rest thin over two roads | Sure for this seed; the pattern matches Test 101's note on Easy |
| e3. What is left | With the aim fixed, the Lab is still about 15% harsher than the engine on these layouts. I did not find that last piece | Fairly sure of the size, cause unknown |

## 3. Fixes, ranked

1. **Raise Expert health to 0.16.** `src/data/level1.ts` line 8602: `expert: 0.115` becomes `expert: 0.16`. Other difficulties and levels: no cost. Expected in the real engine: his layouts win with the Anchor at about 5 to 16. Expected Lab score: 5% or less winning plans, best plan near 50% (0.17 gave 1%, 40 / 20). That Lab reading is wrong for this level until fixes 2 and 3 are in; Mr. Scott's play decides. If 0.16 is still easy, go to 0.17, then 0.18. Do not pass 0.20.
2. **Fix the Lab's Harpoon aim.** `src/balance/sim.ts` line 1612 and `src/balance/bot.ts` lines 1543 and 2031: replace `getBehavior(type) === 'rail'` (and `beh(type) === 'rail'`) with `type === 'rail'`. Game unchanged. Cost: every Lab number for levels with the Harpoon (World 4) moves up a little; locked cells stay locked. Expected: layout B in the Lab at 0.115 goes from Anchor 2 to 12. The overall score was not rerun.
3. **Teach the Lab Mr. Scott's layouts.** Add layouts A and B (`tools/plans.json`) as Test Plans for W4-L5, and judge roads that never meet by those plans and the best plan's Anchor, with winning plans as a side number. Also let the robot own one Lens (east road only) on this level. Cost: Lab work only.
4. **Fix the scoreboard:** book the Lens's kills to the Sentinel Lens. Small, no balance cost.
5. **Hard, Normal and Easy on this level were set with the same yardstick** (0.095, 0.07, 0.06) and are likely too easy as well. Play Normal before changing them.
6. **No Golem change, no new boss rule, no Net Boat change now.** The Golem is not what makes this level easy. Revisit after Expert feels right.

## 4. What I could not check

- My layouts are read off screenshots and follow a fixed buying order. Mr. Scott adapts, so he will do a little better than my script at each health.
- Battle order cards were left out of my engine runs (a little less income than a real game).
- The real mic, sound, and the feel of 0.16.
- Hard, Normal and Easy in the real engine.
- The last 15% gap between the Lab and the engine.

**By hand (Mr. Scott), after the health change:** play Expert once with your usual layout, reading between rounds. Report the Anchor at the win or the wave where it fell, and which creature got through most.

## 5. Mr. Scott's dial tests (Dec 13, after this answer) and the changed recommendation

He played Expert with the Builder Mode dial "Creature health %" (it multiplies the level's health), reading only between rounds with the Playtest "1st try" button.

| Dial | Same as health | Result |
|---|---|---|
| 100 | 0.115 | Won twice, Anchor 18 of 20 |
| 148 | 0.17 | Won, Anchor 18 of 20 |
| **174** | **0.20** | **Won, Anchor 9 of 20.** 19 of 20 after ten waves; the Final Wave (Leviathan) took 10. Hero powers needed from Wave 4 |

- **Fix 1 changes: Expert health 0.20** (`src/data/level1.ts` line 8602, `expert: 0.115` to `expert: 0.20`). Approved by Mr. Scott. He plays better than the scripted copy of his layout, which lost at 0.22.
- His build at 174: Wave 1 two Harpoons west; Laser, two Harpoons and the Lens east. Wave 2 a west Laser. Then upgrades (Anchor Harpoons first), two Frost Totems at Wave 9, a Tide Mortar before the Final Wave. Use this as the Test Plan.
- **Shape to watch:** ten waves cost 1 Anchor point and the Final Wave cost 10. The level's difficulty sits almost all in the boss wave.
- **Slow locks, explained (the rule, no fault):** on Expert the Forge does not lean toward lock words until the first lock closes, and before that about 1 word in 7 is an ea word. Once ow closed, oo filled in one gap. A 100% reader needed 70 words and 11 waves. Changing this would bring the boss sooner and make Expert harder; a separate decision.
- End screen at 174: Harpoon 305 kills, Frost 178 slows, Laser 78, "Archer" 7 (the Lens's kills; no Archer was built), Mortar 6. Got through: 7 Eel Strikes, 1 Tide Runner. The Leviathan's called eels did the Final Wave damage. Bonus rounds cost no Anchor.
- **Decision (Mr. Scott, Dec 13): option A.** Expert health 0.20, nothing else changes. An Expert-only wave list (tougher Waves 4 to 6) is the fallback if the quiet stretch bothers him after a play at the permanent 0.20.
