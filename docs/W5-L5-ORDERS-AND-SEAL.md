# W5-L5 Titan Forge: battle orders, scout reports and the World 5 Rift Seal (draft)

Written December 17, 2026 (Claude, Opus), with the W5-L5 brief (`docs/BRIEF-W5-L5.md`). Checked with `tools/word_plan/check_passages.py` at level `w5-boss` (every World 5 pattern plus the World 1 to 5 heart words). Rules as before: one-syllable words, no endings (-s, -es, -ed, -ing wait for World 7), irregular past forms only. Keys and tap choices for the orders are written at stage 2.

Names on the cards: the Ashfall Titan is "the forge lord" or "the lord" (titan has two syllables), the Fire Elemental "the blaze", the Plasma Cannon "the sun torch". Older creatures keep their World 5 names: the slug, the imp, the mite herd, the drake, the knight, the shade, the rock beast, the hound pack. The Rift Anchor is "the flare". No "gun", "fire" or "lava".

## 1. Battle orders (40, drawn 5 a battle with the card schedule)

<!-- check: w5-boss -->
1. Hold the flare. The forge lord is near.
2. The forge lord is huge. The lord has a hide of hard stone.
3. Burn will not harm the blaze. Use frost on it.
4. Frost will hurt the blaze a lot more.
5. A flame or a torch will not hurt the blaze.
6. The sun torch can scorch a big part of the road.
7. Set the sun torch at a turn in the road.
8. The road is a big curl out of the forge. Watch each turn.
9. The rift is in the heart of the forge.
10. The forge lord will rise at the last wave.
11. Hurt the forge lord, and it will slam the ground. The slam can freeze what is next to it.
12. Keep frost by the road for the blaze.
13. The lord is slow, but it can take a lot of harm.
14. No one can hold the forge lord in place. It is too big.
15. Strike the lord hard and fast.
16. The air is thick with ash and smoke.
17. Keep a spare stash for the last wave.
18. Short on cash? Read a rune.
19. The forge is hot. Stand firm.
20. Do not use just one kind. Share the work.
21. The blaze will slip past if you are slow.
22. The drake will soar in the air. Look up!
23. A shade can hide in the smoke. Keep an eye out.
24. The knight has a hard shell. A dart will not harm it.
25. The rock beast will charge if you hit it.
26. The slug will heal. Stop the heal with frost.
27. The mite herd is near. A swarm is on the way.
28. The hound pack is fast. Be on the watch.
29. The worst wave is next. Be clear on the plan.
30. The flare is the last hope. Keep it safe.
31. The forge lord has a roar like a storm.
32. Each turn of the road is a spot to strike.
33. The first wave is here. Get set!
34. A star fell from the dark. It is a spark from the forge.
35. Stern work will win the fight.
36. The forge lord is hurt. Do not stop now!
37. Turn the heat on the lord.
38. The blaze is near the flare. Stop it!
39. Cheer! The forge went still.
40. The rift will shut if you hold out. Good work!
<!-- end check -->

## 2. Scout reports

Same design as Lava Steps to Charger Ridge (DESIGN.md 23): a card before Waves 3, 5 and 7; reports for Waves 2, 4 and 6 are written too. Each names the types in the next wave in the order they come, with no tower hint, and is the same on every difficulty (stage 2 writes the Easy lines from the Easy waves). The texts follow the draft waves (`tools/power-plan/step9w5l5/waves_v2.json`); stage 2 checks each against the final waves in code. Wave 7 has two texts: the forge lord comes only when the locks are full (as with the Leviathan).

<!-- check: w5-boss -->
> Wave 2. First up is the slug. Then come the shade, the hound pack and the blaze. The imp is at the back.
> Wave 3. The scout saw the rock beast first. Then come the blaze, the drake, the hound pack and the knight.
> Wave 4. The shade will slip out first! The blaze, the slug and the mite herd come next.
> Wave 5. First up is the knight. Next are the blaze, the rock beast, the hound pack and the imp.
> Wave 6. The drake will soar out first. The blaze, the shade, the slug and the mite herd come next.
> Wave 7. The forge lord will rise first! The blaze, the knight, the rock beast, the hound pack and the drake come next.
> Wave 7. First up is the blaze. The knight, the rock beast, the hound pack and the drake come next.
> What will come first?
<!-- end check -->

