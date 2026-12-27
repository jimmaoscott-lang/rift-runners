# AI Studio Prompts

Claude writes each prompt. Mr. Scott copies everything inside the prompt box into Google AI Studio (the `rift-runners-studio` app), lets it build, plays the change, and syncs to GitHub after the last prompt of the batch (or right away when a prompt says "Sync now"). The next Claude chat tests it against the "Done when" list. Rules for writing prompts are in `CLAUDE.md` ("Writing AI Studio prompts").

Newest at the top.

**Ready: S-496 to S-499, the World 5 cutscenes** (below, in order). S-495 is built and tested (Test 225); do not run it again. The prompts for World 8 Level 4, Blackout Hollow, come next: its map is traced ([Blackout Hollow brief](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L4.md), section 1b).

World 8 Level 3, Hydra Pools, is closed ([Test 224](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)). S-478 to S-486 and S-488 to S-494 are built and tested. Do not run them again. S-487 is cancelled.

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

## World 5 cutscenes: S-496 to S-499 (run in this order)

Mr. Scott, Dec 27: make the World 5 cutscenes in the style of the other worlds. The words are in [the cutscene scripts](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/CUTSCENE-SCRIPTS.md) (World 5 section). **The boss win scene is his:** he sends it later, and until then Titan Forge keeps the video it has now (S-283). No prompt here touches it.

Sync after S-497, after S-498 and after S-499. If the daily voice limit stops S-497, go on with S-498 and finish the voice the next day.

---

## S-496: The World 5 cutscene words

Status: ready
Prewritten code: yes (`studio-code/S-496/`: `cutsceneScripts.ts`, `s496.test.mts`; tested on Studio d9b1085)
Goes with: Mr. Scott's request, Dec 27.

PASTE INTO AI STUDIO:

```
Task S-496: put the World 5 cutscene words in the game. Do only this task. Files: src/data/cutsceneScripts.ts, BUILD.md, docs/SESSION-LOG.md.

This is prewritten code in the director's repo (jimmaoscott-lang/rift-runners, main): studio-code/S-496/. Read its README.md first.
1. Copy studio-code/S-496/cutsceneScripts.ts over src/data/cutsceneScripts.ts exactly. Do not retype, reorder or improve it. Worlds 1 to 4 keep the same words; World 5 is new.
2. Do not change src/App.tsx, src/components/CutscenePlayer.tsx, src/data/level1.ts or src/data/ellSpanish.ts.
3. In BUILD.md, under Mr. Scott's decisions, add: "World 5 cutscenes (Mr. Scott, Dec 27): World 5 gets openings, victories and defeats like Worlds 1 to 4: words (S-496), Leda voice lines (S-497) and pictures (S-498, S-499). This is an approved exception to the cutscene pause. Titan Forge (W5-L5) has no victory scene: it keeps its video (public/assets/video/w5-boss-victory.mp4) until Mr. Scott provides a new boss win scene."

Leave alone: every recorded clip, every picture and video, speech checking, words and runes, the battle, the Balance Lab, save data.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-496: World 5 cutscene words added (studio-code/S-496)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Open Cinder Gate (World 5 Level 1) with its opening: scene 1 of 2 starts "Welcome to the Ashfall Caldera, Runner."
3. The scenes say "Voice unavailable" and show World 3 pictures until S-497 to S-499 are run. That is expected.

CLAUDE TESTS AFTER:
The file equals studio-code/S-496; `s496.test.mts`; `tools/studio-tests/s496_w5_cutscenes.py` 62 of 62 at both sizes.

---

## S-497: Record the World 5 cutscene voice lines (23 clips). Sync now

Status: ready (run after S-496)
Prewritten code: no (audio only; the lines are in `studio-code/S-496/clips.json`)

PASTE INTO AI STUDIO:

```
Task S-497: record the Rift Warden's voice lines for the World 5 cutscenes. Do only this task. Files to add: public/assets/audio/tts-cache/Leda_<id>.mp3 (23 new files) and a docs/SESSION-LOG.md entry. Do not change any code.

