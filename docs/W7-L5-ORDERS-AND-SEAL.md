# W7-L5 Keeper Throne: battle orders, scout reports, Intel text and the World 7 Rift Seal (draft)

Written December 24, 2026 (Claude, Opus), with the W7-L5 brief ([docs/BRIEF-W7-L5.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W7-L5.md)). Checked with `tools/word_plan/check_passages.py` at level `w7-boss` (every World 7 pattern plus the World 1 to 7 heart words). Keys and tap choices for the orders: `tools/battle-orders/w7l5_orders.py`.

Keeper Throne reviews every word part of World 7, so cards may use any World 7 word (stopped, suddenly, unexpected, creature). Names on the cards: the Vault Keeper is "the keeper", the Vault Drake "the vault drake" or "the drake", the Phase Sniper "the sniper", what the keeper does when it is hurt "turns to sand", the long straight run of road "the long stretch", the level "the throne room" or "the vault", the Rift Anchor "the camp". Older names stay: the Ion Beam is "the ion beam", what it does to a beast of sand "solid", the Sand Wraith "the sand wraith" or "the wraith", the Shadow Twin "the shadow twin" or "the twin", the Gilded Beetle "the gold beetle", the Crystal Spider "the glass spider", the Rune Golem "the rune golem", the Glyph Wisp "the wisp", the Vault Guardian "the stone giant", the Tomb Swarm "the swarm", the Jet Trooper "the jet", the Hornet Drone "the hornet", a Sentinel Lens or a Radar "a ring of light". Light means the Laser Turret, the Prism Tower, the Orbital Laser and the Ion Beam. The checker cannot read aisle, hall, walk, statue, armor, pillar, column or guardian, so no card uses them. No card says gun, tower, mech, missile, drone, arrow, guard, half, its, lens, shield, laser, prism, phase or crystal.

## 1. Battle orders (48, 5 a battle, 12 for each lock)

<!-- check: w7-boss -->
1. The keeper has stopped at the foot of the throne.
2. We planned for this fight in each level of the vault.
3. The drakes attacked from the sky.
4. The keeper is not finished yet. Keep reading.
5. The camp is protected by a ring of light.
6. You collected a lot of cash. Spend it now.
7. Each wave matches the scout report.
8. The scouts sent three signals from the throne room.
9. Know the limits of each cannon.
10. Planning beats luck in the throne room.
11. The rift is expanding behind the throne.
12. Hoping is not a plan. Read and construct.
13. The keeper is the strongest beast in the vault.
14. Be a defender of the camp to the end.
15. An explorer left this map of the throne room.
16. The keeper suddenly turns to sand.
17. Hit the keeper exactly when it is solid.
18. The sniper sees a hidden twin instantly.
19. The rift must be completely shut.
20. The sniper is powerful, but it is slow.
21. A successful plan has light near the camp.
22. Be fearless when the keeper stands up.
23. The drakes dive out of the darkness.
24. The scouts will be happier when the rift is shut.
25. Expect the unexpected in the last wave.
26. The fight is unfinished until the rift is shut.
27. The keeper does not have unlimited strength.
28. The old steps to the throne are unstable.
29. Recharge your powers before the last wave.
30. The scouts will reconstruct the wall after the fight.
31. Hidden twins reappear inside a ring of light.
32. You can not prevent the keeper from standing up.
33. Prepare for the keeper before the last wave.
34. The keeper is older than any prehistoric beast.
35. Do not let a drake disappear past your cannons.
36. Do not let the swarm mislead you. The keeper is the one to fear.
37. Light is your best protection from the drakes.
38. No explosion can hurt the keeper when it is sand.
39. The throne is the oldest structure in the vault.
40. This is the last adventure in the vault.
41. A drake is a creature of sand with wings.
42. Each hit leaves a fracture in the shell of the keeper.
43. The keeper is predictable. It turns to sand twice.
44. The sniper has remarkable reach.
45. No twin is invisible to the sniper.
46. Stay flexible. Shift your plan when the keeper turns to sand.
47. Inspect the long stretch. Is each cannon in reach?
48. Do not let the drakes distract you from the keeper.
<!-- end check -->

