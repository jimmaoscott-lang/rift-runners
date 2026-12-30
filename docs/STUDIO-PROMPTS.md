# AI Studio Prompts

Claude writes each prompt. Mr. Scott copies everything inside the prompt box into Google AI Studio (the `rift-runners-studio` app), lets it build, plays the change, and syncs to GitHub after the last prompt of the batch (or right away when a prompt says "Sync now"). The next Claude chat tests it against the "Done when" list. Rules for writing prompts are in `CLAUDE.md` ("Writing AI Studio prompts").

Newest at the top.

**Ready:** Batch 3 (S-571, S-572, S-573, S-565, S-566, S-567). S-93, S-118, S-132, S-133, S-185, S-535 to S-537 and S-570 are cancelled; never run them.

S-478 to S-508, S-510, S-511, S-515 to S-529, S-531 to S-534, S-538 to S-541, S-550 to S-564, S-568 and S-569 are built and tested (S-487, S-509, S-512 to S-514, S-530 and S-535 to S-537 are cancelled). Do not run them again.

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

# Ready: the last cutscenes (six prompts in one batch)

Worlds 6 and 7 are in ([Test 265](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), [Test 266](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)). Batch 3 is three small fixes (S-571, S-572, S-573) and then World 8 (S-565 to S-567). S-570 is cancelled (Mr. Scott, Dec 29: the two World 7 pictures stay). Run them in the order on this page. Each World 8 prompt says "Sync now".

## Batch 3: three small fixes, then World 8

## S-571: Two tiny fixes

Status: ready
Prewritten code: yes ([studio-code/S-571](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-571); tested on Studio d1d4f74)
Goes with: Mr. Scott's list cleanup, December 29

PASTE INTO AI STUDIO:

```
Task S-571: three made-up words become tap only, and one line under the Forge uses plain words. Do only this task. Files: src/data/level1.ts, src/components/RuneForgePanel.tsx, BUILD.md, docs/SESSION-LOG.md.

This is prewritten code in the director's repo (jimmaoscott-lang/rift-runners, main): studio-code/S-571/. Read its README.md first.
1. Apply the three edits in studio-code/S-571/level1.ts.edits.txt exactly. They add "noSpeak: true" to whum, glooch and praif.
2. Apply the one edit in studio-code/S-571/RuneForgePanel.tsx.edits.txt exactly.
3. In BUILD.md, under Mr. Scott's decisions, add: "whum, glooch and praif are tap only, because the mic refused right readings of them (Claude, Dec 29, S-571)."

Leave alone: every other word, the speech checking code, voice fits, Spanish supports, the battle, save data, pictures, sounds and videos.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-571: whum, glooch and praif are tap only; plain voice check line (studio-code/S-571)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. With the mic on, the small line under the Forge says "Voice check: on".

CLAUDE TESTS AFTER:
`apply_edits_check.py`; the three words carry noSpeak; no other word changed.

---

## S-572: Battle minutes stop when the tab is hidden

Status: ready (after S-571)
Prewritten code: yes ([studio-code/S-572](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-572); tested on Studio d1d4f74)
Goes with: [Test 267](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), problem 1

PASTE INTO AI STUDIO:

```
Task S-572: the minutes in a teacher record leave out time when the tab was hidden. Do only this task. Files: src/lib/teacherReport.ts, BUILD.md, docs/SESSION-LOG.md.

This is prewritten code in the director's repo (jimmaoscott-lang/rift-runners, main): studio-code/S-572/. Read its README.md first.
1. Apply the five edits in studio-code/S-572/teacherReport.ts.edits.txt exactly, in order.
2. In BUILD.md, next to the teacher record rules, add: "Battle minutes in a teacher record leave out time when the tab is hidden or the computer sleeps (Claude, Dec 29, S-572). No clock is shown to students."

Leave alone: every other part of the record, the Sheet address, the battle, speech checking, voice fits, Spanish supports, save data.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-572: battle minutes stop while the tab is hidden (studio-code/S-572)."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Nothing looks different in the game.

CLAUDE TESTS AFTER:
`apply_edits_check.py`; `s572.test.mts` 8 of 8.

