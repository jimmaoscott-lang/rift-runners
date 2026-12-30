# AI Studio Prompts

Claude writes each prompt. Mr. Scott copies everything inside the prompt box into Google AI Studio (the `rift-runners-studio` app), lets it build, plays the change, and syncs to GitHub after the last prompt of the batch (or right away when a prompt says "Sync now"). The next Claude chat tests it against the "Done when" list. Rules for writing prompts are in `CLAUDE.md` ("Writing AI Studio prompts").

Newest at the top.

**Ready:** the World 6 to 8 cutscenes, S-558 to S-567 (Dec 29). Do Batch 1 (S-558 to S-561) first. S-535 to S-537 are cancelled; never run them.

S-478 to S-508, S-510, S-511, S-515 to S-529, S-531 to S-534, S-538 to S-541 and S-550 to S-557 are built and tested (S-487, S-509, S-512 to S-514, S-530 and S-535 to S-537 are cancelled). Do not run them again.

S-447 to S-477 are built and tested. Do not run them again. Finished prompts are in the [archive](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md). The older prompts at the bottom of this page (S-185 and below) are optional or on hold.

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

# Ready: the World 6, 7 and 8 cutscenes (ten prompts in three batches)

Run them in number order. Batch 1 is World 6 (S-558 to S-561). Batch 2 is World 7 (S-562 to S-564). Batch 3 is World 8 (S-565 to S-567). Each voice or picture prompt says "Sync now". Come back to Claude after Batch 1, so a problem with the look is caught before twenty more pictures are painted.

## Batch 1: World 6

## S-558: The World 6, 7 and 8 cutscene words

Status: ready
Prewritten code: yes ([studio-code/S-558](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-558): `cutsceneScripts.ts`, `s558.test.mts`; tested on Studio 6325804)
Goes with: Mr. Scott's request, Dec 29. The words to read first: [cutscene scripts](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/CUTSCENE-SCRIPTS.md) (from "W6-L1" down).

PASTE INTO AI STUDIO:

```
Task S-558: put the World 6, World 7 and World 8 cutscene words in the game. Do only this task. Files: src/data/cutsceneScripts.ts, BUILD.md, docs/SESSION-LOG.md.

This is prewritten code in the director's repo (jimmaoscott-lang/rift-runners, main): studio-code/S-558/. Read its README.md first.
1. Copy studio-code/S-558/cutsceneScripts.ts over src/data/cutsceneScripts.ts exactly. Do not retype, reorder or improve it. Worlds 1 to 5 keep the same words; Worlds 6, 7 and 8 are new.
2. Do not change src/App.tsx, src/components/CutscenePlayer.tsx, src/data/level1.ts or src/data/ellSpanish.ts.
3. In BUILD.md, under Mr. Scott's decisions, add: "World 6, 7 and 8 cutscenes (Mr. Scott, Dec 29): each level gets an opening, a victory and a defeat like Worlds 1 to 5: words (S-558), Leda voice lines (S-559, S-562, S-565) and pictures (S-560, S-561, S-563, S-564, S-566, S-567). This is an approved exception to the cutscene pause. The three boss levels (W6-L5, W7-L5, W8-L5) have no victory scene: they keep their boss win videos."

Leave alone: every recorded clip, every picture and video, the captions on the World 8 video, speech checking, words and runes, the battle, the Balance Lab, save data.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-558: World 6, 7 and 8 cutscene words added (studio-code/S-558)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Open Skyport Docks (World 6 Level 1) with its opening: scene 1 of 2 starts "Welcome to Skyport Zero, Runner."
3. The scenes say "Voice unavailable" and show World 3 pictures until the voice and picture prompts are run. That is expected.

CLAUDE TESTS AFTER:
The file equals studio-code/S-558; `s558.test.mts`; `tools/studio-tests/cutscenes_world.py` with W=6, 7 and 8, 62 of 62 each.

---

## S-559: Record the World 6 cutscene voice lines (23 clips). Sync now

Status: ready (after S-558)
Prewritten code: no (audio only; the lines are in [clips.json](https://github.com/jimmaoscott-lang/rift-runners/blob/main/studio-code/S-558/clips.json))

PASTE INTO AI STUDIO:

```
Task S-559: record the Rift Warden's voice lines for the World 6 cutscenes. Do only this task. S-558 must already be built. Files to add: public/assets/audio/tts-cache/Leda_<id>.mp3 (23 new files) and a docs/SESSION-LOG.md entry. Do not change any code.

The lines are in the director's repo (jimmaoscott-lang/rift-runners, main): studio-code/S-558/clips.json. Record every entry of "w6". Use the "text" and "style" of each entry exactly. Use the Leda voice, mono MP3, 64 kbps, the same settings and loudness as the World 5 cutscene clips (S-497). The 23 ids:
- w6-l01-open-v2-1, w6-l01-open-v2-2, w6-l01-vic-v2-1, w6-l01-vic-v2-2, w6-l01-def-v2-1
- w6-l02-open-v2-1, w6-l02-open-v2-2, w6-l02-vic-v2-1, w6-l02-vic-v2-2, w6-l02-def-v2-1
- w6-l03-open-v2-1, w6-l03-open-v2-2, w6-l03-vic-v2-1, w6-l03-vic-v2-2, w6-l03-def-v2-1
- w6-l04-open-v2-1, w6-l04-open-v2-2, w6-l04-vic-v2-1, w6-l04-vic-v2-2, w6-l04-def-v2-1
- w6-l05-open-v2-1, w6-l05-open-v2-2, w6-l05-def-v2-1

Letters with a space between them (l e) are read as letter names, one at a time. The example words in the lines (such as sunset, robot, candle) must be clear, because students read them next.

Checks before you finish:
- Listen to every file to the end. A line of 40 words runs about 13 to 18 seconds. If a clip is cut off, silent, or the voice changes, record it again.
- Keep each file under 300 KB.
- If the daily voice limit stops you, stop, name the ids still missing in the session log, and tell Mr. Scott. Do not use a different voice.

Leave alone: every other audio file, every code file, the cutscene words, the pictures and the videos.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-559: 23 Leda cutscene clips recorded for World 6."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. Play the openings of Hangar Nine and Overlord Spire: Leda speaks each scene to the end. No "Voice unavailable".

CLAUDE TESTS AFTER:
`tools/studio-tests/cutscene_clip_check.py <studio> w6`: 23 good; `s558.test.mts` with CLIPS and WORLDS=w6.

