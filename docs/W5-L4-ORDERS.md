# W5-L4 Charger Ridge: battle orders and scout reports (draft)

Written December 17, 2026 (Claude, Opus), with the W5-L4 brief (`docs/BRIEF-W5-L4.md`). Checked with `tools/word_plan/check_passages.py` (0 flags). Keys and tap choices: `tools/battle-orders/w5l4_orders.py`.

No plural or -s endings (they wait for World 7), so creature types are named in the singular. Names on the cards: the Rock Charger is "the rock beast" or "the beast" (charger has two syllables), the Ember Hound "the hound" or "the hound pack", the Shock Trap "the trap" or "the shock", the Spark Mite "the mite" or "the mite herd", the Lava Drake "the drake", the Obsidian Knight "the knight", the Smoke Shade "the shade". The Rift Anchor is "the flare" (a beacon fire on the saddle; beacon has two syllables). The two roads are "the west ridge" and "the east ridge". "Guard" fails the check (gu), so no card says guard. No "gun", "fire" or "lava".

## Battle orders (48, 5 a battle)

<!-- check: w5-l4 -->
1. Hold the flare. Do not let them near.
2. The rock beast will charge if you hit it.
3. A shock from the trap will stop the charge.
4. Set the trap on the road. It will stun the beast.
5. There is a west road and an east road. Take care of each.
6. The hound pack is fast. Be on the watch.
7. A burn will not harm the hound much.
8. The first wave is near. Get set!
9. Watch the west ridge.
10. Watch the east ridge too.
11. Do not hit the beast on the long run. It will charge.
12. Stop the beast at the bend. Then strike hard.
13. Set one trap on each road. Pick the spot with care.
14. The beast has a hard hide. It can take a hit.
15. Do not stand and stare. Act fast!
16. Keep a spare stash of cash for the next wave.
17. Short on cash? Read a rune.
18. The air is thick with ash.
19. A bear? No! It is a rock beast!
20. The hound will dash at the flare.
21. Cheer! The beast fell.
22. The drake will soar in the air.
23. The mite herd is near.
24. Have no fear. Hold the ridge.
25. The gorge is deep. No beast can cross it.
26. Keep an eye on the road. A shade can hide in the smoke.
27. The knight is back. A dart will not harm it.
28. The worst wave is next. Be clear on the plan.
29. Share the work. Do not use just one kind.
30. The beast will glare and paw the dirt.
31. Do not let the hound slip past.
32. The trap is a snare. It will stop the rush.
33. The hound has a sharp bite.
34. Clear the road. Then clear the next.
35. The beast will veer at the bend.
36. Keep the flare safe. It is the last hope.
37. One hound is near. The pack is near too.
38. Hit the beast with a shock. It will freeze for a bit.
39. The ridge is steep. The beast will charge down it.
40. Strike the beast at the bend, not on the run.
41. Think it out. A trap for the beast.
42. Make the first move.
43. The hound is quick. It will not wait.
44. Stop the beast first. Then the hound.
45. Hold the flare. Do not let them win.
46. A deer? No! It is a hound!
47. The trap can not stop the drake. The drake is in the air.
48. The flare is safe. Good job!
<!-- end check -->

## Scout reports

Same design as Lava Steps and Obsidian Hall (DESIGN.md 23): a card before Waves 3, 5 and 7; reports for Waves 2, 4 and 6 are written too. Each names the types in the next wave in the order they come, gives no tower hint, and is the same on every difficulty (Easy has no drakes, so its cards skip "the drake"; stage 2 writes the Easy lines from the Easy waves). The texts follow the draft waves (`tools/power-plan/step9w5l4/waves_draft.json`); stage 2 checks each against the final waves in code.

<!-- check: w5-l4 -->
> Wave 2. First up is the mite herd. Then come the knight, the shade and the rock beast. A new beast is at the back.
> Wave 3. The scout saw the rock beast first. Then come the hound pack, the drake, the mite herd, the knight and the shade.
> Wave 4. First up is the hound pack. Then come the rock beast, the shade, the drake, the mite herd and the knight.
> Wave 5. The shade will slip out first! The rock beast, the hound pack, the knight, the mite herd and the drake come next.
> Wave 6. First up is the knight. Next are the hound pack, the rock beast, the drake, the shade and the mite herd.
> Wave 7. The rock beast will charge out first. The hound pack, the shade, the knight, the drake and the mite herd come next.
> What will come first?
<!-- end check -->

| Before wave | Right | Wrong choices |
|---|---|---|
| 2 | mite | knight, beast |
| 3 | beast | hound, drake |
| 4 | hound | beast, shade |
| 5 | shade | beast, knight |
| 6 | knight | hound, drake |
| 7 | beast | hound, mite |

## Intel cards and tower card (World 5: no audio)

The names (Rock Charger, Ember Hound, Shock Trap, Storm Trap, Overload Trap) are titles, shown as on every card; the text under each is checked.

- **Rock Charger:** A beast of rock. It has a big horn. If you hit it, it will charge and run fast. A shock or a stun will stop the charge.
- **Ember Hound:** A hound of hot ash. The pack is fast. It can leap a trap or a block on the road. A flame will not harm it much, and a trap will not stop it. (changed Dec 18, S-284: the pack leaps road traps and the Golem)
- **Shock Trap:** Set it on the road. It will zap a beast on it and stop it cold for a bit. Two at most.
- **Storm Trap:** A wide trap.
- **Overload Trap:** It can zap hard, but it will stun less.

<!-- check: w5-l4 -->
> A beast of rock. It has a big horn. If you hit it, it will charge and run fast. A shock or a stun will stop the charge.
> A hound of hot ash. The pack is fast. It can leap a trap or a block on the road. A flame will not harm it much, and a trap will not stop it.
> Set it on the road. It will zap a beast on it and stop it cold for a bit. Two at most.
> A wide trap.
> It can zap hard, but it will stun less.
<!-- end check -->