---

## S-573: The first word of a scan part gets one free redo

Status: ready (after S-572)
Prewritten code: yes ([studio-code/S-573](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-573); tested on Studio d1d4f74)
Goes with: [Test 268](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), problem 1

PASTE INTO AI STUDIO:

```
Task S-573: in the Rift Scan, the first spoken word of a part gets one free redo when it does not match, because the mic is just opening. Do only this task. Files: src/components/RiftScanScreen.tsx, BUILD.md, docs/SESSION-LOG.md.

This is prewritten code in the director's repo (jimmaoscott-lang/rift-runners, main): studio-code/S-573/. Read its README.md first.
1. Apply the two edits in studio-code/S-573/RiftScanScreen.tsx.edits.txt exactly.
2. In BUILD.md, next to the Rift Scan rules, add: "The first spoken word of a scan part gets one free redo when it does not match, because the mic may cut its start off (Claude, Dec 29, S-573). Every later word counts on the first try."

Leave alone: the scan words, their order, the stories, the questions, the cogs, src/lib/riftScan.ts, src/lib/speech.ts, the tap choices, the record, save data.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-573: the first spoken word of a scan part gets one free redo (studio-code/S-573)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.

CLAUDE TESTS AFTER:
`apply_edits_check.py`; `s573_first_word.py` 5 of 5 at both sizes.

---

## S-565: Record the World 8 cutscene voice lines (23 clips). Sync now

Status: ready to finish, after S-573 (Dec 29: AI Studio reached its limit partway; run it again and it records only the missing clips)
Prewritten code: no (audio only; the lines are in [clips.json](https://github.com/jimmaoscott-lang/rift-runners/blob/main/studio-code/S-558/clips.json))

PASTE INTO AI STUDIO:

```
Task S-565: record the Rift Warden's voice lines for the World 8 cutscenes. Do only this task. S-558 must already be built. Files to add: public/assets/audio/tts-cache/Leda_<id>.mp3 (23 new files) and a docs/SESSION-LOG.md entry. Do not change any code.

The lines are in the director's repo (jimmaoscott-lang/rift-runners, main): studio-code/S-558/clips.json. Record every entry of "w8". Use the "text" and "style" of each entry exactly. Use the Leda voice, mono MP3, 64 kbps, the same settings as the World 5 cutscene clips (S-497). The 23 ids:
- w8-l01-open-v2-1, w8-l01-open-v2-2, w8-l01-vic-v2-1, w8-l01-vic-v2-2, w8-l01-def-v2-1
- w8-l02-open-v2-1, w8-l02-open-v2-2, w8-l02-vic-v2-1, w8-l02-vic-v2-2, w8-l02-def-v2-1
- w8-l03-open-v2-1, w8-l03-open-v2-2, w8-l03-vic-v2-1, w8-l03-vic-v2-2, w8-l03-def-v2-1
- w8-l04-open-v2-1, w8-l04-open-v2-2, w8-l04-vic-v2-1, w8-l04-vic-v2-2, w8-l04-def-v2-1
- w8-l05-open-v2-1, w8-l05-open-v2-2, w8-l05-def-v2-1

The example words in the lines (such as submarine, telescope, centimeter) must be clear, because students read them next. "Wraiths" ends with a soft th and then s: "rayths". It must not sound like "rates".

If some of these 23 files are already in the folder from an earlier sitting, keep them as they are and record only the missing ones.

Checks before you finish:
- Listen to every file to the end. A line of 40 words runs about 13 to 18 seconds. If a clip is cut off, silent, or the voice changes, record it again.
- Loudness: every clip between -17 and -20 LUFS, and no peak above -1 dB, the same as the World 7 clips, which came out right. Turn a loud clip down; do not record it again for that.
- Keep each file under 300 KB.
- If the daily voice limit stops you, stop, name the ids still missing in the session log, and tell Mr. Scott. Do not use a different voice.

Leave alone: every other audio file, every code file, the cutscene words, the pictures and the videos.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-565: 23 Leda cutscene clips recorded for World 8."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. Play the openings of Null Field and Heart of the Rift: Leda speaks each scene to the end. No "Voice unavailable".

