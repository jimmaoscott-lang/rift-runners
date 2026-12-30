# AI Studio Prompts

Claude writes each prompt. Mr. Scott copies everything inside the prompt box into Google AI Studio (the `rift-runners-studio` app), lets it build, plays the change, and syncs to GitHub after the last prompt of the batch (or right away when a prompt says "Sync now"). The next Claude chat tests it against the "Done when" list. Rules for writing prompts are in `CLAUDE.md` ("Writing AI Studio prompts").

Newest at the top.

**Ready:** when the picture quota is back: S-584 (two pictures), then S-585 (two pictures). S-574 any time. S-93, S-118, S-132, S-133, S-185, S-535 to S-537 and S-570 are cancelled; never run them.

S-478 to S-508, S-510, S-511, S-515 to S-529, S-531 to S-534, S-538 to S-541, S-550 to S-569, S-571 to S-573, S-575 to S-583, S-586 and S-587 are built and tested (S-487, S-509, S-512 to S-514, S-530 and S-535 to S-537 are cancelled). Do not run them again.

S-447 to S-477 are built and tested. Do not run them again. Finished prompts are in the [archive](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md).

---

## Template

```
S-##: <title>
Status: ready | sent | built | tested
Goes with: CHECKLIST step, test report problem number

PASTE INTO AI STUDIO:
<the prompt>

CLAUDE TESTS AFTER:
<what Claude checks in the next session>
```

---

# Ready: the last World 8 pictures