| Before wave | Right | Wrong choices |
|---|---|---|
| 2 | slug | shade, imp |
| 3 | beast | blaze, knight |
| 4 | shade | slug, mite |
| 5 | knight | blaze, imp |
| 6 | drake | shade, mite |
| 7 (lord) | lord | blaze, drake |
| 7 (no lord) | blaze | knight, drake |

## 3. Intel cards and tower card (World 5: no audio)

The names (Ashfall Titan, Fire Elemental, Plasma Cannon, Plasma Storm, Sun Core) are titles, shown as on every card; the text under each is checked.

- **The Ashfall Titan:** A huge lord of stone and ash. The hide is hard, and burn will not harm it much. No one can hold it in place. Hurt it, and it will slam the ground. The blaze will burst out, and the slam will freeze what is near.
- **Fire Elemental:** A blaze in the shape of a beast. Burn will not harm it at all. Frost will hurt it a lot more.
- **Plasma Cannon:** It will shoot a hot blast that can scorch a big part of the road.
- **Plasma Storm:** A wide blast.
- **Sun Core:** One huge blast. It can hurt the forge lord a lot.

<!-- check: w5-boss -->
> A huge lord of stone and ash. The hide is hard, and burn will not harm it much. No one can hold it in place. Hurt it, and it will slam the ground. The blaze will burst out, and the slam will freeze what is near.
> A blaze in the shape of a beast. Burn will not harm it at all. Frost will hurt it a lot more.
> It will shoot a hot blast that can scorch a big part of the road.
> A wide blast.
> One huge blast. It can hurt the forge lord a lot.
<!-- end check -->

## 4. The World 5 Rift Seal: "The Forge Went Dark"

Read once, before the Final Wave, with the battle paused (as in Stormspire Keep and The Leviathan Deep). Same pay at every Teacher length (World 5: 7 word reads). The story tells the end of the fight the student just played: the forge lord rises, the blazes burst out, frost and the sun torch bring it down, the rift shuts.

<!-- check: w5-boss -->
### Short
The forge lord rose from the heart of the forge.
We hit it with frost and the sun torch.
It fell with a roar, and the rift shut.
The forge went dark.

### Normal
The last wave came down the road.
Then the forge lord rose from the heart of the forge.
It let out a roar, and a blaze burst out at us.
We held the flare by the cliff.
We hit the lord with frost and the sun torch, and it fell.
The rift shook, then shut with a crack.
The forge went dark, and the ash fell like snow.

### Long
The last wave came down the road.
Then the forge lord rose from the heart of the forge, big like a hill.
It let out a roar, and the smoke went red.
A blaze burst out at us, then one more.
We kept the frost near the road, and the blaze fell back.
We held the flare by the cliff.
We hit the lord with frost and the sun torch, and it fell.
The rift shook, then shut with a crack.
The forge went dark, and the ash fell like snow.
We went home at dawn.
<!-- end check -->

Tap checks (S-414, Dec 24: all three choices fit the whole sentence, and every question of a length is asked; sentence numbers count from 1):

| Length | Sentence | Key | Wrong choices |
|---|---|---|---|
| Short | 1 | heart | mouth, floor |
| Short | 2 | torch | beam, light |
| Short | 3 | roar | crash, hiss |
| Normal | 2 | heart | mouth, floor |
| Normal | 4 | flare | line, gate |
| Normal | 6 | crack | boom, hiss |
| Long | 2 | hill | house, ship |
| Long | 6 | flare | line, gate |
| Long | 8 | crack | boom, hiss |
| Long | 10 | dawn | night, last |
