# W5-L3 Obsidian Hall: battle orders and scout reports (draft)

Written December 16, 2026 (Claude, Opus), with the W5-L3 brief (`docs/BRIEF-W5-L3.md`). Checked with `tools/word_plan/check_passages.py` (0 flags). Keys and tap choices: `tools/battle-orders/w5l3_orders.py`.

No plural or -s endings (they wait for World 7), so creature types are named in the singular. Names on the cards: the Obsidian Knight is "the knight", the Smoke Shade (code id `smokephantom`; renamed by Mr. Scott, Dec 16) "the shade", the Lava Drake "the drake", the Spark Mite "the mite" or "the mite herd", the Magma Slug "the slug", the Ash Imp "the imp" or "the imp flock". The Prism Tower's shot is "the beam" (prism has two syllables). The Sentinel Lens is "an eye" ("Keep an eye on the road", as on Barnacle Wreck; lens fails the check as len plus s). The Anchor is "the throne". "Hall" fails the check (a says /aw/ before ll; only wall passes, by the w rule), so no card says hall. No "gun", "fire" or "lava".

## Battle orders (48, 5 a battle)

<!-- check: w5-l3 -->
1. Hold the throne. Do not let them pass.
2. The knight has a thick shell. Aim the beam at it.
3. A shade is in the smoke. You can not see it.
4. Keep an eye on the road. Then you will see the shade.
5. The west road and the east road join. Hold the join.
6. A dart will not harm the knight.
7. The beam can jump from beast to beast.
8. The first wave is here. Get set!
9. Watch the west road.
10. Watch the east road too.
11. The shade will swarm the throne.
12. Sound the horn. Warn the squad.
13. More will come. Hold firm.
14. Score a hit on the knight.
15. The knight is slow, but it is hard to stop.
16. The shade is quick. Keep an eye out for it.
17. Keep a store of cash for the next wave.
18. Short on cash? Read a rune.
19. A worm in the wall? No! It is a shade!
20. Want more? Read more.
21. The imp flock will soar up high.
22. The drake will roar and dive.
23. Hit the drake with a burst.
24. The slug is back. Use frost.
25. Flame will not hurt a mite.
26. The floor is black glass.
27. Swap the beam to the knight.
28. The worst wave is next.
29. The knight wore black.
30. Stand by the wall and aim.
31. The pool is hot. Stay back from the edge.
32. The mite herd is on the way.
33. The beam will hit three in a row.
34. Keep the throne safe. It is worth it.
35. The shade can slip past. Look hard.
36. Keep an eye on the join.
37. The knight is big and slow. Wear it down.
38. The war horn will sound. Get set!
39. A good shot. The knight fell.
40. Think it out. A beam for the knight.
41. Make the first move.
42. The smoke is thick. A shade is in it.
43. Watch for the shade at the back of the pack.
44. Hit the knight first. Then the shade.
45. Hold the throne. Do not let them win.
46. A wasp? No! It is an imp!
47. The world is at war. Do your work.
48. The throne is safe. Good job!
<!-- end check -->

## Scout reports

Same design as Lava Steps (DESIGN.md 23): a card before Waves 3, 5 and 7; reports for Waves 2, 4 and 6 are written too. Each names the types in the next wave in the order they come, gives no tower hint, and is the same on every difficulty. The texts follow the draft waves (`tools/power-plan/step9w5l3/waves_draft.json`); stage 2 checks each against the final waves in code.

<!-- check: w5-l3 -->
> Wave 2. First up is the imp flock. Then come the drake, the mite herd and the knight. A new beast is at the back.
> Wave 3. The scout saw the shade first. Then come the knight, the slug, the imp, the drake and the mite herd.
> Wave 4. First up is the knight. Then come the slug, the shade, the mite herd, the drake and the imp.
> Wave 5. The mite herd will rush out first! The knight, the shade, the drake, the slug and the imp come next.
> Wave 6. First up is the drake. Next are the shade, the knight, the imp flock, the slug and the mite herd.
> Wave 7. The knight will march out first. The shade, the drake, the mite herd, the slug and the imp come next.
> What will come first?
<!-- end check -->

| Before wave | Right | Wrong choices |
|---|---|---|
| 2 | imp | drake, knight |
| 3 | shade | knight, mite |
| 4 | knight | slug, shade |
| 5 | mite | knight, drake |
| 6 | drake | shade, slug |
| 7 | knight | shade, mite |