The lines are in the director's repo (jimmaoscott-lang/rift-runners, main): studio-code/S-496/clips.json. Record every entry of "w5". Use the "text" and "style" of each entry exactly. Use the Leda voice, mono MP3, 64 kbps, the same settings and loudness as the World 4 cutscene clips. The 23 ids:
- w5-l01-open-v2-1, w5-l01-open-v2-2, w5-l01-vic-v2-1, w5-l01-vic-v2-2, w5-l01-def-v2-1
- w5-l02-open-v2-1, w5-l02-open-v2-2, w5-l02-vic-v2-1, w5-l02-vic-v2-2, w5-l02-def-v2-1
- w5-l03-open-v2-1, w5-l03-open-v2-2, w5-l03-vic-v2-1, w5-l03-vic-v2-2, w5-l03-def-v2-1
- w5-l04-open-v2-1, w5-l04-open-v2-2, w5-l04-vic-v2-1, w5-l04-vic-v2-2, w5-l04-def-v2-1
- w5-l05-open-v2-1, w5-l05-open-v2-2, w5-l05-def-v2-1

Letters with spaces between them (a r, i r, o a r) are read as letter names, one at a time.

Checks before you finish:
- Listen to every file to the end. A line of 40 words runs about 13 to 18 seconds. If a clip is cut off, silent, or the voice changes, record it again.
- Keep each file under 300 KB.
- If the daily voice limit stops you, stop, name the ids still missing in the session log, and tell Mr. Scott. Do not use a different voice.

Leave alone: every other audio file, every code file, the cutscene words, the pictures and the videos.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-497: 23 Leda cutscene clips recorded for World 5."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. Play the openings of Lava Steps and Titan Forge: Leda speaks each scene to the end. No "Voice unavailable".