---

## S-560: World 6 cutscene pictures, part 1 (5 pictures). Sync now

Status: ready (after S-559)
Prewritten code: no (art and five picture lines)

PASTE INTO AI STUDIO:

```
Task S-560: paint five World 6 cutscene pictures and put them in their scenes. Do only this task. S-558 must already be built. Files: five new pictures in src/assets/images/, the five "image" lines named below in src/data/level1.ts, docs/SESSION-LOG.md.

STYLE, the same for all five. Match the World 5 cutscene pictures. Pass these two pictures as references every time: src/assets/images/cutscene_opening_warden_1795457392314.jpg (the Warden) and src/assets/images/cutscene_w5_l1_opening_1798412845755.jpg (the style, the two people and how they stand).
- Semi-realistic dark fantasy digital painting, smooth brushwork, cinematic light, rich depth. No black ink outlines, no cel shading, no cartoon look.
- The Rift Warden: a woman with red hair tied back and a scar over her left eyebrow, steel shoulder plates, a long dark teal coat with crossed brown leather straps, a twisted wooden staff with a glowing cyan crystal.
- The Runner: a teenager seen only from behind, dark hood up, dark backpack, dark gloves, a glowing cyan rune band on each wrist. No face and no bare hands.
- World 6 is Skyport Zero, a base that floats in the open sky: old wooden docks and blue-gray steel plates, ropes, crates, brass lamps, bright blue sky and big white clouds. The enemy machines are dark steel with brass bands and purple lights. Warm light from the lamps, cyan light from the staff and bands, purple light from the rifts.
- Wide picture, 16:9, saved as JPG at 1280 pixels wide, under 250 KB. No words, letters, numbers or buttons in the picture. No blood. Keep faces and important things out of the outer tenth of the picture, because the scene slowly zooms.
- Copy each creature and tower from its game picture, named below (in src/assets/images/), painted in this style.

THE FIVE PICTURES
1. cutscene_w6_l1_opening: Skyport Docks. The Warden and the Runner stand in front at the left on a wooden dock high in the sky. Two rope bridges come from two far docks, each with a purple rift, and a tall brass and stone lighthouse with a warm lamp stands on the dock behind them. Two Sky Gliders dive through the clouds (sprite_sky_glider_1797556244181.jpg), one Hover Bot in its pale blue bubble shell walks on a bridge (sprite_hover_bot_1797556363695.jpg), and a Drone Bay stands ready with two small drones in the air (sprite_drone_bay_1797556112105.jpg).
2. cutscene_w6_l1_victory: the same docks, calm now, in late gold light. The rifts are gone and the lighthouse shines. The Warden and the Runner look across the clouds to a huge steel hangar with its wide doors open and holes in its wooden floor.
3. cutscene_w6_l2_opening: Hangar Nine. Inside a huge hangar with a floor of planks and steel. Ragged holes in the floor show the sky below. A purple rift glows in each of the two big side doors, and one long runway leads to a small stone radar post with a dish and a warm lamp. One Jet Trooper flies in (sprite_jet_trooper_1797714912478.jpg), one Riot Mech walks behind its tall shield (sprite_riot_mech_1797714983074.jpg), and a Sonic Cannon on the runway sends out pale rings (sprite_sonic_cannon_1797714828016.jpg). The two people stand by the radar post.
4. cutscene_w6_l2_victory: the hangar is quiet, both side doors are shut, and the dish on the radar post still turns. Through a broken wall the Warden and the Runner look up at a ring of wooden planks high in the white clouds, with one small warm light on it.
5. cutscene_w6_l3_opening: Cloud Deck. A ring of planks and steel high in thick white mist, around one big ragged hole with open sky below. Two purple rifts glow at the far side, and a brass beacon lamp glows near the front. One Cloud Ray, a pale metal ray, slides half hidden through the mist (sprite_cloud_ray_1797726443490.jpg), one Storm Mech with small sparks on its shoulders walks on the planks (sprite_storm_mech_1797726560912.jpg), and a Radar Tower turns its dish (sprite_radar_tower_1797726016668.jpg). The two people stand by the beacon.

PUT THEM IN. In src/data/level1.ts change only the "image" value of these beats to the new file's path. Change nothing else in the file:
- w6-l01-open-v1-1 gets picture 1
- w6-l01-vic-v1-1 gets picture 2
- w6-l02-open-v1-1 gets picture 3
- w6-l02-vic-v1-1 gets picture 4
- w6-l03-open-v1-1 gets picture 5

Leave alone: every other picture, the battle maps, the videos, src/data/cutsceneScripts.ts, the voice clips, the battle and the numbers. Do not delete any old picture.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-560: World 6 cutscene pictures part 1 (l1 opening, l1 victory, l2 opening, l2 victory, l3 opening) painted and wired in."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. The five pictures look like they belong with World 5's, and the Warden looks like herself.
3. The Runner is always seen from behind with the hood up.
4. No letters or extra people in any picture. If one is wrong, tell AI Studio which one to paint again.

CLAUDE TESTS AFTER:
Only the five image lines changed in level1.ts; sizes; Claude looks at each picture; `cutscenes_world.py` with W=6 at both sizes.

---

## S-561: World 6 cutscene pictures, part 2 (5 pictures). Sync now

Status: ready (after S-560)
Prewritten code: no (art and nine picture lines)

PASTE INTO AI STUDIO:

```
Task S-561: paint the last five World 6 cutscene pictures and put them in their scenes. Do only this task. S-560 must already be built. Files: five new pictures in src/assets/images/, the nine "image" lines named below in src/data/level1.ts, docs/SESSION-LOG.md.

STYLE, the same for all five. Match the World 5 cutscene pictures. Pass these two pictures as references every time: src/assets/images/cutscene_opening_warden_1795457392314.jpg (the Warden) and the new cutscene_w6_l1_opening picture from S-560 (the style, the two people and the look of this world).
- Semi-realistic dark fantasy digital painting, smooth brushwork, cinematic light, rich depth. No black ink outlines, no cel shading, no cartoon look.
- The Rift Warden: a woman with red hair tied back and a scar over her left eyebrow, steel shoulder plates, a long dark teal coat with crossed brown leather straps, a twisted wooden staff with a glowing cyan crystal.
- The Runner: a teenager seen only from behind, dark hood up, dark backpack, dark gloves, a glowing cyan rune band on each wrist. No face and no bare hands.
- World 6 is Skyport Zero, a base that floats in the open sky: old wooden docks and blue-gray steel plates, ropes, crates, brass lamps, bright blue sky and big white clouds. The enemy machines are dark steel with brass bands and purple lights. Warm light from the lamps, cyan light from the staff and bands, purple light from the rifts.
- Wide picture, 16:9, saved as JPG at 1280 pixels wide, under 250 KB. No words, letters, numbers or buttons in the picture. No blood. Keep faces and important things out of the outer tenth of the picture, because the scene slowly zooms.
- Copy each creature and tower from its game picture, named below (in src/assets/images/), painted in this style.