| Lock | Orders | Keys |
|---|---|---|
| First endings (-s, -es, -ed, -ing) | 1 to 12 | stopped, planned, attacked, finished, protected, collected, matches, signals, limits, planning, expanding, hoping |
| Endings that build words (-er, -est, -ly, -ful, -less, -ness, -ment) | 13 to 24 | strongest, defender, explorer, suddenly, exactly, instantly, completely, powerful, successful, fearless, darkness, happier |
| Prefixes (un-, re-, pre-, dis-, mis-) | 25 to 36 | unexpected, unfinished, unlimited, unstable, recharge, reconstruct, reappear, prevent, prepare, prehistoric, disappear, mislead |
| Long endings and roots | 37 to 48 | protection, explosion, structure, adventure, creature, fracture, predictable, remarkable, invisible, flexible, inspect, distract |

## 2. Scout reports

World 7 rule (DESIGN.md section 32): each report gives a reason for something ("so"), and its question asks about the cause or the effect. Four kinds: **why**, **what will happen**, **which one** and **so what**. No two reports in a row ask the same kind, and the three cards a student sees (before Waves 2, 4 and 6) ask three different kinds. Reports may be hidden for the bonus, as in World 6. The texts follow the draft waves (`tools/power-plan/step9w7l5/waves_draft.json`) and are true on every difficulty (Easy sends 0.6 of each count, so "a sand wraith or two"). Wave 7 has two texts: the keeper comes only when the locks are full, as with every boss. Both Wave 7 texts share one question and one answer.

<!-- check: w7-boss -->
> Wave 2. A sand wraith or two will lead this wave, with jets and a wisp or two after it. A gold beetle will come at the end. A wisp is hidden, so you will not see it without a ring of light or the sniper.
> Wave 3. A rune golem will lead this wave, and a shadow twin or two will slip in behind it. A vault drake or two and a gold beetle or two will come next. A drake is made of sand and it can fly, so shots and blasts go right past it. Light can hurt it, and the sniper can, too.
> Wave 4. A sand wraith or two will lead this wave, with a glass spider or two and hornets behind it. A stone giant or two and a vault drake or two will come next. The ion beam makes a wraith or a drake solid for a moment, so each cannon can hit it.
> Wave 5. Vault drakes will lead this wave. They fly fast, so you have little time to hit them. A shadow twin or two, a gold beetle or two, a swarm, a rune golem and jets will come next.
> Wave 6. Sand wraiths will lead this wave, with shadow twins and a glass spider or two after them. Vault drakes, a stone giant or two and hornets will come next. The road runs in one long stretch across the throne room, so a cannon in the middle can reach a lot of it.
> Wave 7. Gold beetles will lead the last wave, with sand wraiths, a rune golem and shadow twins behind them. Then the keeper will step down from the throne, and vault drakes and jets will come in right behind it. When the keeper is hurt, it turns to sand for a moment, so just light or the sniper can hurt it then.
> Wave 7. Gold beetles will lead the last wave, with sand wraiths, a rune golem and shadow twins behind them. Vault drakes and jets will come in at the end. A drake is made of sand, so just light or the sniper can hurt it.
> Why will you not see a wisp without a ring of light? It is
> Which one can hurt a vault drake?
> What will happen to a drake that the ion beam hits? It turns
> Why do you have little time to hit the drakes? They fly
> Where can a cannon reach a lot of the road? In the
> Which one can hurt a beast when it is sand?
<!-- end check -->

| Before wave | Kind | Question | Right | Wrong choices |
|---|---|---|---|---|
| 2 | why | Why will you not see a wisp without a ring of light? It is ... | hidden | solid, slow |
| 3 | which one | Which one can hurt a vault drake? | sniper | spikes, blasts |
| 4 | what will happen | What will happen to a drake that the ion beam hits? It turns ... | solid | invisible, faster |
| 5 | why | Why do you have little time to hit the drakes? They fly ... | fast | low, last |
| 6 | so what | Where can a cannon reach a lot of the road? In the ... | middle | corner, end |
| 7 (both texts) | which one | Which one can hurt a beast when it is sand? | light | blasts, spikes |

<!-- check: w7-boss -->
> hidden solid slow sniper spikes blasts invisible faster fast low last middle corner end light
<!-- end check -->

## 3. Intel cards and tower card (no audio in World 7; the teacher read-aloud setting still works)

The names (The Vault Keeper, Vault Drake, Phase Sniper, Ghost Round, Void Round) are titles, shown as on every card; the text under each is checked.

