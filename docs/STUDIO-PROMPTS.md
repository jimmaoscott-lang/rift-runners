# AI Studio Prompts

Claude writes each prompt. Mr. Scott copies everything inside the prompt box into Google AI Studio (the `rift-runners-studio` app), lets it build, plays the change, and syncs to GitHub after the last prompt of the batch (or right away when a prompt says "Sync now"). The next Claude chat tests it against the "Done when" list. Rules for writing prompts are in `CLAUDE.md` ("Writing AI Studio prompts").

Newest at the top.

**Ready:** S-586, then S-587 (no picture quota needed). When the picture quota is back: S-584, then S-585. S-574 any time. S-93, S-118, S-132, S-133, S-185, S-535 to S-537 and S-570 are cancelled; never run them.

S-478 to S-508, S-510, S-511, S-515 to S-529, S-531 to S-534, S-538 to S-541, S-550 to S-569, S-571 to S-573, S-575 to S-583 are built and tested (S-487, S-509, S-512 to S-514, S-530 and S-535 to S-537 are cancelled). Do not run them again.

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

# Ready: the last World 8 pictures, a clip fix and a caption fix

Worlds 5, 6 and 7 and the first half of World 8 are painted and pass ([Test 272](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)); S-577 to S-583 are in the [archive](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md). The rules of the look: [the cutscene look](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/CUTSCENE-LOOK.md).

**Order:**
1. **Now, no picture quota needed:** S-586 (four voice clips, sync), then S-587 (caption timing), then sync.
2. **When your picture quota is back:** S-584 (the five World 8 pictures that S-583 did not reach), sync, then S-585 (one picture), sync.
3. S-574 any time.

## S-586: Four World 7 voice clips with the silence cut off. Sync now

Status: ready
Prewritten: yes, four finished clips ([studio-code/S-586](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-586); made from Studio 34a8f9a)
Goes with: Mr. Scott, December 30 (a long silence before the words in World 7); Test 272, problem 1

PASTE INTO AI STUDIO:

```
Task S-586: replace four World 7 cutscene voice clips with the same clips, silence cut off. Do only this task. Files: four files in public/assets/audio/tts-cache/, docs/SESSION-LOG.md.

The four finished clips are in the director's repo (jimmaoscott-lang/rift-runners, main): studio-code/S-586/. Read its README.md first. Copy each one over the file of the same name in public/assets/audio/tts-cache/, byte for byte:
- Leda_w7-l01-vic-v2-2.mp3 (99,885 bytes)
- Leda_w7-l02-vic-v2-1.mp3 (79,725 bytes)
- Leda_w7-l02-vic-v2-2.mp3 (112,557 bytes)
- Leda_w7-l03-vic-v2-1.mp3 (75,693 bytes)

Do not record, edit, convert or compress them. Do not record any voice line. If you cannot copy a file byte for byte, stop and tell Mr. Scott.

Leave alone: every other clip, every picture, all code, the words and the numbers.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-586: four World 7 cutscene clips with the silence cut off (studio-code/S-586)."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. Win Rune Hall (World 7, Level 2): the Rift Warden starts speaking right away in both victory scenes.

CLAUDE TESTS AFTER:
The four files equal Claude's byte for byte; `s587_cues.py` with W=7, levels 1 to 3.

---

## S-587: The second caption comes up when its own words begin

Status: ready
Prewritten code: yes ([studio-code/S-587](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-587); tested on Studio 34a8f9a with S-586 in)
Goes with: Mr. Scott, December 30 (captions out of step with the voice); Test 272, problem 2

PASTE INTO AI STUDIO:

```
Task S-587: in a cutscene, the second caption comes up when its own words begin. Do only this task. S-586 must already be built. Files: one new file src/data/cutsceneCues.ts, src/components/CutscenePlayer.tsx, BUILD.md, docs/SESSION-LOG.md.

This is prewritten code in the director's repo (jimmaoscott-lang/rift-runners, main): studio-code/S-587/. Read its README.md first.
1. Copy cutsceneCues.ts to src/data/cutsceneCues.ts exactly. Do not retype, reorder or change a number.
2. Apply the two edits in CutscenePlayer.tsx.edits.txt to src/components/CutscenePlayer.tsx, in order. Each FIND appears once. If a FIND is not in the file, stop and tell Mr. Scott.
3. In BUILD.md, under Mr. Scott's decisions, add: "Cutscene captions (Mr. Scott and Claude, Dec 30, S-587): the second caption of a scene comes up at the time in src/data/cutsceneCues.ts, measured from the recorded clip. Never edit that table by hand. When a cutscene clip is recorded again, the director makes a new table."