CLAUDE TESTS AFTER:
`tools/studio-tests/cutscene_clip_check.py <studio> w8`: 23 good; `cutscene_hear.py <studio> w8 <work folder>`; `s558.test.mts` with CLIPS and WORLDS=w8.

---

## S-566: World 8 cutscene pictures, part 1 (5 pictures). Sync now

Status: ready (after S-565)
Prewritten code: no (art and five picture lines)

PASTE INTO AI STUDIO:

```
Task S-566: paint five World 8 cutscene pictures and put them in their scenes. Do only this task. S-558 must already be built. Files: five new pictures in src/assets/images/, the five "image" lines named below in src/data/level1.ts, one line in BUILD.md, docs/SESSION-LOG.md.

STYLE, the same for all five. Match the World 5 cutscene pictures. Pass these two pictures as references every time: src/assets/images/cutscene_opening_warden_1795457392314.jpg (the Warden) and src/assets/images/cutscene_w5_l1_opening_1798412845755.jpg (the style, the two people and how they stand).
- Semi-realistic dark fantasy digital painting, smooth brushwork, cinematic light, rich depth. No black ink outlines, no cel shading, no cartoon look.
- The Rift Warden: a woman with red hair tied back and an old pale scar over her left eyebrow (never red or fresh; when we see her from the other side, paint no scar, and never a mark on her cheek), steel shoulder plates, a long dark teal coat with crossed brown leather straps, a twisted wooden staff with a glowing cyan crystal.
- The Runner: a teenager seen only from behind, dark hood up, dark backpack, dark gloves, a glowing cyan rune band on each wrist. No face and no bare hands.
- World 8 is the Rift Core, where the rifts begin: a bare plain of cracked gray-brown rock that ends at a cliff, clusters of pale violet crystal, and a dark violet and deep red sky with no sun. The camp is one stone lamp post with a warm lantern and two wooden crates. Warm light from the lantern, cyan light from the staff and bands, purple light from the rifts.
- Wide picture, 16:9, saved as JPG at 1280 pixels wide, under 250 KB. No words, letters, numbers or buttons in the picture. No blood. The scene slowly zooms and short screens cut the picture, so keep heads, creatures, towers, rifts and lamps out of the top eighth, the bottom third and the outer tenth at each side. Floor, feet and legs may be at the bottom.
- Copy each creature and tower from its game picture, named below (in src/assets/images/), painted in this style. Pass that game picture as a reference too. Keep its body shape: the same number of legs, wings and heads, and add nothing.
- Light each creature and tower with the light of the scene, so it looks painted into the place. No black outline around it.
- Put every creature and tower in the middle band: in a picture 714 pixels high, all of it, feet included, sits between 90 and 475 pixels down from the top edge.
- When the text says a rift is closed, paint no rift and no purple rift light anywhere in the picture.
- In a victory picture paint no creatures and no towers.
- Take the style and the people from the reference pictures. Do not copy their place: each picture shows its own place, laid out as its text says.

THE FIVE PICTURES
1. cutscene_w8_l1_opening: Rift Edge. Two purple rifts at the edge of the cracked plain, and two pale roads that run side by side with a thin glowing violet crack between them. One Rift Wraith, a torn dark cloak with a hood, flies in fast (sprite_rift_wraith_1798226765276.jpg), one Void Hulk, a huge beast of black rock plates, walks behind it (sprite_void_hulk_1798226902733.jpg), and a Photon Cannon with a warm white light in its barrel stands ready (sprite_photon_cannon_1798226651233.jpg). The Warden and the Runner stand in front at the left by the lamp post.
2. cutscene_w8_l1_victory: both rifts are closed and gone, and the crack in the ground is dark. The Warden and the Runner look down a road that crosses over itself, past a big sharp sheet of black glass in the ground.
3. cutscene_w8_l2_opening: Null Field. A bare rock plain with one pale road that crosses over itself like a loop. A big sharp sheet of black glass lies in the ground at the far side. One Mirror Knight in silver plates carries a tall mirror shield (sprite_mirror_knight_1798314786137.jpg), a tight cloud of black shards flies down the road (sprite_null_swarm_1798314681570.jpg), and a Photon Spire stands near the crossing with a small bright star at its tip (sprite_photon_spire_1798314556808.jpg). The two people stand in front by the lamp post.
4. cutscene_w8_l2_victory: the plain is quiet and the rift is closed and gone. The Warden and the Runner look at a long pool of still, dark teal water with a pale road around it. Nothing glows in the water.
5. cutscene_w8_l3_opening: Hydra Pools. A long, dark teal pool in the cracked rock, with one pale road around it and a purple rift at the far side. One Rift Hydra with three heads walks on the road (sprite_rift_hydra_1798350593989.jpg), a Shade Lord in dark armor stands half hidden in the shadow (sprite_shade_lord_1798350759774.jpg), and a Starfall Array, shaped like a crown, sends pale streaks of light down from the sky (sprite_starfall_array_1798351321044.jpg). The two people stand in front by the lamp post.

PUT THEM IN. In src/data/level1.ts change only the "image" value of these beats to the new file's path. Change nothing else in the file:
- w8-l01-open-v1-1 gets picture 1
- w8-l01-vic-v1-1 gets picture 2
- w8-l02-open-v1-1 gets picture 3
- w8-l02-vic-v1-1 gets picture 4
- w8-l03-open-v1-1 gets picture 5

IN BUILD.md, under Mr. Scott's decisions, add: "World 7 cutscene pictures (Mr. Scott, Dec 29): the open door in the Shifting Sands victory and the gray statue in the Vault Gate victory are right. Do not paint them again."

Leave alone: every other picture, the battle maps, the videos, src/data/cutsceneScripts.ts, the voice clips, the battle and the numbers. Do not delete any old picture.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-566: World 8 cutscene pictures part 1 (l1 opening, l1 victory, l2 opening, l2 victory, l3 opening) painted and wired in."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. The five pictures look like they belong with World 5's, and the Warden looks like herself.
3. The Runner is always seen from behind with the hood up.
4. No letters or extra people in any picture. If one is wrong, tell AI Studio which one to paint again.

CLAUDE TESTS AFTER:
Only the five image lines changed in level1.ts; sizes; Claude looks at each picture; `cutscenes_world.py` with W=8 at both sizes.

---

## S-567: World 8 cutscene pictures, part 2 (5 pictures). Sync now

Status: ready (after S-566)
Prewritten code: no (art and nine picture lines)

PASTE INTO AI STUDIO:

```
Task S-567: paint the last five World 8 cutscene pictures and put them in their scenes. Do only this task. S-566 must already be built. Files: five new pictures in src/assets/images/, the nine "image" lines named below in src/data/level1.ts, docs/SESSION-LOG.md.