- **The Vault Keeper:** The oldest and strongest beast in the vault. It is huge and slow, in a thick coat of gold with a shell. No one can hold it in place. Hurt it, and it turns to sand for a moment. Light, a zap and the sniper go past the shell. When it is sand, just light or the sniper can hurt it, until the ion beam makes it solid.
- **Vault Drake:** A fast drake made of sand that can fly. Shots and blasts go right past it. Light can hurt it, and the sniper can, too. The ion beam makes it solid for a moment, and then each cannon can hit it.
- **Phase Sniper:** It has a very long reach and takes one strong shot at a time. No coat of metal or gold can stop the shot. It can hit a beast made of sand. It can see a hidden beast with no ring of light.
- **Ghost Round (specialty A, locked until World 8):** The shot goes on to hit three beasts in a row.
- **Void Round (specialty B):** One huge shot. It hits the keeper hard.

<!-- check: w7-boss -->
> The oldest and strongest beast in the vault. It is huge and slow, in a thick coat of gold with a shell. No one can hold it in place. Hurt it, and it turns to sand for a moment. Light, a zap and the sniper go past the shell. When it is sand, just light or the sniper can hurt it, until the ion beam makes it solid.
> A fast drake made of sand that can fly. Shots and blasts go right past it. Light can hurt it, and the sniper can, too. The ion beam makes it solid for a moment, and then each cannon can hit it.
> It has a very long reach and takes one strong shot at a time. No coat of metal or gold can stop the shot. It can hit a beast made of sand. It can see a hidden beast with no ring of light.
> The shot goes on to hit three beasts in a row.
> One huge shot. It hits the keeper hard.
<!-- end check -->

## 4. The World 7 Rift Seal: "The Last Throne"

Short 51 words, normal 93, long 127 (World 6: 40, 78, 111; World 5: 32, 68, 96). Read once, before the Final Wave, with the battle paused, as on every boss level. Same pay at every Teacher length. The story tells the end of the fight the student is about to play: the keeper steps down from the throne with drakes behind it, turns to sand, is made solid by the ion beam, and falls.

<!-- check: w7-boss -->
### Short
The keeper stepped down from the throne.
Drakes dropped from the darkness behind it.
We hurt the keeper, and it suddenly turned to sand.
The ion beam made it solid again.
One last shot cracked the shell, and the keeper fell.
The rift shut, and the vault was quiet at last.

### Normal
The last wave marched down the long stretch of road.
Then the keeper stepped down from the throne, huge and slow in a coat of gold.
Drakes dropped from the darkness right behind it.
We hurt the keeper, and it suddenly turned to sand.
Shots and blasts went right past it.
The ion beam made it solid again, and each cannon hit it.
The sniper broke the shell with one remarkable shot.
The keeper fell, and the rift shut with a boom.
The vault was quiet at last, and the throne was empty.

### Long
We had planned for this fight in each level of the vault.
The last wave marched down the long stretch of road.
Then the keeper stepped down from the throne, huge and slow in a coat of gold.
Drakes dropped from the darkness right behind it.
A hidden twin tried to slip past, but the sniper spotted it instantly.
We hurt the keeper, and it suddenly turned to sand.
Shots and blasts went right past it.
The ion beam made it solid again, and each cannon hit it.
The sniper broke the shell with one remarkable shot.
The keeper fell, and the rift shut with a boom.
The vault was quiet at last, and the throne was empty.
It was an unexpected end to a long adventure.
<!-- end check -->

Tap checks (the S-414 rule: all three choices fit the whole sentence, at least one wrong choice is as natural as the answer, the answer is never in the title or in an earlier question's sentence, and every question of a length is asked; sentence numbers count from 1):

| Length | Sentence | Key | Wrong choices |
|---|---|---|---|
| Short | 2 | darkness | rift, sky |
| Short | 4 | solid | slow, weak |
| Short | 6 | quiet | safe, dark |
| Normal | 2 | gold | sand, stone |
| Normal | 5 | past | over, off |
| Normal | 8 | boom | crack, hiss |
| Long | 1 | planned | waited, hoped |
| Long | 5 | twin | wisp, drake |
| Long | 9 | remarkable | powerful, perfect |
| Long | 12 | adventure | battle, fight |

<!-- check: w7-boss -->
> darkness rift sky solid slow weak quiet safe dark gold sand stone past over off boom crack hiss planned waited hoped twin wisp drake remarkable powerful perfect adventure battle fight
<!-- end check -->