S-586 and S-587 pass ([Test 273](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) and are in the [archive](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md). Three of the five S-584 pictures came in with that sync and are good. The rules of the look: [the cutscene look](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/CUTSCENE-LOOK.md).

**Order:**
1. **When your picture quota is back:** S-584 (the two World 8 pictures still missing), sync, then S-585 (two pictures with a clean cheek), sync. Four pictures in all.
2. S-574 any time.

## S-584: The last two World 8 cutscene pictures in the World 1 to 3 look. Sync now

Status: ready (written again December 30 after Test 273: three of the first five pictures are already in the game, so this paints only the two that are missing)
Prewritten code: no (art and six picture lines)
Goes with: Mr. Scott's decision, December 30 ([the look](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/CUTSCENE-LOOK.md)); Test 273, problem 1

PASTE INTO AI STUDIO:

```
Task S-584: paint the last two World 8 cutscene pictures in the World 1 to 3 look and put them in their scenes. Do only this task. Files: two new pictures in src/assets/images/, the six "image" lines named below in src/data/level1.ts, docs/SESSION-LOG.md.

Three World 8 pictures from an earlier try are already in the game and are good: cutscene_w8_l3_victory_r1, cutscene_w8_l4_opening_r1 and cutscene_w8_l5_opening_r1. Do not paint them again and do not change their lines.

FIRST read docs/CUTSCENE-LOOK.md in the director's repo (jimmaoscott-lang/rift-runners, main) and follow every line of it for both pictures: the three reference pictures to pass every time, the seven rules of the look, and the rules that stay.

THE SEVEN RULES IN SHORT (the page has the full text): 1. The Runner is as tall as the Warden, all black with long sleeves, seen only from behind. 2. The camera is at eye level just behind the two people, who are big and in front; never a view from above. 3. We see the Warden's face. 4. A defeat is an action picture. 5. The picture is dark with one bright color through it. 6. Every rift is a round purple swirl. 7. Threats are big and close.

THE WARDEN'S FACE: her cheek and jaw are clean, with no scratch, no scar and no mark. Her only mark is the old pale scar over her left eyebrow, and it is never red.

WORLD 8 is the Rift Core, where the rifts begin: a bare plain of cracked gray-brown rock that ends at a cliff, under a dark violet and deep red sky with no sun. The camp is one stone lamp post with a warm lantern. The one bright color is violet: the clusters of pale violet crystal and the light of the rifts. Mood picture, pass it as a fourth reference: src/assets/images/cutscene_w8_l5_opening_r1_1798657136585.jpg (take the place, the colors, the two people and the round rifts).

THE TWO PICTURES. Creature game pictures are in src/assets/images/; pass each one named as a reference too. Picture 2 replaces the trial defeat picture C-1.
1. cutscene_w8_l4_victory_r1: the hollow is bright again with many small warm lanterns. The Warden and the Runner stand on the rim and look at the last place, far away: two small round rifts and a deep round pit with pale violet light coming up out of it.
2. cutscene_w8_defeat_r1: an action picture (rule 4). The cracked plain by the cliff. A Void Hulk, huge and close, smashes the stone lamp post with one arm, and the lantern and chips of stone fly (sprite_void_hulk_1798226902733.jpg). A Rift Wraith flies in behind it (sprite_rift_wraith_1798226765276.jpg), and one round rift swirls far behind. The Warden stands with her feet apart and her staff raised, and a bright cyan arc of light shields her and the Runner.

Each picture: wide, 16:9, saved as JPG at 1280 pixels wide, under 250 KB. No words, letters or numbers.

PUT THEM IN. In src/data/level1.ts change only the "image" value of these beats to the new file's path. Change nothing else in the file:
- w8-l04-vic-v1-1 gets picture 1
- w8-l01-def-v1-1, w8-l02-def-v1-1, w8-l03-def-v1-1, w8-l04-def-v1-1, w8-l05-def-v1-1 get picture 2

Leave alone: every other picture, the battle maps, the videos, src/data/cutsceneScripts.ts, src/data/cutsceneCues.ts, the voice clips, the battle and the numbers. Do not touch w8-l05-vic-v1-1 or public/assets/video/w8-boss-victory.mp4. Do not delete any old picture.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-584: the last two World 8 cutscene pictures (l4 victory, defeat) painted again in the World 1 to 3 look."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. In both pictures the Runner is as tall as the Warden, all black, seen from behind, and you can see the Warden's face.
3. Both pictures are dark with violet light, and every rift is a round swirl.
4. A loss on any World 8 level shows the new action picture, and a win on the boss level still plays its video.
5. No letters and no extra people. If a picture is wrong, tell AI Studio which one to paint again and which rule it broke.

CLAUDE TESTS AFTER:
Only the six image lines changed in level1.ts; sizes; Claude looks at each picture against the seven rules and its scene words; `cutscenes_world.py` with W=8 and PICS=1 at both sizes; `cutscene_crop.py`.


---

## S-585: Paint two World 8 openings again, with no marks on the Warden's cheek. Sync now

Status: ready (a second picture added December 30 after Test 273)
Prewritten code: no (two pictures and two picture lines)
Goes with: Test 272, problem 3; Test 273, problem 2; the Warden rule of [the cutscene look](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/CUTSCENE-LOOK.md)

PASTE INTO AI STUDIO:

```
Task S-585: paint the Rift Edge opening and the Blackout Hollow opening once more, each with a clean cheek on the Rift Warden. Do only this task. Files: two new pictures in src/assets/images/, two "image" lines in src/data/level1.ts, docs/SESSION-LOG.md.

FIRST read docs/CUTSCENE-LOOK.md in the director's repo (jimmaoscott-lang/rift-runners, main) and follow every line of it.

THE ONE CHANGE, in both pictures: the Rift Warden's cheek and jaw are clean, with no scratch, no scar and no red mark. Her only mark is the old pale scar over her left eyebrow, and it is never red. For her face, pass src/assets/images/cutscene_opening_warden_1795457392314.jpg both times.

PICTURE 1. cutscene_w8_l1_opening_r2: the same picture as src/assets/images/cutscene_w8_l1_opening_r1_1798656734911.jpg. Pass that picture as a reference and keep its place, its people, its creatures, its two round rifts, its Photon Cannon, its lamp post and its colors.

PICTURE 2. cutscene_w8_l4_opening_r2: the same picture as src/assets/images/cutscene_w8_l4_opening_r1_1798657126425.jpg. Pass that picture as a reference and keep its place, its people, its three Gloom Moths on the road, its Prism Drake in the air, its Nova Bomb, its lamp post and its colors.

Each picture: wide, 16:9, saved as JPG at 1280 pixels wide, under 250 KB. No words, letters or numbers.

PUT THEM IN. In src/data/level1.ts change only the "image" value of these two beats to the new file's path. Change nothing else in the file:
- w8-l01-open-v1-1 gets picture 1
- w8-l04-open-v1-1 gets picture 2

Leave alone: every other picture, the battle maps, the videos, src/data/cutsceneScripts.ts, src/data/cutsceneCues.ts, the voice clips, the battle and the numbers. Do not delete any old picture.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-585: Rift Edge and Blackout Hollow opening pictures painted again with a clean cheek on the Warden."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. Both openings look the same as before, and the Warden's cheek has no marks.

CLAUDE TESTS AFTER:
Only two image lines changed; the sizes; Claude looks at her face up close in both.

---

# Ready: one prompt for the teacher page

The cutscenes are finished in all eight worlds ([Test 269](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)). S-574 makes the game save the four things the teacher page still needs. Run it before the first student plays, because the game cannot fill them in later.

## S-574: Four more things in the teacher record

Status: ready
Prewritten code: yes ([studio-code/S-574](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-574); tested on Studio 1edd2d5)
Goes with: Mr. Scott's yes, December 29; the [teacher page plan](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/TEACHER-REPORT.md)

PASTE INTO AI STUDIO:

```
Task S-574: the teacher record also saves unfinished battles, what got past and the towers standing, missed words now read right, and Battle Order answers. Students see no change. Do only this task. Files: src/lib/teacherReport.ts, src/game/CanvasBattleEngine.ts, src/components/ResultsScreen.tsx, src/App.tsx, src/components/BattleOrderCard.tsx, BUILD.md, docs/SESSION-LOG.md.

This is prewritten code in the director's repo (jimmaoscott-lang/rift-runners, main): studio-code/S-574/. Read its README.md first.
1. Apply every edit in these five files exactly, in order: teacherReport.ts.edits.txt (15), CanvasBattleEngine.ts.edits.txt (3), ResultsScreen.tsx.edits.txt (1), App.tsx.edits.txt (1), BattleOrderCard.tsx.edits.txt (3).
2. In BUILD.md, next to the teacher record rules, add: "The teacher record also holds unfinished battles, the creatures that reached the Anchor, the towers standing at the end, missed words now read right, and Battle Orders right on the first pick (Mr. Scott, Dec 29, S-574). Never add names, recordings, seconds per word, or what the mic heard."

Leave alone: every rule and number of the battle, the Sheet address, speech checking, voice fits, Spanish supports, the shop, words, pictures, sounds and videos.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-574: four more things in the teacher record (studio-code/S-574)."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Nothing looks different in the game.
2. Sync.

CLAUDE TESTS AFTER:
`apply_edits_check.py`; `s574.test.mts` 19 of 19; `s574_record.py` 9 of 9 at both sizes.