STYLE, the same for all five. Match the World 5 cutscene pictures. Pass these two pictures as references every time: src/assets/images/cutscene_opening_warden_1795457392314.jpg (the Warden) and the new cutscene_w8_l1_opening picture from S-566 (the style, the two people and the look of this world).
- Semi-realistic dark fantasy digital painting, smooth brushwork, cinematic light, rich depth. No black ink outlines, no cel shading, no cartoon look.
- The Rift Warden: a woman with red hair tied back and an old pale scar over her left eyebrow (never red or fresh; when we see her from the other side, paint no scar, and never a mark on her cheek), steel shoulder plates, a long dark teal coat with crossed brown leather straps, a twisted wooden staff with a glowing cyan crystal.
- The Runner: a teenager seen only from behind, dark hood up, dark backpack, dark gloves, a glowing cyan rune band on each wrist. No face and no bare hands.
- World 8 is the Rift Core, where the rifts begin: a bare plain of cracked gray-brown rock that ends at a cliff, clusters of pale violet crystal, and a dark violet and deep red sky with no sun. The camp is one stone lamp post with a warm lantern and two wooden crates. Warm light from the lantern, cyan light from the staff and bands, purple light from the rifts.
- Wide picture, 16:9, saved as JPG at 1280 pixels wide, under 250 KB. No words, letters, numbers or buttons in the picture. No blood. The scene slowly zooms and short screens cut the picture, so keep heads, creatures, towers, rifts and lamps out of the top eighth, the bottom third and the outer tenth at each side. Floor, feet and legs may be at the bottom.
- Copy each creature and tower from its game picture, named below (in src/assets/images/), painted in this style. Pass that game picture as a reference too. Keep its body shape: the same number of legs, wings and heads, and add nothing.
- Light each creature and tower with the light of the scene, so it looks painted into the place. No black outline around it.
- Put every creature and tower in the middle band: in a picture 714 pixels high, all of it, feet included, sits between 90 and 475 pixels down from the top edge.
- When the text says a rift is closed, paint no rift and no purple rift light anywhere in the picture.
- In a victory picture paint no creatures and no towers.
- Take the style and the people from the reference pictures. Do not copy their place: each picture shows its own place, laid out as its text says.