THE FIVE PICTURES
1. cutscene_w6_l3_victory: the deck is quiet, the mist is thin and the beacon is bright. The Warden and the Runner look toward a tall steel frame inside a dark storm cloud. A soft glow lights the cloud from inside. Do not paint a bright lightning bolt.
2. cutscene_w6_l4_opening: Storm Gantry. The top of a tall steel frame in a dark storm sky with rain. Two purple rifts glow at the far end, two walkways meet on one cross beam, and a tall copper storm rod with a glowing glass ball stands in front. One giant Airship drifts in slowly (sprite_airship_1797795752833.jpg), two Hornet Drones fly beside it (sprite_gun_drone_1797795899870.jpg), and a Missile Silo stands open (sprite_missile_silo_1797795611966.jpg). The two people stand by the storm rod in the wind. Do not paint a bright lightning bolt.
3. cutscene_w6_l4_victory: the storm is moving off and the first sun comes through. The storm rod still stands. The Warden and the Runner look up at a dark stone and steel fortress on a floating rock, with four wide steps of wall and a tall iron gate with a purple glow inside.
4. cutscene_w6_l5_opening: Overlord Spire. A dark fortress high in the sky, with one pale road that winds down wide terraces from an open iron gate to a brass beacon lamp in front. The Skyport Overlord, a huge robot in black armor with a brass crown and a violet cape, stands in the gate in front of a purple rift (sprite_skyport_overlord_1797947532384.jpg). Two Escort Gunships fly beside it (sprite_escort_gunship_1797947531530.jpg), and an Orbital Laser with a thin pale beam from the sky stands ready (sprite_orbital_laser_1797947532316.jpg). The two people look small in front. Serious and tense, with no gore.
5. cutscene_w6_defeat: a loss that is not hopeless. A brass lamp on the wooden dock has gone out and only a thin line of smoke rises from it. Purple rift light spreads over the clouds and a few far machine shapes fly past. The Warden kneels on one knee with one hand on the Runner's shoulder, and her staff still glows cyan.

PUT THEM IN. In src/data/level1.ts change only the "image" value of these beats to the new file's path. Change nothing else in the file:
- w6-l03-vic-v1-1 gets picture 1
- w6-l04-open-v1-1 gets picture 2
- w6-l04-vic-v1-1 gets picture 3
- w6-l05-open-v1-1 gets picture 4
- w6-l01-def-v1-1, w6-l02-def-v1-1, w6-l03-def-v1-1, w6-l04-def-v1-1, w6-l05-def-v1-1 get picture 5

Leave alone: every other picture, the battle maps, the videos, src/data/cutsceneScripts.ts, the voice clips, the battle and the numbers. Do not touch w6-l05-vic-v1-1 or public/assets/video/w6-boss-victory.mp4. Do not delete any old picture.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-561: World 6 cutscene pictures part 2 (l3 victory, l4 opening, l4 victory, l5 opening, defeat) painted and wired in."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. The five pictures look like they belong with World 5's, and the Warden looks like herself.
3. The Runner is always seen from behind with the hood up.
4. No letters or extra people in any picture. If one is wrong, tell AI Studio which one to paint again.
5. A loss on any World 6 level shows the new defeat picture, and a win on Overlord Spire still plays its video.

CLAUDE TESTS AFTER:
Only the nine image lines changed in level1.ts; sizes; Claude looks at each picture; `cutscenes_world.py` with W=6 and PICS=1 at both sizes.

---

## Batch 2: World 7 (after Claude has checked Batch 1)

## S-562: Record the World 7 cutscene voice lines (23 clips). Sync now

