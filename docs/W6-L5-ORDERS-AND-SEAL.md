# W6-L5 Overlord Spire: battle orders, scout reports, Intel text and the World 6 Rift Seal (draft)

Written December 21, 2026 (Claude, Opus), with the W6-L5 brief ([docs/BRIEF-W6-L5.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W6-L5.md)). Checked with `tools/word_plan/check_passages.py` at level `w6-boss` (every World 6 pattern plus the World 1 to 6 heart words). Keys and tap choices for the orders are in `tools/battle-orders/w6l5_orders.py` (stage 2, Dec 22; S-360).

Overlord Spire reviews every way to split a word, so orders may use any World 6 word (robot, battle, enemy, fantastic). Endings still wait for World 7 (no -s, -es, -ed, -ing; irregular past forms only). Names on the cards: the Skyport Overlord is "the overlord" (o-ver-lord), the Escort Gunship "the escort", the Orbital Laser "the sky beam" or "the beam", the Rift Anchor "the beacon", the level "the fortress" (spire and laser do not pass the checker: spire is not readable with the sequence, and laser reads as las plus -er). The Overlord's shield is "a shell", as the cards already call the Riot Mech's shield. Older names stay: the airship, the hornet, the ray, the storm brute, the tank, the jet, the wing, the bot, the silo. No card says "gun", "tower", "mech", "missile", "drone" or "orbital".

## 1. Battle orders (48, drawn 5 a battle with the card schedule)

<!-- check: w6-boss -->
1. Defend the beacon. The overlord is near.
2. The overlord is huge and slow, but it can take a lot of harm.
3. The overlord has a metal coat and a shell.
4. A beam can pass the shell. Use the sky beam on the overlord.
5. The sky beam will shine from up high. It can hit a target at the far end of the map.
6. Keep the beam on one target, and it will burn more and more.
7. Hurt the overlord, and it will send an escort to fly next to it.
8. The escort is a big ship that can fly. It will protect the overlord.
9. No one can hold the overlord in place. It is too big.
10. The overlord will come out of the fortress in the final wave.
11. The overlord will not come alone. A swarm of jet and wing will be right behind it.
12. Save a strong beam for the final wave.
13. The road will zigzag down the fortress. Watch each turn.
14. A cannon at a turn can hit the road twice.
15. The hornet will jam a cannon that is near the road. Step back.
16. Set the silo far from the road. No hornet can reach it.
17. The ray can hide in the storm. The radar will find it.
18. A zap will not harm the storm brute. Use the sky beam.
19. The tank has a shell. A big blast will crack it.
20. Shoot the airship down, and each jet in it will drop out.
21. Hit the airship far from the beacon.
22. The wing is fast. Do not let it slip past.
23. The bot will float just off the road.
24. Every robot of the sky is in this battle.
25. It is the final battle. Remember what you know.
26. It is important to share the work. Do not use just one kind.
27. Short on cash? Read a rune.
28. Keep a spare stash for the final wave.
29. Read the scout report, then make a plan.
30. A giant storm is on the way. Stand firm.
31. The fortress is a skyscraper of steel and glass.
32. The overlord is the robot in charge of the fortress.
33. The enemy will not stop. Hold the line.
34. A propeller will spin and lift the escort.
35. The beacon is the last hope. Keep it safe.
36. Stay sharp. The final wave is next.
37. The overlord is hurt. Do not stop now!
38. Be brave like a lion.
39. The sky is quiet. That will not last.
40. Each escort has a metal coat. A blast or a beam will help.
41. A strong beam can melt the shell.
42. Protect the beacon until the rift will shut.
43. The first wave is here. Get set!
44. It is a duel: the sky beam and the overlord.
45. That was a fantastic shot!
46. The escort is near the beacon. Stop it!
47. Good work! You are close to the end.
48. The rift will shut if you hold out. You can do it!
<!-- end check -->

## 2. Scout reports

World 6 rules (DESIGN.md sections 27 and 28): each report asks its own question; kinds are what comes last, what follows a named creature, what a named creature follows, and which one will not come in this wave; no two in a row ask the same kind; the text never says "first" or "last" and never opens with the answer. The cards a student sees ask different kinds. The student may hide the report before the question for a bonus, so each report is short enough to hold in mind: 4 to 6 creatures, 2 to 4 sentences. The texts follow the draft waves (`tools/power-plan/step9w6l5/waves_draft.json`); stage 2 checks each against the final waves in code. Wave 7 has two texts: the overlord comes only when the locks are full (as with the Leviathan and the Ashfall Titan). Both Wave 7 texts share one question and one answer, so the question is right whichever text the student saw.