THE FIVE PICTURES
1. cutscene_w8_l3_victory: the water is flat and still and the rift is closed and gone. The Warden and the Runner stand at the top of a steep slope and look down into a deep, dark hollow. One small lantern shines on its floor.
2. cutscene_w8_l4_opening: Blackout Hollow. The floor of a deep hollow with steep brown rock walls and one pale road that winds across it. Most lights are out. Three big dark Gloom Moths crawl on the road (sprite_gloom_moth_1798404982204.jpg), one Prism Drake with pale scales flies over (sprite_prism_drake_1798405163249.jpg), and a Nova Bomb, a huge dark metal ball in a frame, stands ready (sprite_nova_bomb_1798404861982.jpg). The staff and the lantern light the two people in front.
3. cutscene_w8_l4_victory: the hollow is bright again with many small warm lanterns. The Warden and the Runner stand on the rim and look at the last place, far away: two small purple rifts, one pale road, and a deep round pit with pale violet light coming up out of it.
4. cutscene_w8_l5_opening: the Heart of the Rift. Two purple rifts at the edge of the plain, west and east, and one pale road that winds around a deep round pit with violet light inside. The Heart, a giant black beast with horns, a mane of black crystal shards and one bright violet crack down its chest, climbs out of the pit (sprite_rift_behemoth_1798512013508.jpg). One Rift Champion in dark violet plates with a round shield stands on each side (sprite_rift_champion_1798502549541.jpg), and a Photon Fortress, a small round castle with a lamp on top, shines warm white (sprite_photon_fortress_1798502295624.jpg). The two people look small in front. Serious and tense, with no gore.
5. cutscene_w8_defeat: a loss that is not hopeless. The lantern on the stone lamp post has gone out and only a thin line of smoke rises from it. Purple light spreads over the cracked rock and a few far beast shapes move past. The Warden kneels on one knee with one hand on the Runner's shoulder, and her staff still glows cyan.

PUT THEM IN. In src/data/level1.ts change only the "image" value of these beats to the new file's path. Change nothing else in the file:
- w8-l03-vic-v1-1 gets picture 1
- w8-l04-open-v1-1 gets picture 2
- w8-l04-vic-v1-1 gets picture 3
- w8-l05-open-v1-1 gets picture 4
- w8-l01-def-v1-1, w8-l02-def-v1-1, w8-l03-def-v1-1, w8-l04-def-v1-1, w8-l05-def-v1-1 get picture 5

Leave alone: every other picture, the battle maps, the videos, src/data/cutsceneScripts.ts, the voice clips, the battle and the numbers. Do not touch w8-l05-vic-v1-1 or public/assets/video/w8-boss-victory.mp4. Do not delete any old picture.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-567: World 8 cutscene pictures part 2 (l3 victory, l4 opening, l4 victory, l5 opening, defeat) painted and wired in."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. The five pictures look like they belong with World 5's, and the Warden looks like herself.
3. The Runner is always seen from behind with the hood up.
4. No letters or extra people in any picture. If one is wrong, tell AI Studio which one to paint again.
5. A loss on any World 8 level shows the new defeat picture, and a win on Heart of the Rift still plays its video.

CLAUDE TESTS AFTER:
Only the nine image lines changed in level1.ts; sizes; Claude looks at each picture; `cutscenes_world.py` with W=8 and PICS=1 at both sizes.

---