CLAUDE TESTS AFTER:
`tools/studio-tests/cutscene_clip_check.py <studio> w5` (reads S-496's clips.json): 23 good; `s496.test.mts` with CLIPS and NEED_ALL.

---

## S-498: World 5 cutscene pictures, part 1 (5 pictures). Sync now

Status: ready (run after S-496)
Prewritten code: no (art and five picture lines)

PASTE INTO AI STUDIO:

```
Task S-498: paint five World 5 cutscene pictures and put them in their scenes. Do only this task. Files: five new pictures in src/assets/images/, the five "image" lines named below in src/data/level1.ts, docs/SESSION-LOG.md.

STYLE, the same for all five. Match the World 4 cutscene pictures. Pass these two pictures as references every time: src/assets/images/cutscene_opening_warden_1795457392314.jpg (the Warden) and src/assets/images/cutscene_w4_l1_open_v3_1797356894334.jpg (the style, the two people and how they stand).
- Semi-realistic dark fantasy digital painting, smooth brushwork, cinematic light, rich depth. No black ink outlines, no cel shading, no cartoon look.
- The Rift Warden: a woman with red hair tied back and a scar over her left eyebrow, steel shoulder plates, a long dark teal coat with crossed brown leather straps, a twisted wooden staff with a glowing cyan crystal.
- The Runner: a teenager seen only from behind, dark hood up, dark backpack, dark gloves, a glowing cyan rune band on each wrist. No face and no bare hands.
- World 5 is the inside of a volcano, the Ashfall Caldera: black cracked rock, glowing orange lava, drifting grey ash, dark smoky sky. Orange light from the lava, cyan light from the staff and bands, purple light from the rifts.
- Wide picture, 16:9, saved as JPG at 1280 pixels wide, under 250 KB. No words, letters, numbers or buttons in the picture. No blood. Keep faces and important things out of the outer tenth of the picture, because the scene slowly zooms.
- Copy each creature and tower from its game picture, named below, painted in this style.

THE FIVE PICTURES
1. cutscene_w5_l1_opening: Cinder Gate. The Warden and the Runner stand in front at the left, looking at a tall dark stone arch with an amber glow inside. Two stone roads cross on a bridge over a pool of lava. A purple rift glows in the rock on each side. Two Magma Slugs crawl on the road (sprite_magma_slug_1797305456277.jpg), a small flock of Ash Imps flies above (sprite_ash_imp_1797305663455.jpg), and a Cryo Cannon stands ready on the rock (sprite_cryo_cannon_1797305271622.jpg).
2. cutscene_w5_l1_victory: the same arch, calm now, glowing cyan and amber. The rifts are closed cracks. Frost covers part of the road and one slug is a still lump of cold rock. The Warden and the Runner look past it, up to a long stone stair beside a fall of lava.
3. cutscene_w5_l2_opening: Lava Steps. A long stone stair road comes down a cliff in stages and passes over a fall of lava on a small stone bridge. A purple rift glows at the top. One Lava Drake flies over the stair (sprite_lava_drake_1797364416877.jpg), a pack of Spark Mites pours down it (sprite_spark_mite_1797365397994.jpg), and a Rocket Launcher aims up from the rock (sprite_rocket_launcher_1797364207663.jpg). The two people stand at the bottom.
4. cutscene_w5_l2_victory: the stairs are quiet, with a few thin trails of smoke in the sky. The Warden and the Runner face a huge dark doorway in the volcano wall. Inside it, tall pillars of black glass shine in faint orange light.
5. cutscene_w5_l3_opening: Obsidian Hall. A great hall of black glass pillars with an empty dark throne at the end that has a tall amber crystal in it. Two Obsidian Knights with shields march in (sprite_obsidian_knight_1797436005229.jpg), and a Smoke Shade drifts between the pillars (sprite_smoke_shade_1797436651442.jpg). A Prism Tower splits one beam of light into three (sprite_prism_tower_1797435515243.jpg). The two people stand in front.

PUT THEM IN. In src/data/level1.ts change only the "image" value of these beats to the new file's path. Change nothing else in the file:
- w5-l01-open-v1-1 gets picture 1; w5-l01-vic-v1-1 gets picture 2
- w5-l02-open-v1-1 gets picture 3; w5-l02-vic-v1-1 gets picture 4
- w5-l03-open-v1-1 gets picture 5

Leave alone: every other picture, the battle maps, the videos, src/data/cutsceneScripts.ts, the voice clips, the battle and the numbers. Do not delete any old picture.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-498: World 5 cutscene pictures part 1 (Cinder Gate and Lava Steps opening and victory, Obsidian Hall opening) painted and wired in."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. The five pictures look like they belong with World 4's, and the Warden looks like herself.
3. The Runner is always seen from behind with the hood up.
4. No letters or extra people in any picture. If one is wrong, tell AI Studio which one to paint again.

CLAUDE TESTS AFTER:
Only the five image lines changed in level1.ts; sizes; Claude looks at each picture; `s496_w5_cutscenes.py` at both sizes.

---

## S-499: World 5 cutscene pictures, part 2 (5 pictures). Sync now

Status: ready (run after S-498)
Prewritten code: no (art and nine picture lines)

PASTE INTO AI STUDIO:

```
Task S-499: paint the last five World 5 cutscene pictures and put them in their scenes. Do only this task. S-498 must already be built. Files: five new pictures in src/assets/images/, the nine "image" lines named below in src/data/level1.ts, docs/SESSION-LOG.md.

STYLE: exactly the style, people and rules of Task S-498 (read it in docs/STUDIO-PROMPTS.md in the director's repo, jimmaoscott-lang/rift-runners, main). Pass these references every time: src/assets/images/cutscene_opening_warden_1795457392314.jpg and the new cutscene_w5_l1_opening picture from S-498.

THE FIVE PICTURES
1. cutscene_w5_l3_victory: Obsidian Hall is quiet. A cracked black shield lies on the floor and the amber crystal on the throne glows bright. Through a broken wall the Warden and the Runner see two dark ridges with a deep gorge between them and one signal fire burning at the end.
2. cutscene_w5_l4_opening: Charger Ridge. Two stone roads run down two ridges with a deep smoking gorge between them. Both end at a signal fire in an iron basket on a pile of stones. A purple rift glows at the top of each road. A Rock Charger with a big horn runs down one road (sprite_rock_charger_1797476193174.jpg), three Ember Hounds run down the other (sprite_ember_hound_1797513833295.jpg), and a Shock Trap sparks on the road (sprite_shock_trap_1797476106988.jpg). The two people stand by the fire.
3. cutscene_w5_l4_victory: the signal fire burns tall and the ridges are empty. The Warden and the Runner look down to the floor of the caldera, where a giant forge glows orange and white and a huge dark shape of stone and ash begins to rise in the smoke.
4. cutscene_w5_l5_opening: the Titan Forge. A giant anvil of black iron beside a pool of white-hot metal, with a purple rift open in front of it. One stone road coils out from it. The Ashfall Titan stands behind the forge, huge, stone and ash with lava in its cracks (sprite_ash_titan_1797526822645.jpg). Two Fire Elementals burn on the road (sprite_fire_elemental_1797526916910.jpg) and a Plasma Cannon stands ready (sprite_plasma_cannon_1797526724037.jpg). The two people look small in front. Serious and tense, with no gore.
5. cutscene_w5_defeat: a loss that is not hopeless. A signal fire has gone out and only smoke rises from it. Purple rift light spreads over the black rock and a few far creature shapes move past. The Warden kneels on one knee with one hand on the Runner's shoulder and her staff still glows cyan.

PUT THEM IN. In src/data/level1.ts change only the "image" value of these beats. Change nothing else in the file:
- w5-l03-vic-v1-1 gets picture 1
- w5-l04-open-v1-1 gets picture 2; w5-l04-vic-v1-1 gets picture 3
- w5-l05-open-v1-1 gets picture 4
- w5-l01-def-v1-1, w5-l02-def-v1-1, w5-l03-def-v1-1, w5-l04-def-v1-1 and w5-l05-def-v1-1 all get picture 5

Do not touch w5-l05-vic-v1-1 or public/assets/video/w5-boss-victory.mp4. Mr. Scott will provide the boss win scene later. Do not delete any old picture. Leave everything else alone.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-499: World 5 cutscene pictures part 2 (Obsidian Hall victory, Charger Ridge opening and victory, Titan Forge opening, World 5 defeat) painted and wired in."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. The same picture checks as S-498.
3. A loss on any World 5 level shows the new defeat picture.
4. A win on Titan Forge still plays its video.

CLAUDE TESTS AFTER:
Only the nine image lines changed; `PICS=1 s496_w5_cutscenes.py` at both sizes (every scene uses a World 5 picture); the Titan Forge video still plays.

---

## S-495: The "bal" sound tile in Hydra Pools

Status: tested (Dec 27, Studio 9f75816, Test 225)
Prewritten code: no (audio only; a sample to hear is in [studio-code/S-495](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-495))
Goes with: [Test 224](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), problem 1. **Sync now.** No voice credits.

Why: S-494 could not record "bal" in 8 tries, so the clip Mr. Scott marked wrong is still in the game. This one is made from two good clips in the same voice.

PASTE INTO AI STUDIO:

```
Task S-495: replace one clip, syl:bal, in words2. Audio only: change no code. Do only this task.

Files to change: public/assets/audio/words2/sprite.mp3, public/assets/audio/words2/manifest.json, docs/SESSION-LOG.md.
Leave alone: everything in src/ and scripts/, public/assets/audio/words/ (closed, S-337; read it, never write it), every other clip, the "es" Spanish audio, UI sounds and rule clips.

1. Record nothing and call no voice model. Run this exact command from the project root:
ffmpeg -y -i public/assets/audio/words/sprite.mp3 -filter_complex "[0]asplit[x][y];[x]atrim=start=3.2032:end=3.4432,asetpts=PTS-STARTPTS[a];[y]atrim=start=2654.5780:end=2654.9311,asetpts=PTS-STARTPTS[b];[a][b]acrossfade=d=0.03:c1=hsin:c2=hsin,afade=t=out:st=0.533:d=0.03,volume=0.7dB,apad=pad_dur=0.12" -ar 24000 -ac 1 -c:a pcm_s16le /tmp/syl_bal.wav
The result is 0.68 seconds long. Do not trim it, clean it or change its loudness.
2. Append it to the end of public/assets/audio/words2/sprite.mp3 the same way S-494 appended its clips (24,000 Hz, mono, 64 kbps constant bit rate, the same quiet gap between clips) and point the "syl:bal" entry in manifest.json at it. The old take stays in the file, unused. Do not move any other clip.
3. Run npm run check:audio. words/ must still be closed at 33162477 bytes. words2/sprite.mp3 must still show 1589 "en" clips. syl:bal may not appear on a FAIL line.
4. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-495: the bal sound tile made from bag and pal (words2)" with the check:audio summary.

Must keep working: tapping any word, choice, sound tile and rune; slow blend; rule cards; speech checking; Spanish clips; save data.
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. **Sync now.** Then on the [listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html), tick Changed only. Only "bal" shows. It should rhyme with pal and start with a clear b.

Claude tests after: `clip_scan.py` against 331c3d0 (only syl:bal changed); the speech checker on it.

---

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
