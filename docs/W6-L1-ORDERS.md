# W6-L1 Skyport Docks: battle orders, scout reports and Intel text (draft)

Written December 17, 2026 (Claude, Opus), with the W6-L1 brief ([docs/BRIEF-W6-L1.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W6-L1.md)). Checked with `tools/word_plan/check_passages.py` (0 flags). Keys and tap choices: `tools/battle-orders/w6l1_orders.py`.

World 6 is the first world with two-syllable words, so orders may use any compound or VC/CV word the checker accepts (attack, target, signal, basket, airport, sunset). Endings still wait for World 7 (no -s, -ed, -ing; "roads" is the one plural the checker reads as a whole word, and it is avoided). Names on the cards: the Sky Glider is "the wing" (glider is an open syllable, W6-L2), the Hover Bot "the bot" (hover is W6-L2), the Drone Bay "the drone" or "the drone bay", the Fire Elemental "the blaze beast", the Rock Charger "the rock beast", the Ember Hound "the hound pack", the Smoke Shade "the shade". The Rift Anchor is "the airport" (the skyport's signal tower; "lighthouse" and "sandstorm" read as three middle consonants, W6-L3). The two side docks are "the west dock" and "the east dock", where the roads meet is "the hub" ("deck" sounds like a blocked word), and the plank bridges over open sky are "the long bridge". The Hover Bot's shield is "a hard shell" (shield is not decodable yet). No "gun", "fire", "sky" (y says long i, W6-L2) or "tower" (W6-L2).

## Battle orders (48, 5 a battle)

<!-- check: w6-l1 -->
1. Hold the airport. Do not let them in.
2. The wing will glide in from the west dock.
3. A bot is near. It has a hard shell.
4. The drone can reach the bot on the long bridge.
5. There is a west dock and an east dock. Watch each one.
6. The west road and the east road meet at the hub. Then one road will lead to the airport.
7. No one can build out in the air.
8. Attack the wing on the long bridge.
9. Send a drone to attack.
10. The target is the bot. Hit it hard.
11. A zap will pass the shell on the bot.
12. A dart will not do much to the shell.
13. Wait for the signal. Then strike!
14. The first wave is near. Get set!
15. The drone bay can reach a long way.
16. The wing is fast. Do not forget it.
17. The bot is slow, but it can take a big hit.
18. Short on cash? Read a rune.
19. Keep cash in the basket for the next wave.
20. Use the hub. It is the best spot.
21. A drone can strike at the bottom of the bridge.
22. Look out! A wing is in the sunlight.
23. The bot is made of plastic and tin.
24. Escape? No! Hold the dock!
25. The hound pack is back. It is fast.
26. The rock beast will charge if you hit it.
27. A shade can hide in the smoke. Keep an eye out.
28. The blaze beast is back. Frost will harm it a lot.
29. Follow the road with the drone.
30. The drone will follow the wing.
31. It is midnight. The moonlight is dim.
32. A storm will blow in from the east.
33. The airship is in contact. Help is near.
34. Collect the cash from the wave.
35. Set a cannon at the hub. It will hit the bot.
36. This is a common bot. Do not fret.
37. Do not use just one kind.
38. Watch the border of the dock.
39. The lookout saw a wing at sunset.
40. The wing will dive at the airport.
41. Problem? Think it out. Then act.
42. Do not let the bot crash in the airport.
43. A magnet will not stop the bot.
44. Stop the wing first. Then the bot.
45. Hold the dock. Do not let them win.
46. The bridge is long. The drone can reach it.
47. The wing is in the air. A trap will not stop it.
48. The airport is safe. Good job!
<!-- end check -->

## Scout reports

Rewritten Dec 18 (World batch, S-292) after Mr. Scott's note that every report asked "What will come first?": each report now carries its own question, and no two in a row ask the same kind (DESIGN.md section 27). The texts follow the final waves (`tools/power-plan/step9w6l1/waves_traced.json`); `tools/studio-tests/w6l1/s290_292.test.mts` checks every answer against the waves in code, on Easy and the main list. With six cards a level in World 6, the report cards show before Waves 2, 4 and 6; the others are written for a later schedule.

<!-- check: w6-l1 -->
> Wave 2. The wing will glide in to start this wave. The hound pack and the blaze beast will run in next. A new bot will hum in at the end.
> Wave 3. The bot will lead this wave. Then the wing will glide in, and the hound pack will run in next. The shade will slip in at the end.
> Wave 4. The rock beast will charge out to start. The wing and then the bot come next. The blaze beast is at the back.
> Wave 5. The wing will come at the back of this wave. The shade will slip out to start it. Then the bot will lead the hound pack in.
> Wave 6. The blaze beast will lead this wave. The wing will glide in next, and the bot will follow it. Then the rock beast will charge, and the hound pack will run in at the end.
> Wave 7. The hound pack will be at the end of this wave. The wing will glide in to start, and the bot will follow it. Then come the shade, the rock beast and the blaze beast.
> What will come last?
> What will the shade follow?
> What will not come in this wave?
> What will follow the bot?
> What will the rock beast follow?
> What will follow the shade?
<!-- end check -->

| Before wave | Kind | Question | Right | Wrong choices |
|---|---|---|---|---|
| 2 | last | What will come last? | bot | wing, hound |
| 3 | what X follows | What will the shade follow? | hound | bot, wing |
| 4 | not in the wave | What will not come in this wave? | shade | wing, bot |
| 5 | what follows X | What will follow the bot? | hound | shade, wing |
| 6 | what X follows | What will the rock beast follow? | bot | wing, hound |
| 7 | what follows X | What will follow the shade? | rock | bot, blaze |

Answer words on the buttons: wing, bot, hound, blaze, shade, rock. 0 flags (`tools/word_plan/check_passages.py`); new clip: bot (S-293).

## Intel cards and tower card (World 6: no audio, the teacher read-aloud setting still works)

The names (Sky Glider, Hover Bot, Drone Bay, Hunter Drones, Drone Swarm) are titles, shown as on every card; the text under each is checked.

- **Sky Glider:** A wing that can glide fast in the air. It is quick and thin. It will dive at the airport.
- **Hover Bot:** A bot with a hard shell. With the shell on, a hit will do less harm. A zap or a big blast will pass the shell.
- **Drone Bay:** It can send a drone a long way, out past the edge of the dock. The drone will zap a beast on the land or in the air.
- **Hunter Drones (specialty B):** One big drone. It can hit hard.
- **Drone Swarm (specialty A, opens in World 7):** A swarm of drone help.

<!-- check: w6-l1 -->
> A wing that can glide fast in the air. It is quick and thin. It will dive at the airport.
> A bot with a hard shell. With the shell on, a hit will do less harm. A zap or a big blast will pass the shell.
> It can send a drone a long way, out past the edge of the dock. The drone will zap a beast on the land or in the air.
> One big drone. It can hit hard.
> A swarm of drone help.
<!-- end check -->