<!-- check: w6-boss -->
> Wave 2. The jet will zoom out to start this wave. The tank will stomp in next, and then the escort will fly in. A ray will drift in at the end.
> Wave 3. The bot will hum in at the end of this wave. The storm brute will lead it. Then the hornet will buzz in, and the escort will follow it.
> Wave 4. The ray will drift out to start this wave. Then a big airship will float in. The tank will stomp in next, and the jet will zoom in at the end.
> Wave 5. The escort will fly out to start this wave. The storm brute will march in next. Then the hornet will buzz in, and the wing will glide in at the end.
> Wave 6. The airship will lead this wave, and the ray will drift in next. The tank and the hornet will follow. The bot will hum in at the end.
> Wave 7. The escort will fly out to start this wave, and the storm brute will march in next. Then come the airship and the hornet. The overlord will rise up, and the jet will zoom in right behind it.
> Wave 7. The escort will fly out to start this wave, and the storm brute will march in next. Then come the airship and the hornet. The jet will zoom in at the end.
> What will come last?
> What will not come in this wave?
> What will follow the airship?
> What will the hornet follow?
> What will the airship follow?
<!-- end check -->

| Before wave | Kind | Question | Right | Wrong choices |
|---|---|---|---|---|
| 2 | last | What will come last? | ray | escort, tank |
| 3 | not in the wave | What will not come in this wave? | tank | bot, hornet |
| 4 | what follows X | What will follow the airship? | tank | ray, jet |
| 5 | what X follows | What will the hornet follow? | brute | escort, wing |
| 6 | not in the wave | What will not come in this wave? | jet | tank, bot |
| 7 (both texts) | what X follows | What will the airship follow? | brute | escort, hornet |

Answer words on the buttons: jet, bot, tank, ray, brute, airship, hornet, escort, wing.

## 3. Intel cards and tower card (World 6: no audio, the teacher read-aloud setting still works)

The names (The Skyport Overlord, Escort Gunship, Orbital Laser, Sweeping Orbit, Focused Orbit) are titles, shown as on every card; the text under each is checked.

- **The Skyport Overlord:** The robot in charge of the fortress. It is huge and slow, with a metal coat and a shell. A beam can pass the shell. No one can hold it in place. Hurt it, and it will send an escort to fly next to it.
- **Escort Gunship:** A big ship that can fly. It has a metal coat. It will protect the overlord. (What beats it: A blast or a beam will help.)
- **Orbital Laser:** A beam from up high. It can hit a target at the far end of the map. Keep the beam on one target, and it will burn more and more. Aim it at the strong one to hit the overlord.
- **Sweeping Orbit (specialty A):** The beam can jump from one target to the next, three in a row.
- **Focused Orbit (specialty B):** One strong beam. It can melt the overlord.

<!-- check: w6-boss -->
> The robot in charge of the fortress. It is huge and slow, with a metal coat and a shell. A beam can pass the shell. No one can hold it in place. Hurt it, and it will send an escort to fly next to it.
> A big ship that can fly. It has a metal coat. It will protect the overlord. A blast or a beam will help.
> A beam from up high. It can hit a target at the far end of the map. Keep the beam on one target, and it will burn more and more. Aim it at the strong one to hit the overlord.
> The beam can jump from one target to the next, three in a row.
> One strong beam. It can melt the overlord.
<!-- end check -->

## 4. The World 6 Rift Seal: "The Fortress Went Dark"

Short 40 words, normal 78, long 111 (World 5: 32, 68, 96; World 6 reads about 8 words a minute faster). Read once, before the Final Wave, with the battle paused (as in Titan Forge and The Leviathan Deep). Same pay at every Teacher length (World 6: 8 word reads). The story tells the end of the fight the student just played: the overlord comes out of the fortress with its escorts and a swarm of jets, the sky beam cuts through its shell, the rift shuts.

<!-- check: w6-boss -->
### Short
The overlord came out of the fortress.
An escort flew next to it, and a swarm came behind it.
The sky beam hit the shell, and the shell broke.
The overlord fell, and the rift shut.
The fortress went dark.

### Normal
The last wave came down the road.
Then the overlord came out of the gate, huge and slow.
It had a shell, but the sky beam cut through it.
The overlord was hurt, and it sent an escort at us.
We held the beacon at the foot of the fortress.
The silo and the beam hit the overlord, and it fell.
The rift shook, then shut with a crack.
The fortress went dark, and the sun came out.

### Long
The last wave came down the road from the fortress.
Then the overlord came out of the gate, huge and slow, with a coat of metal.
A swarm came right behind it.
It had a shell, but the sky beam cut through it.
The overlord was hurt, and it sent an escort at us, then one more.
The hornet came to jam a cannon, but we kept the silo far back.
We held the beacon at the foot of the fortress.
The silo and the beam hit the overlord, and it fell.
The rift shook, then shut with a crack.
The fortress went dark, and the sky was quiet at last.
<!-- end check -->

Tap checks (S-414, Dec 24: all three choices fit the whole sentence, and every question of a length is asked; sentence numbers count from 1):

| Length | Sentence | Key | Wrong choices |
|---|---|---|---|
| Short | 2 | swarm | tank, hornet |
| Short | 3 | sky | sun, light |
| Short | 4 | fell | fled, hid |
| Normal | 2 | gate | rift, sky |
| Normal | 4 | escort | airship, insect |
| Normal | 7 | crack | boom, hiss |
| Long | 2 | gate | rift, sky |
| Long | 6 | cannon | radar, robot |
| Long | 7 | foot | top, back |
| Long | 10 | quiet | clear, bright |
