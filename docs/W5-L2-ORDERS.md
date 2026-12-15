# W5-L2 Lava Steps: battle orders and scout reports (draft)

Written December 15, 2026 (Claude, Opus), with the W5-L2 brief (`docs/BRIEF-W5-L2.md`). Checked with `tools/word_plan/check_passages.py`. Keys and tap choices: `tools/battle-orders/w5l2_orders.py`.

No plural or -s endings (they wait for World 7), so a creature type is named in the singular ("the drake", "the mite herd", "the imp flock"). Names on the cards: the Lava Drake is "the drake", the Cinder Swarm is "the mites" (question 2 of the brief; if Mr. Scott keeps the name Cinder Swarm, "mites" becomes "small beasts" at stage 2), the Magma Slug "the slug", the Ash Imp "the imp", the Barnacle Brute "the brute", the Tide Runner "the quick beast", the Jelly Drifter "the float beast". The Rocket Launcher's shot is "a burst" (rocket has two syllables, taught in World 6). The Anchor is "the shrine". No "gun" and no "fire" in reading text.

## Battle orders (48, 5 a battle)

<!-- check: w5-l2 -->
1. Hold the shrine. Do not let them pass.
2. A drake is up. Aim a burst at it.
3. The drake has thick skin. Hit it hard.
4. Flame will not hurt a mite.
5. A mite is quick. Zap the mite herd on the road.
6. Do not set a trap on the bridge.
7. The road will bend at the cliff. Hold the bend.
8. The step is hot. Stay back from the edge.
9. The first wave is here. Get set!
10. The third step is steep. Look out.
11. Burst the drake. Bring it down.
12. The mite herd will swirl down the step.
13. The mite herd is on the way.
14. The drake will curve in from the west.
15. Stand firm. Do not run.
16. The hot pool will burn. Do not set up by it.
17. Hit the drake first. Then the mite herd.
18. The slug is back. Use frost.
19. Fog on the road will keep the slug weak.
20. A bird? No! It is a drake!
21. Turn and face them.
22. The dirt is black with ash.
23. The imp is fast. Shoot it down.
24. A float beast is up. Zap will not harm it.
25. Do not spend it all at the start.
26. Short on cash? Read a rune.
27. The step is slick with ash.
28. A big drake is at the back of the pack.
29. Burst them at the turn.
30. They lurk at the top step.
31. The mite herd will churn up the dirt.
32. The brute has a thick shell. Flame will melt it.
33. Hold the bend by the pool.
34. The surge is close! Get set!
35. Hurl a burst at the drake.
36. The third wave will be big.
37. A drake is up high. Look up!
38. Keep the burst on the drake.
39. The ash is thick. A storm is close.
40. A good shot. The drake fell.
41. The mite herd will hurt the shrine. Stop it!
42. Think it out. A burst for the drake.
43. The quick beast is on the road. Slow it down.
44. Stand on the step and aim.
45. Turn the burst on the first drake.
46. Each step down is a step close to the shrine.
47. The hot rock will burn. Cross on the bridge.
48. The shrine is safe. Good job!
<!-- end check -->

## Scout reports (new at W5-L2)

One scout report card before Waves 3, 5 and 7 (the card schedule: scout, order, scout, order, scout). Reports for Waves 2, 4 and 6 are written too, so a later change to the schedule needs no new text. Each report lists the creature types of the next wave in the order they come, gives no tower hint, and is the same on every difficulty (Easy has smaller flocks, the same types in the same order). Then one question: "What will come first?" with three choices: the right one, one that comes later in the same wave, and one more from the same wave. The texts follow the draft waves (`tools/power-plan/step9w5l2/waves_v3.json`); stage 2 checks each report against the final waves in code.

<!-- check: w5-l2 -->
> Wave 2. First up is the slug. Then come the quick beast, the imp, the drake and the brute. A new beast is at the back.
> Wave 3. The scout saw the mite herd first. Then come the drake, the quick beast, the brute, the float beast and the imp.
> Wave 4. First up is the drake. Then come the slug, the mite herd, the float beast, the quick beast, the brute and the imp.
> Wave 5. First up is the slug. Next are the brute, the drake, the mite herd, the float beast, the imp and the quick beast.
> Wave 6. First up is the imp flock. Then come the drake, the mite herd, the float beast, the quick beast, the brute and the slug.
> Wave 7. The drake will burst out first! The mite herd, the brute, the slug, the float beast, the quick beast and the imp come next.
> What will come first?
<!-- end check -->

| Before wave | Right | Wrong choices |
|---|---|---|
| 2 | slug | imp, drake |
| 3 | mite | drake, imp |
| 4 | drake | slug, mite |
| 5 | slug | brute, imp |
| 6 | imp | drake, slug |
| 7 | drake | mite, brute |