Status: ready (after Claude has checked Batch 1)
Prewritten code: no (audio only; the lines are in [clips.json](https://github.com/jimmaoscott-lang/rift-runners/blob/main/studio-code/S-558/clips.json))

PASTE INTO AI STUDIO:

```
Task S-562: record the Rift Warden's voice lines for the World 7 cutscenes. Do only this task. S-558 must already be built. Files to add: public/assets/audio/tts-cache/Leda_<id>.mp3 (23 new files) and a docs/SESSION-LOG.md entry. Do not change any code.

The lines are in the director's repo (jimmaoscott-lang/rift-runners, main): studio-code/S-558/clips.json. Record every entry of "w7". Use the "text" and "style" of each entry exactly. Use the Leda voice, mono MP3, 64 kbps, the same settings and loudness as the World 5 cutscene clips (S-497). The 23 ids:
- w7-l01-open-v2-1, w7-l01-open-v2-2, w7-l01-vic-v2-1, w7-l01-vic-v2-2, w7-l01-def-v2-1
- w7-l02-open-v2-1, w7-l02-open-v2-2, w7-l02-vic-v2-1, w7-l02-vic-v2-2, w7-l02-def-v2-1
- w7-l03-open-v2-1, w7-l03-open-v2-2, w7-l03-vic-v2-1, w7-l03-vic-v2-2, w7-l03-def-v2-1
- w7-l04-open-v2-1, w7-l04-open-v2-2, w7-l04-vic-v2-1, w7-l04-vic-v2-2, w7-l04-def-v2-1
- w7-l05-open-v2-1, w7-l05-open-v2-2, w7-l05-def-v2-1

The example words in the lines (such as jumped, quickly, prepaid) must be clear, because students read them next.

Checks before you finish:
- Listen to every file to the end. A line of 40 words runs about 13 to 18 seconds. If a clip is cut off, silent, or the voice changes, record it again.
- Keep each file under 300 KB.
- If the daily voice limit stops you, stop, name the ids still missing in the session log, and tell Mr. Scott. Do not use a different voice.

Leave alone: every other audio file, every code file, the cutscene words, the pictures and the videos.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-562: 23 Leda cutscene clips recorded for World 7."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. Play the openings of Rune Hall and Keeper Throne: Leda speaks each scene to the end. No "Voice unavailable".

CLAUDE TESTS AFTER:
`tools/studio-tests/cutscene_clip_check.py <studio> w7`: 23 good; `s558.test.mts` with CLIPS and WORLDS=w7.

---

## S-563: World 7 cutscene pictures, part 1 (5 pictures). Sync now

Status: ready (after S-562)
Prewritten code: no (art and five picture lines)

PASTE INTO AI STUDIO:

```
Task S-563: paint five World 7 cutscene pictures and put them in their scenes. Do only this task. S-558 must already be built. Files: five new pictures in src/assets/images/, the five "image" lines named below in src/data/level1.ts, docs/SESSION-LOG.md.

STYLE, the same for all five. Match the World 5 cutscene pictures. Pass these two pictures as references every time: src/assets/images/cutscene_opening_warden_1795457392314.jpg (the Warden) and src/assets/images/cutscene_w5_l1_opening_1798412845755.jpg (the style, the two people and how they stand).
- Semi-realistic dark fantasy digital painting, smooth brushwork, cinematic light, rich depth. No black ink outlines, no cel shading, no cartoon look.
- The Rift Warden: a woman with red hair tied back and a scar over her left eyebrow, steel shoulder plates, a long dark teal coat with crossed brown leather straps, a twisted wooden staff with a glowing cyan crystal.
- The Runner: a teenager seen only from behind, dark hood up, dark backpack, dark gloves, a glowing cyan rune band on each wrist. No face and no bare hands.
- World 7 is the Sunken Vault, an ancient place under the ground: huge gray stone blocks, moss in the cracks, dark teal flood water, iron fire baskets, old doors with worn gold trim. The camp is one stone lamp post with a warm lantern and two wooden crates. Orange light from the fires, cyan light from the staff and bands, purple light from the rifts.
- Wide picture, 16:9, saved as JPG at 1280 pixels wide, under 250 KB. No words, letters, numbers or buttons in the picture. No blood. Keep faces and important things out of the outer tenth of the picture, because the scene slowly zooms.
- Copy each creature and tower from its game picture, named below (in src/assets/images/), painted in this style.

THE FIVE PICTURES
1. cutscene_w7_l1_opening: Vault Gate. A big underground hall with a huge old stone gate, and a purple rift glows inside the gate. A pale stone road splits around a floor of dark teal water with broken pillars in it, and joins again at the camp in front. One Vault Guardian, a stone giant with moss on its shoulders, walks out (sprite_vault_guardian_1797956975732.jpg), a crowd of small dark beetles runs beside it (sprite_tomb_swarm_1797956969337.jpg), and a Chrono Tower with a clock and an hourglass stands ready (sprite_chrono_tower_1797956967631.jpg). The Warden and the Runner stand in front at the left by the lamp post.
2. cutscene_w7_l1_victory: the gate is shut and dark, and one stone giant stands still like an old statue. The Warden and the Runner look down a stone hall where carved blocks glow with soft cyan shapes. Keep the shapes simple, and paint no real letters or numbers.
3. cutscene_w7_l2_opening: Rune Hall. A wide stone hall with low square blocks that glow with simple cyan shapes. Purple rifts glow in two old doors, and two pale roads cross in the middle. One Rune Golem in a glowing cyan shell marches in (sprite_rune_golem_1798032839329.jpg), two small pale green Glyph Wisps rush past (sprite_glyph_wisp_1798033017423.jpg), and an Arc Lance points down the road (sprite_arc_lance_1798032594380.jpg). The two people stand in front by the lamp post. Paint no real letters or numbers.
4. cutscene_w7_l2_victory: the hall is quiet, both doors are shut and the glow on the blocks is gone. The Warden and the Runner look through an arch into a room full of gold light, where tall gold statues in hoods stand in rows.
5. cutscene_w7_l3_opening: Gilded Crypt. A hall of tall gold statues in hoods with folded hands. Three doors stand open with a purple rift in each, and three pale roads run toward the camp in front. One Gilded Beetle, big and gold, walks slowly (sprite_gilded_beetle_1798048031098.jpg), one Crystal Spider made of clear crystal runs beside it (sprite_crystal_spider_1798048180983.jpg), and a Gamma Ray with a yellow-green glass tube stands ready (sprite_gamma_ray_1798047890041.jpg). The two people stand in front by the lamp post.

PUT THEM IN. In src/data/level1.ts change only the "image" value of these beats to the new file's path. Change nothing else in the file:
- w7-l01-open-v1-1 gets picture 1
- w7-l01-vic-v1-1 gets picture 2
- w7-l02-open-v1-1 gets picture 3
- w7-l02-vic-v1-1 gets picture 4
- w7-l03-open-v1-1 gets picture 5

Leave alone: every other picture, the battle maps, the videos, src/data/cutsceneScripts.ts, the voice clips, the battle and the numbers. Do not delete any old picture.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-563: World 7 cutscene pictures part 1 (l1 opening, l1 victory, l2 opening, l2 victory, l3 opening) painted and wired in."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. The five pictures look like they belong with World 5's, and the Warden looks like herself.
3. The Runner is always seen from behind with the hood up.
4. No letters or extra people in any picture. If one is wrong, tell AI Studio which one to paint again.

CLAUDE TESTS AFTER:
Only the five image lines changed in level1.ts; sizes; Claude looks at each picture; `cutscenes_world.py` with W=7 at both sizes.

---

## S-564: World 7 cutscene pictures, part 2 (5 pictures). Sync now

Status: ready (after S-563)
Prewritten code: no (art and nine picture lines)

PASTE INTO AI STUDIO:

```
Task S-564: paint the last five World 7 cutscene pictures and put them in their scenes. Do only this task. S-563 must already be built. Files: five new pictures in src/assets/images/, the nine "image" lines named below in src/data/level1.ts, docs/SESSION-LOG.md.

STYLE, the same for all five. Match the World 5 cutscene pictures. Pass these two pictures as references every time: src/assets/images/cutscene_opening_warden_1795457392314.jpg (the Warden) and the new cutscene_w7_l1_opening picture from S-563 (the style, the two people and the look of this world).
- Semi-realistic dark fantasy digital painting, smooth brushwork, cinematic light, rich depth. No black ink outlines, no cel shading, no cartoon look.
- The Rift Warden: a woman with red hair tied back and a scar over her left eyebrow, steel shoulder plates, a long dark teal coat with crossed brown leather straps, a twisted wooden staff with a glowing cyan crystal.
- The Runner: a teenager seen only from behind, dark hood up, dark backpack, dark gloves, a glowing cyan rune band on each wrist. No face and no bare hands.
- World 7 is the Sunken Vault, an ancient place under the ground: huge gray stone blocks, moss in the cracks, dark teal flood water, iron fire baskets, old doors with worn gold trim. The camp is one stone lamp post with a warm lantern and two wooden crates. Orange light from the fires, cyan light from the staff and bands, purple light from the rifts.
- Wide picture, 16:9, saved as JPG at 1280 pixels wide, under 250 KB. No words, letters, numbers or buttons in the picture. No blood. Keep faces and important things out of the outer tenth of the picture, because the scene slowly zooms.
- Copy each creature and tower from its game picture, named below (in src/assets/images/), painted in this style.

THE FIVE PICTURES
1. cutscene_w7_l3_victory: the hall of gold is quiet and all three doors are shut. The Warden and the Runner look into the next room, where sand pours down from a crack in the roof and spreads over the stone floor.
2. cutscene_w7_l4_opening: Shifting Sands. A stone hall that fills with pale sand. A purple rift glows in one door, and the road splits around a round pit where the sand turns in a slow swirl. One Sand Wraith, a hooded shape of blowing sand, rushes in (sprite_sand_wraith_1798130108097.jpg), two dark twin shadows run side by side (sprite_shadow_twin_1798130221897.jpg), and an Ion Beam with three round lenses stands ready (sprite_ion_beam_1798129726230.jpg). The two people stand in front by the lamp post.
3. cutscene_w7_l4_victory: the sand is still and the door is shut. The Warden and the Runner stand in front of the last door, a huge one with worn gold trim. It is open just a crack, and inside they see wide steps and a dark empty-looking throne in purple light.
4. cutscene_w7_l5_opening: Keeper Throne. The throne room at the heart of the vault, with wide steps, fire baskets, iron chains on the walls and a purple rift behind an old stone throne. The Vault Keeper, a giant of stone and gold with a tall gold helm and a ring of keys, stands up from the throne (sprite_vault_keeper_1798206912226.jpg). Two Vault Drakes made of sand fly beside it (sprite_vault_drake_1798206722286.jpg), and a Phase Sniper stands ready (sprite_phase_sniper_1798206562168.jpg). One pale road runs across the room to the two people, who look small in front. Serious and tense, with no gore.
5. cutscene_w7_defeat: a loss that is not hopeless. The lantern on the stone lamp post has gone out and only a thin line of smoke rises from it. Purple rift light spreads over the old stone floor and a few far beast shapes move past. The Warden kneels on one knee with one hand on the Runner's shoulder, and her staff still glows cyan.

PUT THEM IN. In src/data/level1.ts change only the "image" value of these beats to the new file's path. Change nothing else in the file:
- w7-l03-vic-v1-1 gets picture 1
- w7-l04-open-v1-1 gets picture 2
- w7-l04-vic-v1-1 gets picture 3
- w7-l05-open-v1-1 gets picture 4
- w7-l01-def-v1-1, w7-l02-def-v1-1, w7-l03-def-v1-1, w7-l04-def-v1-1, w7-l05-def-v1-1 get picture 5

Leave alone: every other picture, the battle maps, the videos, src/data/cutsceneScripts.ts, the voice clips, the battle and the numbers. Do not touch w7-l05-vic-v1-1 or public/assets/video/w7-boss-victory.mp4. Do not delete any old picture.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-564: World 7 cutscene pictures part 2 (l3 victory, l4 opening, l4 victory, l5 opening, defeat) painted and wired in."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. The five pictures look like they belong with World 5's, and the Warden looks like herself.
3. The Runner is always seen from behind with the hood up.
4. No letters or extra people in any picture. If one is wrong, tell AI Studio which one to paint again.
5. A loss on any World 7 level shows the new defeat picture, and a win on Keeper Throne still plays its video.

CLAUDE TESTS AFTER:
Only the nine image lines changed in level1.ts; sizes; Claude looks at each picture; `cutscenes_world.py` with W=7 and PICS=1 at both sizes.

---

## Batch 3: World 8 (after Batch 2)

## S-565: Record the World 8 cutscene voice lines (23 clips). Sync now

Status: ready (after S-564)
Prewritten code: no (audio only; the lines are in [clips.json](https://github.com/jimmaoscott-lang/rift-runners/blob/main/studio-code/S-558/clips.json))

PASTE INTO AI STUDIO:

```
Task S-565: record the Rift Warden's voice lines for the World 8 cutscenes. Do only this task. S-558 must already be built. Files to add: public/assets/audio/tts-cache/Leda_<id>.mp3 (23 new files) and a docs/SESSION-LOG.md entry. Do not change any code.

The lines are in the director's repo (jimmaoscott-lang/rift-runners, main): studio-code/S-558/clips.json. Record every entry of "w8". Use the "text" and "style" of each entry exactly. Use the Leda voice, mono MP3, 64 kbps, the same settings and loudness as the World 5 cutscene clips (S-497). The 23 ids:
- w8-l01-open-v2-1, w8-l01-open-v2-2, w8-l01-vic-v2-1, w8-l01-vic-v2-2, w8-l01-def-v2-1
- w8-l02-open-v2-1, w8-l02-open-v2-2, w8-l02-vic-v2-1, w8-l02-vic-v2-2, w8-l02-def-v2-1
- w8-l03-open-v2-1, w8-l03-open-v2-2, w8-l03-vic-v2-1, w8-l03-vic-v2-2, w8-l03-def-v2-1
- w8-l04-open-v2-1, w8-l04-open-v2-2, w8-l04-vic-v2-1, w8-l04-vic-v2-2, w8-l04-def-v2-1
- w8-l05-open-v2-1, w8-l05-open-v2-2, w8-l05-def-v2-1

The example words in the lines (such as submarine, telescope, centimeter) must be clear, because students read them next.

Checks before you finish:
- Listen to every file to the end. A line of 40 words runs about 13 to 18 seconds. If a clip is cut off, silent, or the voice changes, record it again.
- Keep each file under 300 KB.
- If the daily voice limit stops you, stop, name the ids still missing in the session log, and tell Mr. Scott. Do not use a different voice.

Leave alone: every other audio file, every code file, the cutscene words, the pictures and the videos.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-565: 23 Leda cutscene clips recorded for World 8."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. Play the openings of Null Field and Heart of the Rift: Leda speaks each scene to the end. No "Voice unavailable".

CLAUDE TESTS AFTER:
`tools/studio-tests/cutscene_clip_check.py <studio> w8`: 23 good; `s558.test.mts` with CLIPS and WORLDS=w8.

---

## S-566: World 8 cutscene pictures, part 1 (5 pictures). Sync now

Status: ready (after S-565)
Prewritten code: no (art and five picture lines)

PASTE INTO AI STUDIO:

```
Task S-566: paint five World 8 cutscene pictures and put them in their scenes. Do only this task. S-558 must already be built. Files: five new pictures in src/assets/images/, the five "image" lines named below in src/data/level1.ts, docs/SESSION-LOG.md.

STYLE, the same for all five. Match the World 5 cutscene pictures. Pass these two pictures as references every time: src/assets/images/cutscene_opening_warden_1795457392314.jpg (the Warden) and src/assets/images/cutscene_w5_l1_opening_1798412845755.jpg (the style, the two people and how they stand).
- Semi-realistic dark fantasy digital painting, smooth brushwork, cinematic light, rich depth. No black ink outlines, no cel shading, no cartoon look.
- The Rift Warden: a woman with red hair tied back and a scar over her left eyebrow, steel shoulder plates, a long dark teal coat with crossed brown leather straps, a twisted wooden staff with a glowing cyan crystal.
- The Runner: a teenager seen only from behind, dark hood up, dark backpack, dark gloves, a glowing cyan rune band on each wrist. No face and no bare hands.
- World 8 is the Rift Core, where the rifts begin: a bare plain of cracked gray-brown rock that ends at a cliff, clusters of pale violet crystal, and a dark violet and deep red sky with no sun. The camp is one stone lamp post with a warm lantern and two wooden crates. Warm light from the lantern, cyan light from the staff and bands, purple light from the rifts.
- Wide picture, 16:9, saved as JPG at 1280 pixels wide, under 250 KB. No words, letters, numbers or buttons in the picture. No blood. Keep faces and important things out of the outer tenth of the picture, because the scene slowly zooms.
- Copy each creature and tower from its game picture, named below (in src/assets/images/), painted in this style.

THE FIVE PICTURES
1. cutscene_w8_l1_opening: Rift Edge. Two purple rifts at the edge of the cracked plain, and two pale roads that run side by side with a thin glowing violet crack between them. One Rift Wraith, a torn dark cloak with a hood, flies in fast (sprite_rift_wraith_1798226765276.jpg), one Void Hulk, a huge beast of black rock plates, walks behind it (sprite_void_hulk_1798226902733.jpg), and a Photon Cannon with a warm white light in its barrel stands ready (sprite_photon_cannon_1798226651233.jpg). The Warden and the Runner stand in front at the left by the lamp post.
2. cutscene_w8_l1_victory: both rifts are closed and the crack in the ground is dark. The Warden and the Runner look down a road that crosses over itself, past a big sharp sheet of black glass in the ground.
3. cutscene_w8_l2_opening: Null Field. A bare rock plain with one pale road that crosses over itself like a loop. A big sharp sheet of black glass lies in the ground at the far side. One Mirror Knight in silver plates carries a tall mirror shield (sprite_mirror_knight_1798314786137.jpg), a tight cloud of black shards flies down the road (sprite_null_swarm_1798314681570.jpg), and a Photon Spire stands near the crossing with a small bright star at its tip (sprite_photon_spire_1798314556808.jpg). The two people stand in front by the lamp post.
4. cutscene_w8_l2_victory: the plain is quiet and the rift is closed. The Warden and the Runner look at a long, dark teal pool with a faint violet glow deep in the water and a pale road around it.
5. cutscene_w8_l3_opening: Hydra Pools. A long, dark teal pool in the cracked rock, with one pale road around it and a purple rift at the far side. One Rift Hydra with three heads walks on the road (sprite_rift_hydra_1798350593989.jpg), a Shade Lord in dark armor stands half hidden in the shadow (sprite_shade_lord_1798350759774.jpg), and a Starfall Array, shaped like a crown, sends pale streaks of light down from the sky (sprite_starfall_array_1798351321044.jpg). The two people stand in front by the lamp post.

PUT THEM IN. In src/data/level1.ts change only the "image" value of these beats to the new file's path. Change nothing else in the file:
- w8-l01-open-v1-1 gets picture 1
- w8-l01-vic-v1-1 gets picture 2
- w8-l02-open-v1-1 gets picture 3
- w8-l02-vic-v1-1 gets picture 4
- w8-l03-open-v1-1 gets picture 5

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
- The Rift Warden: a woman with red hair tied back and a scar over her left eyebrow, steel shoulder plates, a long dark teal coat with crossed brown leather straps, a twisted wooden staff with a glowing cyan crystal.
- The Runner: a teenager seen only from behind, dark hood up, dark backpack, dark gloves, a glowing cyan rune band on each wrist. No face and no bare hands.
- World 8 is the Rift Core, where the rifts begin: a bare plain of cracked gray-brown rock that ends at a cliff, clusters of pale violet crystal, and a dark violet and deep red sky with no sun. The camp is one stone lamp post with a warm lantern and two wooden crates. Warm light from the lantern, cyan light from the staff and bands, purple light from the rifts.
- Wide picture, 16:9, saved as JPG at 1280 pixels wide, under 250 KB. No words, letters, numbers or buttons in the picture. No blood. Keep faces and important things out of the outer tenth of the picture, because the scene slowly zooms.
- Copy each creature and tower from its game picture, named below (in src/assets/images/), painted in this style.

THE FIVE PICTURES
1. cutscene_w8_l3_victory: the water is flat and still and the rift is closed. The Warden and the Runner stand at the top of a steep slope and look down into a deep, dark hollow. One small lantern shines on its floor.
2. cutscene_w8_l4_opening: Blackout Hollow. The floor of a deep hollow with steep brown rock walls and one pale road that winds across it. Most lights are out. Three big dark Gloom Moths crawl on the road (sprite_gloom_moth_1798404982204.jpg), one Prism Drake with pale scales flies over (sprite_prism_drake_1798405163249.jpg), and a Nova Bomb, a huge dark metal ball in a frame, stands ready (sprite_nova_bomb_1798404861982.jpg). The staff and the lantern light the two people in front.
3. cutscene_w8_l4_victory: the hollow is bright again with many small warm lanterns. The Warden and the Runner stand on the rim and look at the last place: two purple rifts, one pale road, and a deep round pit with pale violet light coming up out of it.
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

# Older prompts: optional or on hold

## S-185: Siren Reef's repainted map (optional, look only)

Status: ready (optional; run only after the W4-L3-A2 repaint is banked; after S-190, tell Claude first: the new painting needs its ground map retraced)
Prewritten code: no (two path lines; look only)
Goes with: W4-L3 closed Dec 12; Mr. Scott's play check ("the art of the map was a little too cartoon style"). docs/ART-LIST-W4.md, W4-L3-A2 and the World 4 style lock. Run on its own and sync.

Why: Siren Reef's painting drifted cartoon. The repaint keeps the roads where they are, so only the picture changes.

PASTE INTO AI STUDIO:

```
Task S-185: show the repainted Siren Reef map. Do only this task. The new painting src/assets/images/map_w4_l3_siren_reef_<new number>.jpg must already be in the project (banked from docs/ART-LIST-W4.md, item W4-L3-A2, in the jimmaoscott-lang/rift-runners repo).

Files to change: src/data/level1.ts (W4_LEVEL3's backdropImage line only), src/game/sprites.ts (the 'w4-l3' MAP_URLS line only), BUILD.md, docs/SESSION-LOG.md.
Leave alone: W4_LEVEL3's roads, rifts, Anchor, no-build areas and everything else in it; every other level; src/balance/; the battle engine; speech checking, voice fits, Spanish supports and save data.

1. Point both lines at the new painting: backdropImage in W4_LEVEL3 and the 'w4-l3' line in MAP_URLS. Do not move or retrace any road point.
2. Delete two pictures nothing uses after step 1: src/assets/images/map_w4_l3_siren_reef_1797046380961.jpg (the old Siren Reef painting) and src/assets/images/map_w4_l2_mirror_shoals_1797046230593.jpg (an unused copy; The Mirror Shoals uses map_w4_l2_mirror_shoals_1796956548755.jpg, keep that one). Search src first; if anything still uses either file, do not delete it and tell me.
3. Add to the "Mr. Scott's decisions" section of BUILD.md: "World 4 map style lock (Dec 12): every new map matches Saltglass Shore's detailed hand-inked look: real texture, natural muted colors, irregular natural shapes, thin ink lines. Never cartoon, sticker-like, geometric or candy-colored. The exact text is in docs/ART-LIST-W4.md in the director repo."
4. Run npm run lint and npm run build. Add one line to docs/SESSION-LOG.md: "S-185: Siren Reef repaint wired in; old Siren Reef picture and unused Mirror Shoals copy removed."

Done when:
- Siren Reef shows the new painting, and both roads still sit on the painted channels from the rifts to the bell buoy.
- No road point in W4_LEVEL3 changed.
- The two old files are gone and nothing in src points at them.
- BUILD.md has the style lock line.
- npm run lint and npm run build pass.
- Sync now.
```

CLAUDE TESTS AFTER:
- Diff: only the two path lines, the two deleted pictures, the new picture, BUILD.md and the session log.
- Overlay the traced roads on the new painting at both screen sizes; the roads must sit on the painted channels (tools/studio-tests/overlay.py).
- The new painting against the style lock (texture, no geometric coral, muted colors), under 300 KB.

---

## S-133: Power Plan note says "8-seed tune" (Lab only, one line)

Status: ON HOLD (Mr. Scott, Dec 7)
Prewritten code: no (one text change)
Goes with: Test 64 problem 1

Why: the grey note under the Power Plan buttons still says "4-seed tune". S-127 changed the tune to 8 seeds. Teacher Lab only; no student sees it.

PASTE INTO AI STUDIO:

```
Task S-133: one text fix in the Balance Lab. Do only this task.

File to change: src/components/PowerPlanPanel.tsx only. Also docs/SESSION-LOG.md.
Leave alone: every number, every Lab run, and every other file.

1. In src/components/PowerPlanPanel.tsx, in the grey note under the Power Plan buttons (near line 794), change "4-seed tune" to "8-seed tune". In the code comment near line 407, change "4-seed tune" to "8-seed tune" too. Change nothing else.
2. Housekeeping: run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-133: Power Plan note says 8-seed tune (text only)."

Done when:
- Lint and build pass.
- The Power Plan note reads "(8-seed tune, then 8-seed alarms & control)".
- The words "4-seed" appear nowhere in src.
- No sync yet: run S-93 next, then sync once.
```

CLAUDE TESTS AFTER:
- `git diff` shows only those two text changes in src; `grep -rn "4-seed" src` finds nothing.

---

## S-132: Kinder miss wording and a Spanish line under the Forge feedback

Status: ON HOLD (Mr. Scott, Dec 7: Spanish supports work paused)
Prewritten code: yes (tested on Studio 08c2f1a; folder studio-code/S-132/)
Goes with: CHECKLIST Spanish supports item "Spanish line under miss coaching; mic-blaming wording"; supports review item 5; DESIGN.md section 8

Why: after a spoken miss the Forge says "Let's check the sh sound" or "read it clearly", which puts the blame on the student even when the mic misheard an accent. And the Forge coaching after a miss is the one place with no Spanish at all, so a student with Spanish captions on gets no help reading the coaching.

PASTE INTO AI STUDIO:

```
Task S-132: Change two Forge miss lines to neutral wording, and show a Spanish line under the Forge feedback when Spanish captions are on. Do only this task.

Files to change: add src/lib/forgeSpanish.ts (new); change src/components/RuneForgePanel.tsx (4 edits only). Also BUILD.md and docs/SESSION-LOG.md.
Leave alone: speech checking (src/lib/speech.ts), the sound check (src/lib/tapCheck.ts), crystal amounts, the Sound Rule card, Voice Check, the teacher note, Tap only mode, the Spanish help panel and save data.

Claude wrote and tested the code. It is in studio-code/S-132/ in jimmaoscott-lang/rift-runners (main branch); README.md there explains it in plain words. Copy it exactly: do not retype, reorder, rename or "improve" it. If a FIND text is not in the file, stop and tell Mr. Scott which one.

1. Copy studio-code/S-132/forgeSpanish.ts to src/lib/forgeSpanish.ts, whole and unchanged.
2. Apply the 4 edits in studio-code/S-132/RuneForgePanel.tsx.edits.txt to src/components/RuneForgePanel.tsx.
   What they do: after a first spoken miss the Forge says "The mic heard something different. Check the "sh" sound, then read it again." When the mic hears nothing it says "The mic caught no word. Press SAY IT and try again." With Spanish captions on, a Spanish line shows under the feedback line for eleven coaching lines.
3. The look (yours, small): the Spanish line may match the look of the other Spanish captions in the Forge, but keep it at least 11 px, keep lang="es", and keep it inside the feedback box. Do not change any text the code sets.
4. Housekeeping: run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-132: neutral Forge miss wording; Spanish line under Forge coaching when Spanish captions are on. Code from studio-code/S-132." Add to Mr. Scott's decisions in BUILD.md: "Forge miss wording (Claude, Dec 7, S-132): after a spoken miss the Forge says 'The mic heard something different. Check the (sound), then read it again.' With Spanish captions on, Forge coaching lines show a Spanish line under them (src/lib/forgeSpanish.ts). New Forge lines need a matching Spanish line there. Tap after two spoken misses does not pay full."

Done when:
- Lint and build pass.
- Spanish captions on, World 2 Level 1, say a word wrong with SAY IT: the feedback says "The mic heard something different. Check the "sh" sound, then read it again." and under it "El micrófono oyó algo diferente. Mira la parte marcada de la palabra y vuelve a leerla."
- Miss it again: "Listen to the word, then say it or tap Forge." and under it "Escucha la palabra. Luego dila o toca Forge."
- Spanish captions off: the same miss shows the English line only.
- Tap a wrong sound with captions on: "Look at the ..., then try again." and under it "Mira la parte marcada de la palabra y vuelve a intentarlo."
- SAY IT and Forge stay on screen at 1093 x 614 with the Spanish line showing.
- Speak mode, tap mode, the sound check, Tap only mode and crystal amounts work as before.
- No sync yet: run S-133 next.
```

CLAUDE TESTS AFTER:
- forgeSpanish.ts equals studio-code exactly; RuneForgePanel.tsx equals 08c2f1a plus the 4 edits (the Spanish line may differ only in its look).
- `test_forgeSpanish.mts` (37 checks) and `tools/studio-tests/s132_forge_spanish.py` (22 checks at both sizes) pass on the synced build. `s131_forge_check.py` and `s130_teacher_note.py` still pass.

---

## S-118: Turn the background music off until we have real music

Status: on hold (Mr. Scott, Dec 6). Do not run. The music stays as it is until real music is planned; see CHECKLIST
Goes with: Test 58 problem 1 (S-114 made the buzz worse; Mr. Scott, Dec 6)

Why: the background music is a made-up chord of pure tones. S-114 raised and cleaned it and Mr. Scott heard it as louder and buzzier on a laptop. Two tries have failed, and a constant hum is hard on students who are sensitive to sound. Until real music exists (it is on AI Studio's backlog in docs/DESIGN.md), the game plays no background music at all. Voice, word clips and sound effects are not touched.

PASTE INTO AI STUDIO:

```
Task S-118: stop the background music drone. Do only this task.

Files to change: src/lib/audio.ts (setMusic and applyMusicGain only), src/components/SettingsModal.tsx (the "Ambient Music" row only), BUILD.md, docs/SESSION-LOG.md.
Leave alone: sound effects, the sfx function, voice playback, word and sound clips, ducking of other sounds, speech checking, Spanish supports, save data, and every place that calls setMusic (keep those calls exactly as they are).

1. In src/lib/audio.ts, make setMusic create no oscillators, no filters and no music gain node at all. It still records the mood it was given (this.musicMood) so the calls keep working, and if an old music chain exists it fades it out and disconnects it as S-114 does. Leave a short comment: "No background music until real tracks exist (S-118)." Do not delete the music volume setting from the saved data (keep settings.musicVol in saves so nothing breaks), and keep applyMusicGain safe when there are no music nodes.

2. In the Settings screen, hide the "Ambient Music" slider row (do not remove its saved value). Nothing else in Settings moves.

3. Must keep working: voice lines, word clips, Slow blend, the tile sounds, rule cards, sound effects (taps, hits, forge, win and lose sounds), the Voice, Effects sliders, ducking, tap mode, speak mode, Spanish supports, saved progress. The game must start and play with no console errors.

4. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-118: background music drone turned off until real music exists." In BUILD.md Mr. Scott's decisions list add: "No background music plays until real tracks exist; the Ambient Music slider is hidden. The drone (S-114) made the hum worse on laptop speakers. (Mr. Scott and Claude, Dec 6, S-118)"

Done when:
- On the title screen, the map and in battle there is no music and no hum at any volume.
- The page never creates an oscillator for music (setMusic makes none).
- Settings has no "Ambient Music" slider; Voice and Effects sliders still work.
- Sound effects, voice lines and word clips still play.
- Lint and build pass.
```

CLAUDE TESTS AFTER:
- In headless Chrome at 1366 x 768 and 1093 x 614, hook `createOscillator` on the title screen, the map and in a battle: 0 oscillators made for music. Settings has no Ambient Music row. Console clean. Voice and effects paths unchanged (diff of audio.ts touches only setMusic and applyMusicGain).

---

## S-93: Report how progress is saved (look only, no changes)

Status: ON HOLD (Mr. Scott, Dec 7)
Goes with: CHECKLIST "Features still to come", student Chromebook login test (Dec 5)

Why: Mr. Scott asked (Dec 5) whether saved progress can hit browser limits. Kill counts are tiny, so no. The real risk is school Chromebooks clearing browser data at sign-out, and progress needs to carry between devices anyway. This prompt only asks AI Studio to explain the current save system.

PASTE INTO AI STUDIO:

```
Task S-93: report only. Do not change any code.

Tell me exactly how Rift Runners saves student progress today:
1. Where is it stored (localStorage, IndexedDB, a cloud database, or something else)? Name the file(s) and function(s).
2. What is saved (levels, badges, settings, kill totals, word history), and about how many bytes per student after a lot of play?
3. Does anything in the save grow without limit (for example, a log of every word attempt)?
4. Does progress carry to a different device today? If not, what would be needed?
5. What happens to progress if the Chromebook clears browsing data at sign-out?
Write the answer in docs/SAVE-REPORT.md and add one line to docs/SESSION-LOG.md. Change nothing else.

Done when:
- docs/SAVE-REPORT.md answers all five questions.
- No code file changed.
- Sync now (last prompt of the batch).
```

CLAUDE TESTS AFTER:
- Read docs/SAVE-REPORT.md; confirm no code files changed.
- If progress is browser-only, plan the cloud save with Mr. Scott before anything else on saves.

---