Do not copy s587.test.mts.

Leave alone: the words, the Spanish captions, the voice clips, the pictures, the videos and their captions, the Next and Skip buttons, the wait after the voice ends, and everything outside the cutscene player.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-587: the second caption comes up when its own words begin (studio-code/S-587)."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync (after this one, with S-586 if you have not synced yet).
2. Watch three or four scenes with the sound on: the caption changes as the Rift Warden starts the sentence it shows. If one scene is clearly off, tell Claude its level and whether it is the opening, the victory or the defeat.

CLAUDE TESTS AFTER:
`apply_edits_check.py`; `s587.test.mts` 9 of 9; `s587_cues.py` on Worlds 4, 7 and 8 at both sizes.

---

## S-584: World 8 cutscene pictures in the World 1 to 3 look, part 2 (5 pictures). Sync now. Not run yet (picture quota)

Status: ready
Prewritten code: no (art and nine picture lines)
Goes with: Mr. Scott's decision, December 30 ([the look](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/CUTSCENE-LOOK.md))

PASTE INTO AI STUDIO:

```
Task S-584: paint five World 8 cutscene pictures again in the World 1 to 3 look and put them in their scenes. Do only this task. S-583 must already be built. Files: five new pictures in src/assets/images/, the nine "image" lines named below in src/data/level1.ts, docs/SESSION-LOG.md.

FIRST read docs/CUTSCENE-LOOK.md in the director's repo (jimmaoscott-lang/rift-runners, main) and follow every line of it for every picture: the three reference pictures to pass every time, the seven rules of the look, and the rules that stay.

THE SEVEN RULES IN SHORT (the page has the full text): 1. The Runner is as tall as the Warden, all black with long sleeves, seen only from behind. 2. The camera is at eye level just behind the two people, who are big and in front; never a view from above. 3. We see the Warden's face. 4. A defeat is an action picture. 5. The picture is dark with one bright color through it. 6. Every rift is a round purple swirl. 7. Threats are big and close.

WORLD 8 is the Rift Core, where the rifts begin: a bare plain of cracked gray-brown rock that ends at a cliff, under a dark violet and deep red sky with no sun. The camp is one stone lamp post with a warm lantern. The one bright color is violet: the clusters of pale violet crystal and the light of the rifts. Mood picture, pass it as a fourth reference: src/assets/images/cutscene_w8_l1_opening_c1_1798649915689.jpg (trial C-1: take the place, the colors and the two people; do not copy its rifts, which are flames).

THE FIVE PICTURES. Creature and tower game pictures are in src/assets/images/; pass each one named as a reference too. Picture 5 replaces the trial defeat picture C-1.
1. cutscene_w8_l3_victory_r1: the water is flat and still and the rift is closed and gone. The Warden and the Runner stand at the top of a steep slope and look down into a deep, dark hollow. One small lantern shines on its floor.
2. cutscene_w8_l4_opening_r1: Blackout Hollow. The floor of a deep hollow with steep brown rock walls. Most lights are out, and the staff and the lantern light the two people. Three big dark Gloom Moths crawl along the road right at them, close (sprite_gloom_moth_1798404982204.jpg), one Prism Drake with pale scales flies low over them (sprite_prism_drake_1798405163249.jpg), and a Nova Bomb, a huge dark metal ball in a frame, stands beside them (sprite_nova_bomb_1798404861982.jpg).
3. cutscene_w8_l4_victory_r1: the hollow is bright again with many small warm lanterns. The Warden and the Runner stand on the rim and look at the last place, far away: two small round rifts and a deep round pit with pale violet light coming up out of it.
4. cutscene_w8_l5_opening_r1: the Heart of the Rift. A deep round pit with violet light inside, and one round rift swirling at each side of the plain. The Heart, a giant black beast with horns, a mane of black crystal shards and one bright violet crack down its chest, climbs out of the pit and towers over the two people (sprite_rift_behemoth_1798512013508.jpg). One Rift Champion in dark violet plates with a round shield stands at each side of it (sprite_rift_champion_1798502549541.jpg), and a Photon Fortress, a small round castle with a lamp on top, shines warm white beside them (sprite_photon_fortress_1798502295624.jpg). Serious and tense, with no gore.
5. cutscene_w8_defeat_r1: an action picture (rule 4). The cracked plain by the cliff. A Void Hulk, huge and close, smashes the stone lamp post with one arm, and the lantern and chips of stone fly (sprite_void_hulk_1798226902733.jpg). A Rift Wraith flies in behind it (sprite_rift_wraith_1798226765276.jpg), and one round rift swirls far behind. The Warden stands with her feet apart and her staff raised, and a bright cyan arc of light shields her and the Runner.

PUT THEM IN. In src/data/level1.ts change only the "image" value of these beats to the new file's path. Change nothing else in the file:
- w8-l03-vic-v1-1 gets picture 1
- w8-l04-open-v1-1 gets picture 2
- w8-l04-vic-v1-1 gets picture 3
- w8-l05-open-v1-1 gets picture 4
- w8-l01-def-v1-1, w8-l02-def-v1-1, w8-l03-def-v1-1, w8-l04-def-v1-1, w8-l05-def-v1-1 get picture 5

Leave alone: every other picture, the battle maps, the videos, src/data/cutsceneScripts.ts, the voice clips, the battle and the numbers. Do not touch w8-l05-vic-v1-1 or public/assets/video/w8-boss-victory.mp4. Do not delete any old picture.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-584: World 8 cutscene pictures part 2 (l3 victory, l4 opening, l4 victory, l5 opening, defeat) painted again in the World 1 to 3 look."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. In every picture the Runner is as tall as the Warden, all black, seen from behind, and you can see the Warden's face.
3. The camera is at eye level, the creatures are big and close, and every rift is a round swirl.
4. Every picture is dark with violet light.
5. A loss on any World 8 level shows the new action picture, and a win on the boss level still plays its video.
6. No letters and no extra people. If one picture is wrong, tell AI Studio which one to paint again and which rule it broke.

CLAUDE TESTS AFTER:
Only the nine image lines changed in level1.ts; sizes; Claude looks at each picture against the seven rules and its scene words; `cutscenes_world.py` with W=8 and PICS=1 at both sizes; `cutscene_crop.py`.


---

## S-585: Paint the Rift Edge opening again, with no marks on the Warden's cheek. Sync now

Status: ready
Prewritten code: no (one picture and one picture line)
Goes with: Test 272, problem 3; the Warden rule of [the cutscene look](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/CUTSCENE-LOOK.md)

PASTE INTO AI STUDIO:

```
Task S-585: paint the Rift Edge opening picture once more, with a clean cheek on the Rift Warden. Do only this task. Files: one new picture in src/assets/images/, one "image" line in src/data/level1.ts, docs/SESSION-LOG.md.

FIRST read docs/CUTSCENE-LOOK.md in the director's repo (jimmaoscott-lang/rift-runners, main) and follow every line of it.

THE PICTURE. cutscene_w8_l1_opening_r2: the same picture as src/assets/images/cutscene_w8_l1_opening_r1_1798656734911.jpg. Pass that picture as a reference and keep its place, its people, its creatures, its two round rifts, its Photon Cannon, its lamp post and its colors. Change one thing: the Rift Warden's cheek and jaw are clean, with no scratch, no scar and no red mark. Her only mark is the old pale scar over her left eyebrow, and it is never red. Also pass src/assets/images/cutscene_opening_warden_1795457392314.jpg for her face.

Wide picture, 16:9, saved as JPG at 1280 pixels wide, under 250 KB. No words, letters or numbers.

PUT IT IN. In src/data/level1.ts change only the "image" value of the beat w8-l01-open-v1-1 to the new file's path. Change nothing else in the file.

Leave alone: every other picture, the battle maps, the videos, src/data/cutsceneScripts.ts, the voice clips, the battle and the numbers. Do not delete any old picture.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-585: Rift Edge opening picture painted again with a clean cheek on the Warden."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. The Rift Edge opening looks the same as before, and the Warden's cheek has no marks.

CLAUDE TESTS AFTER:
Only one image line changed; the size; Claude looks at her face up close.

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
