# AI Studio Prompts

Claude writes each prompt. Mr. Scott copies everything inside the prompt box into Google AI Studio (the `rift-runners-studio` app), lets it build, plays the change, and syncs to GitHub after the last prompt of the batch (or right away when a prompt says "Sync now"). The next Claude chat tests it against the "Done when" list. Rules for writing prompts are in `CLAUDE.md` ("Writing AI Studio prompts").

Newest at the top.

**Ready, in this order:** S-498 and S-499 (the World 5 cutscene pictures), then Blackout Hollow: Batch A, Words (S-500 to S-504), then Batch B, World (S-505 to S-508). S-509 is ON HOLD. The World 5 pictures and Blackout Hollow do not depend on each other, so either may go first; finish and sync one before you start the other.

S-495, S-496 and S-497 are built and tested. World 8 Level 3, Hydra Pools, is closed. S-478 to S-486 and S-488 to S-497 are built and tested. Do not run them again. S-487 is cancelled.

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

## World 5 cutscenes: S-498 and S-499 (run in this order)

Mr. Scott, Dec 27: make the World 5 cutscenes in the style of the other worlds. The words (S-496) and the voice (S-497) are in. These two prompts paint the pictures. The words are in [the cutscene scripts](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/CUTSCENE-SCRIPTS.md) (World 5 section). **The boss win scene is his:** he sends it later, and until then Titan Forge keeps the video it has now (S-283). No prompt here touches it.

Sync after S-498 and after S-499.

---

## S-498: World 5 cutscene pictures, part 1 (5 pictures). Sync now

Status: ready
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

# Batch A, Words: Blackout Hollow (World 8 Level 4)

Run S-500, S-501, S-502 and S-503, then sync. Run S-504, then sync. All code is written and tested ([Test 227](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)).

## S-500: Blackout Hollow word parts: new words

Status: ready
Prewritten code: yes, [studio-code/S-500](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-500)
Goes with: W8-L4 stage 3 (Build A, Words). First in the batch. No sync.

Why: Blackout Hollow teaches no new word part. It gives the parts of Rift Edge and Null Field 24 new words, and the tiles, cards and mic need to know them.

PASTE INTO AI STUDIO:

```
Task S-500: Blackout Hollow word parts: new words. Do only this task. The Studio must have S-497 or later.

This is prewritten code: copy studio-code/S-500 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/greekWords.ts, src/data/latinWords.ts, src/lib/speech.ts, src/lib/tapCheck.ts: use the .edits.txt file with the same name.
Do not copy S-500.patch.
Leave alone: every other file. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- The word telepathy starts with a weak beat (tuh-LEP-uh-thee), so on the mic its t may sound like d. (Claude, Dec 27, S-500)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-500: Blackout Hollow word parts: new words (studio-code/S-500)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Nothing new shows yet. Open Hydra Pools: one word works by tap and one on the mic.
3. Do not sync yet. Run S-501.

Claude tests after: Studio equals studio-code/S-500; `s500_502.test.mts` after S-502; the mic replay gives the same answer on all saved readings.

---

## S-501: Passage cards

Status: ready
Prewritten code: yes, [studio-code/S-501](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-501)
Goes with: W8-L4 stage 3 (Build A, Words). Run after S-500. No sync.

Why: The sentence cards of Hydra Pools grow into short passages of three sentences, and each passage is read three times. Reading the same text again is the best supported way to build fluency.

PASTE INTO AI STUDIO:

```
Task S-501: passage cards. Do only this task. S-500 must already be built.

This is prewritten code: copy studio-code/S-501 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/components/PassageCard.tsx, src/data/passages.ts, src/lib/passageCard.ts: new files, copy them whole.
- src/components/RuneForgePanel.tsx, src/lib/phraseCard.ts: use the .edits.txt file with the same name.
Do not copy S-501.patch.
Leave alone: every other file. The phrase cards of Rift Edge and Null Field and the sentence cards of Hydra Pools must look and work as before. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- A passage card is three sentences, read three times in a battle with 2 to 4 words between reads. Each read counts as three words and pays for three. The second and third reads pay the same as the first, and pay never depends on speed. (Mr. Scott and Claude, Dec 27, S-501)
- A passage is read one sentence at a time on the mic, and 9 words in 10 is a right read. By tap the student reads, taps Done, and one sentence comes back with a word missing. (Claude, Dec 27, S-501)
- "See my pace" shows a student their own words a minute for the three reads, side by side, only when they tap it after the third read. No goal, no clock and no rank, and a tap read never gets a number. (Mr. Scott, Dec 27, S-501)
- Nothing on a passage card plays by itself. The recorded passage is one tap away. (Mr. Scott and Claude, Dec 27, S-501)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-501: passage cards (studio-code/S-501)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Open Hydra Pools and forge words until a sentence card comes. It looks and works as before.
3. Do not sync yet. Run S-502.

Claude tests after: Studio equals studio-code/S-501; `w8l4_words_play.py` tap and mic parts after S-502; `w8l3_words_play.py` tap and mic.

---

## S-502: Blackout Hollow words, locks, battle orders and passages

Status: ready
Prewritten code: yes, [studio-code/S-502](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-502)
Goes with: W8-L4 stage 3 (Build A, Words). Run after S-501. No sync.

Why: The fourth World 8 level: its words, four mixed locks, scene captions, 48 battle orders and 8 passages.

PASTE INTO AI STUDIO:

```
Task S-502: Blackout Hollow words, locks, battle orders and passages. Do only this task. S-501 must already be built.

This is prewritten code: copy studio-code/S-502 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/battleOrders.ts, src/data/buildGround.ts, src/data/ellSpanish.ts, src/data/level1.ts, src/data/passages.ts, src/game/sprites.ts: use the .edits.txt file with the same name.
Do not copy S-502.patch or s500_502.test.mts.
Leave alone: every other file. Do not change any picture. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- World 8 Level 4 is Blackout Hollow. Its new creature is the Gloom Moth (id gloommoth). The names Leech Hollow and Rift Leech are not used. (Mr. Scott, Dec 27, S-502)
- Blackout Hollow has 64 real words and 12 made-up words from Claude's list only. Made-up words are tap only. No new word part: each of its four Rift Locks mixes one Latin pair of Rift Edge with one Greek pair of Null Field. (Claude, Dec 27, S-502)
- Blackout Hollow cards say "the nova", "the moth" and "the glass drake", because bomb and prism can not be read yet. (Mr. Scott, Dec 27, S-502)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-502: Blackout Hollow words, locks, battle orders and passages (studio-code/S-502)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. World 8 on the title screen shows a fourth level, Blackout Hollow.
3. Open it. It borrows the Hydra Pools map for now. The locks say con-, tele- and in-, photo- and ex-, bio- and inter-, -meter.
4. Forge words until a passage card comes: three sentences, "read 1 of 3", and a line that says what this read is for. Read it aloud, one sentence at a time. A few words later the same passage comes back as read 2, and after a right read you see your own gain. It has no recorded voice yet.
5. Do not sync yet. Run S-503.

Claude tests after: Studio equals studio-code/S-502; `s500_502.test.mts` 17 of 17; `tools/studio-tests/w8l4/words_all.sh` at both sizes; `word_gate.mts`.

---

## S-503: Blackout Hollow clips 1: words, made-up words and word parts

Status: ready
Prewritten code: no (audio only)
Goes with: W8-L4 stage 3 (Build A, Words). Run after S-502. **Sync now.** Uses voice credits.

Why: The new words and tiles need the recorded voice.

PASTE INTO AI STUDIO:

```
Task S-503: record 39 new clips into words2. Audio only: change no code. Do only this task. S-502 must already be built. If the voice limit stops you partway, keep what you recorded and tell Mr. Scott which clips are left.

Files to change: public/assets/audio/words2/sprite.mp3, public/assets/audio/words2/manifest.json, docs/SESSION-LOG.md.
Leave alone: everything in src/ and scripts/, every other clip, public/assets/audio/words/ (closed, S-337), the "es" Spanish audio, UI sounds and rule clips.

Before you start, run npm run check:audio and write down how many "en" clips words2/sprite.mp3 has (1589 is expected).
Voice Leda for every clip, American English, one word, normal speed, no pause in the middle. Record with the process in docs/VOICE-RECORDING.md.
1. The list is docs/drafts/w8l4-word-ipa.json in the rift-runners repo (39 keys). Record every key except _note, using the key exactly as the clip name. "ipa" is how it must sound; "say" is a hint for how to say it.
   Watch these. Capital letters mark the loud part:
   - tuh-LEP-uh-thee (the th of thin), al-TIM-uh-ter, kuh-MYOO-nuh-kate, top-uh-GRAFF-ik, by-oh-dih-GRAY-duh-bul, my-crow-PLASS-tik, jee-oh-SIGH-unss, trans-LOO-sunt, in-ter-SEK-shun, aw-toe-kum-PLEET.
   - AW-toe-foe-kus, FOE-toe-shoot, FOE-toe-cop-eez, BY-oh-fyoo-ul, SUB-toe-tul, IM-uh-grate, IM-print, IN-ter-face are loud at the start.
   - inhabit is in-HAB-it. graphed is one beat and ends in the sounds f and t: "graft".
   - The 7 keys that start with syl: are word parts alone, short and clear. The "say" line shows the sound. No word before or after them. For syl:pa the vowel is very short. If one still fails after 5 tries, leave it out: Claude will cut it from a clip the game already has.
   For the made-up words in this table skip Step 1 of docs/VOICE-RECORDING.md and go straight to Step 2 (gemini-4-live, Leda, coaching in systemInstruction from the "Must sound like" column). Give the voice ONLY the "Say this" text, never the key spelling. The blind check may write one of these as two words; that is fine.
   | Key name | Say this | Must sound like | Must NOT sound like |
   | comzump | com-ZUMP | COM as in "compare" said clearly, then ZUMP: UMP as in "jump" /kɑmˈzʌmp/ | zump alone, inzump |
   | teleclug | tell-uh-CLUG | TELL-uh as in "telephone", then CLUG: rhymes with "plug" /tɛləˈklʌg/ | clug alone, teleplug |
   | autoflimp | aw-toe-FLIMP | AW-toe as in "auto", then FLIMP: IMP as in "limp" /ɔtoʊˈflɪmp/ | flimp alone, autoblimp |
   | imvump | im-VUMP | IM as in "import", then a clear v: VUMP, UMP as in "jump" /ɪmˈvʌmp/ | vump alone, "in vump", "im bump" |
   | photoclug | foe-toe-CLUG | FOE-toe as in "photo", then CLUG: rhymes with "plug" /foʊtoʊˈklʌg/ | clug alone, photoplug |
   | microzump | my-crow-ZUMP | MY-crow as in "microchip", then ZUMP: UMP as in "jump" /maɪkɹoʊˈzʌmp/ | zump alone, microvump |
   | exshog | eks-SHOG | EKS as in "export", then SHOG: rhymes with "dog" /ɛksˈʃɑg/ | shog alone, "egg shog" |
   | subplish | sub-PLISH | SUB as in "subway", then PLISH: rhymes with "wish" /sʌbˈplɪʃ/ | plish alone, "publish" |
   | geovump | jee-oh-VUMP | JEE-oh, two full beats, then a clear v: VUMP /dʒioʊˈvʌmp/ | vump alone, a hard g, "geo bump" |
   | interclug | in-ter-CLUG | IN-ter as in "internet", then CLUG: rhymes with "plug" /ɪntɚˈklʌg/ | clug alone, interplug |
   | transvump | trans-VUMP | TRANS as in "transport", then a clear v: VUMP /tɹænsˈvʌmp/ | vump alone, "trans bump" |
   | plishmeter | PLISH-meeter | PLISH: rhymes with "wish", loud, then MEE-ter /ˈplɪʃmitɚ/ | meter alone, "publish meter" |
2. The blind check must match the "ipa" part by part: the same vowels, the same loud part, the same ending, no missing or extra sound, no pause. A weak vowel may be /ə/, /ʌ/ or /ɪ/. trans- may end in an s or a z sound. Up to 5 tries per key (8 for a made-up word); if a key still fails, leave it out, finish the rest and name it in your reply.
3. Length check, before packing: a clip must be shorter than 2.2 seconds after cleaning. Throw away a longer take, or a take with any extra words.
4. Clean them the same way as the other word clips: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, peak at -3 dB. Same settings as the rest of words2 (24,000 Hz, mono, 64 kbps constant bit rate). Append them to the end of public/assets/audio/words2/sprite.mp3 and add their entries to its manifest.json. Do not move any other clip.
5. Run npm run check:audio. words/ must still be closed at 33162477 bytes. words2/sprite.mp3 must show 39 more "en" clips than before you started (1628). None of the 39 new keys may appear on a FAIL line. The only other new FAIL lines allowed are "missing from every words manifest" for keys that S-504 records.
6. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-503: Blackout Hollow clips 1: words, made-up words and word parts (words2)" with the check:audio summary, the size of words2/sprite.mp3 in bytes, and any key that needed more than 2 tries.

Must keep working: tapping any word, choice, sound tile and rune; slow blend; rule cards; speech checking; Spanish clips; save data.
```

Done when (Mr. Scott checks):
1. Lint and build pass; AI Studio says words2 has 39 more clips (1628) and words/ is closed. If it left any clip out, tell Claude which ones.
2. In Blackout Hollow, tap a new word such as telepathy: you hear the recorded voice.
3. **Sync now.** Then run S-504.

Claude tests after: `clip_scan.py --hear` against the build before; words2 gains exactly the 39 keys at its end; words/ unchanged; check:audio; `clip_hear.py`.

---

## S-504: Blackout Hollow clips 2: tap choices, card words and the eight passages

Status: ready
Prewritten code: no (audio only)
Goes with: W8-L4 stage 3 (Build A, Words). Run after S-503 is synced. **Sync now.** Uses voice credits.

Why: Students hear each tap choice, each word on a card, and the whole passage when they ask for it. The eight passages matter most: each one is the model of a smooth read.

PASTE INTO AI STUDIO:

```
Task S-504: record 48 new clips into words2 and 12 into ui. Audio only: change no code. Do only this task. S-503 must already be synced. If the voice limit stops you partway, keep what you recorded and tell Mr. Scott which clips are left.

Files to change: public/assets/audio/words2/sprite.mp3, public/assets/audio/words2/manifest.json, public/assets/audio/ui/sprite.mp3, public/assets/audio/ui/manifest.json, docs/SESSION-LOG.md.
Leave alone: everything in src/ and scripts/, every other clip, public/assets/audio/words/ (closed, S-337), the "es" Spanish audio, UI sounds and older rule clips.

Before you start, run npm run check:audio and write down how many "en" clips words2/sprite.mp3 has. Count the "en" clips in ui/manifest.json too (190 is expected).
Voice Leda for every clip, American English, normal speed. Record with the process in docs/VOICE-RECORDING.md.
1. Single words, 48, into words2. There are two lists in the rift-runners repo: docs/drafts/w8l4-choice-ipa.json (14 keys) and docs/drafts/w8l4-card-ipa.json (34 keys). Record every key except _note, using the key exactly as the clip name. "ipa" is how it must sound.
   Watch these:
   - DED-uh-kate, kuh-MYOO-nuh-tee, SIM-puh-thee, dih-GRAY-duh-bul, tuh-POG-ruh-fee, IM-uh-grunt, im-PLOR, REE-sunt.
   - copies, beans, cools, crawls, hurts, intervals, jams, loads, numbers, pairs, trucks, waves and words each keep the s or z sound at the end. moths ends in the sounds th and s.
   - laughed is "laft", zapped is "zapt", one beat each. loaded is LOAD-id, translated is trans-LAY-tid, transferred is trans-FURD.
2. The blind check for a word must match the "ipa" part by part: the same vowels, the same ending, no missing or extra sound, no pause. A weak vowel may be /ə/, /ʌ/ or /ɪ/. Up to 5 tries per key; if a key still fails, leave it out, finish the rest and name it in your reply. A one-word clip must be shorter than 2.2 seconds after cleaning.
3. Clean them the same way as the other word clips: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, peak at -3 dB. Same settings as the rest of words2 (24,000 Hz, mono, 64 kbps constant bit rate). Append them to the end of public/assets/audio/words2/sprite.mp3 and add their entries to its manifest.json. Do not move any other clip.
4. The eight passages, one clip each, into the ui pack. The text is also in docs/drafts/w8l4-passage-ui.json. The clip id comes first; give the voice only the text after it, with its marks.
   passage.w8h01.v1: A scout sent a plan by telegraph at dawn. Did the captain confirm it? Yes, and the crew will construct a nova by the road.
   passage.w8h02.v1: The scouts have no telepathy. "Then communicate with a flag!" the captain said. Now each scout on the rim can connect with the camp.
   passage.w8h03.v1: Moths inhabit the floor of the hollow, and they jam any tower close by. One jammed the microchip in my camera! Now my report is incomplete.
   passage.w8h04.v1: The scout took up photography on the rim. "Did you include the drake?" the captain asked. The scout held up a print of one impolite drake.
   passage.w8h05.v1: It is subzero in the hollow at night. "Expect moths at dusk," the biologist said. They wake when the floor cools, and they come in swarms.
   passage.w8h06.v1: The camp trucks run on biofuel. Can the scouts explore the hollow and extend the map? A moth swarm is in the tank!
   passage.w8h07.v1: A glass drake has translucent plates, so no beam can hurt it. Did the altimeter show how high it flies? Yes, the scout graphed each trip.
   passage.w8h08.v1: The scout drew an infographic of the hollow. "Translate it for me!" the captain said. The graphics had no words at all.
   Read each one the way a good reader reads aloud to a friend: smooth, clear, at an easy speed, the whole passage in one take. Follow the marks. A short pause at a comma. The voice drops at a period and goes up at the end of a question. A strong voice at an exclamation mark, with no shouting. Words in quotation marks sound the way that person would say them, and the tag after them ("the captain said") is plain. Leave about 0.4 seconds between two sentences. a is said "uh" and the is said "thuh" ("thee" before a vowel is fine).
   The blind check must hear every word, in order, with none missing or changed. Each clip runs about 8 to 14 seconds. Do not cut a passage at a pause.
5. Four card lines, into the ui pack like the other rule clips:
   rule.passage_read1.v1: "First read. Get each word."
   rule.passage_read2.v1: "Second read. Keep the words and follow the marks."
   rule.passage_read3.v1: "Third read. Make it sound like speaking."
   rule.read_again.v1: "Good readers go back. The first read is for the words. The next read is for the sense and the sound."
6. Run npm run check:audio. words/ must still be closed at 33162477 bytes. words2/sprite.mp3 must show 48 more "en" clips than before you started (1676 when S-503 left none out) and must stay under 20 MB. ui/manifest.json must have 12 more "en" clips (202). None of the new keys may appear on a FAIL line. No key in docs/word-ipa.json may show "missing from every words manifest", except a key S-503 left out.
7. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-504: Blackout Hollow clips 2: tap choices, card words (words2), eight passages and four card lines (ui)" with the check:audio summary, the sizes of words2/sprite.mp3 and ui/sprite.mp3 in bytes, and any key that needed more than 2 tries.

Must keep working: tapping any word, choice, sound tile and rune; slow blend; rule cards; speech checking; Spanish clips; save data.
```

Done when (Mr. Scott checks):
1. Lint and build pass; AI Studio says words2 has 48 more clips and ui has 12 more. If it left any clip out, tell Claude which ones.
2. In Blackout Hollow, tap the speaker on a passage card: the whole passage plays, read smoothly, the way its marks ask.
3. Tap the line under the passage ("First read. Get each word."): a recorded voice reads it.
4. **Sync now.** Then tell Claude, so the listening page can be rebuilt.

Claude tests after: `clip_scan.py --hear`; words2 gains exactly the 48 keys and ui the 12 ids, nothing else moved; the passages on the `/passage` checker; `s500_502.test.mts` with CLIPS=1; rebuild the listening page (with the eight passages), the mic test page and the learning card page (with Read it again and the three lines), stage 4.

---

# Batch B, World: Blackout Hollow

Run S-505, S-506 and S-507, then sync. Run S-508, then sync. You can run this batch before or after you listen to the clips. Your three pictures are in the project already and match the art list.

## S-505: Nova Bomb, Gloom Moth and Prism Drake

Status: ready
Prewritten code: yes, [studio-code/S-505](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-505)
Goes with: W8-L4 stage 5 (Build B, World). First in the batch. S-502 must be built. No sync.

Why: The new tower and the two new creatures, with your three pictures.

PASTE INTO AI STUDIO:

```
Task S-505: Nova Bomb, Gloom Moth and Prism Drake. Do only this task. S-502 must already be built.

This is prewritten code: copy studio-code/S-505 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/components/BattleHUD.tsx, src/game/CanvasBattleEngine.ts, src/data/ellSpanish.ts, src/data/intel.ts, src/data/level1.ts, src/data/loadoutGroups.ts, src/game/sprites.ts, src/balance/testPlans.ts, src/balance/planned/plannedCreatures.ts, src/balance/planned/plannedLevels.ts: use the .edits.txt file with the same name.
Do not copy S-505.patch.
Leave alone: every other file. Do not change any picture. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- The Nova Bomb loads for about six seconds, then one blast hits a very wide patch of road, on the ground and in the air. No coat, shell or shield takes anything off it. It can not aim at a hidden creature. No limit on how many. Both of its specialties, Supernova and Nova Shell, are open from the start. (Mr. Scott and Claude, Dec 27, S-505)
- The Gloom Moth crawls on the ground in swarms. Every 4 seconds it jams the closest tower within its reach (4.5) for 2 seconds. It can not jam a road trap or a Golem. (Mr. Scott and Claude, Dec 27, S-505)
- The Prism Drake flies and has plates. No beam can hurt it, and a beam tower never aims at it. (Mr. Scott and Claude, Dec 27, S-505)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-505: Nova Bomb, Gloom Moth and Prism Drake, with their three pictures (studio-code/S-505)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Open Rift Edge and Hydra Pools: they look and play as before. The new tower shows after S-506.
3. Do not sync yet. Run S-506.

Claude tests after: Studio equals studio-code/S-505; `s505_507.test.mts` after S-507; `w8l4_world_play.py` parts m, n and r at both sizes.

---

## S-506: Blackout Hollow map, waves and health

Status: ready
Prewritten code: yes, [studio-code/S-506](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-506)
Goes with: W8-L4 stage 5 (Build B, World). Run after S-505. No sync.

Why: Your painted map with its tower ground, seven waves, and the health the smart plans set.

PASTE INTO AI STUDIO:

```
Task S-506: Blackout Hollow map, waves and health. Do only this task. S-505 must already be built.

This is prewritten code: copy studio-code/S-506 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/game/CanvasBattleEngine.ts, src/data/buildGround.ts, src/data/level1.ts, src/game/sprites.ts: use the .edits.txt file with the same name.
Do not copy S-506.patch.
Leave alone: every other file. The Blackout Hollow painting is already in src/assets/images; do not change it. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Blackout Hollow has one rift and one road that makes an S across the floor of a sunken hollow. Towers stand on the floor or up on the rim. No tower stands on the slope. There is no deep water and no Net Boat. (Mr. Scott and Claude, Dec 27, S-506)
- Blackout Hollow health: Easy 0.3 with its own smaller waves, Normal 0.4, Hard 0.56, Expert 0.58 with 10% more creatures; 820 start crystals. The Chrono Tower does two fifths of its harm here, and the Gamma Ray's glow does half. (Claude, Dec 27, smart plans on the traced map, S-506)
- The Rift label on Blackout Hollow sits on the rock beside the rift. (Claude, Dec 27, S-506)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-506: Blackout Hollow map, waves and health (studio-code/S-506)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Open Blackout Hollow: your own map, one purple rift, and one pale road in an S across the floor.
3. Try to place a tower on the dark slope: the game says "No tower can stand on the slope".
4. Place one tower on the floor beside the road and one up on the rim. When a moth comes by, the floor tower goes dim and says Jam. The rim tower keeps on.
5. Do not sync yet. Run S-507.

Claude tests after: Studio equals studio-code/S-506; `built_vs_draft.mts` 64 of 64; `engine_grid.py` 0 differ; `w8l4_world_play.py` parts a, e and v, also at 1366 x 650 and 1093 x 500.

---

## S-507: Blackout Hollow scout reports

Status: ready
Prewritten code: yes, [studio-code/S-507](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-507)
Goes with: W8-L4 stage 5 (Build B, World). Run after S-506. **Sync now.**

Why: Scout reports for Blackout Hollow. Each leaves one thing unsaid, and the question asks the student to work it out.

PASTE INTO AI STUDIO:

```
Task S-507: Blackout Hollow scout reports. Do only this task. S-506 must already be built.

This is prewritten code: copy studio-code/S-507 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/scoutReports.ts: use the .edits.txt file with the same name.
Do not copy S-507.patch or s505_507.test.mts.
Leave alone: every other file. Every older level's scout reports must stay as they are. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-507: Blackout Hollow scout reports (studio-code/S-507)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play Blackout Hollow to Wave 2: a scout report opens about a tower that went dark and one on the rim that kept on.
3. **Sync now.** Then run S-508.

Claude tests after: Studio equals studio-code/S-507; `s505_507.test.mts` 8 of 8; `tools/studio-tests/w8l4/world_all.sh` at both sizes.

---

## S-508: Blackout Hollow looks

Status: ready
Prewritten code: no (look only)
Goes with: W8-L4 stage 5 (Build B, World). Run after S-507 is synced. **Sync now.**

Why: Claude's code draws a plain shell and ring and gives the two creatures the walks of older ones. The look is AI Studio's job.

PASTE INTO AI STUDIO:

```
Task S-508: Blackout Hollow looks. Do only this task. S-507 must already be built and synced.

All drawing is in src/game/CanvasBattleEngine.ts. The places to restyle are marked "S-505 look".
1. The Nova Bomb. While it loads, the pale core inside its glass shell grows slowly brighter, once, so a student can see when the next shot is near; it is dim again after the shot. The shell flies in a high, calm arc: dark smoky glass with a pale blue white core and a dark edge, and a soft shadow on the ground where it will land. Where it lands, one wide soft pale blue ring opens to the exact edge of the blast and fades once in 0.7 seconds, with a light wash inside. Keep the dark blue edge under the ring: without it students can not see pale blue on the pale road. Supernova (specialty A): a slightly larger shell. Nova Shell (specialty B): a smaller, denser shell and a tight ring. No flash, no white screen, no shaking screen.
2. The Gloom Moth. It crawls with its wings folded: small quick steps of its legs, its body low, its feelers moving a little. It never flies and never opens its wings. The moths of a swarm do not step in time with each other. Keep it at its present size, and easy to see on the dusty floor and the pale road.
3. The jam. When a moth jams a tower, one thin line runs from the moth to the tower and fades in 0.3 seconds, as the Hornet Drone's does. Keep the yellow line, the dim tower and the "Jam" badge exactly as the Hornet Drone has them, so students know them at once.
4. The Prism Drake. A lean, steady glide with slow wing beats, and its shadow on the ground below. Thin pale lines may shine softly along its glass plates as it turns. When a beam tower is near, nothing special shows: no beam ever aims at it.
5. The falls. A fallen moth folds its legs and fades to grey dust over about 0.5 seconds. A fallen drake glides down and its plates come apart into a few dull glass pieces that fade over about 0.6 seconds. No bright burst for either one.
No flashing: nothing may blink, flash the screen, or brighten and fade over and over. Follow the calm motion setting (this.isCalmMotion()): a still ring, no glow that grows, no sway and no shine. Keep it light enough for a school Chromebook: up to 10 moths can be on the road at once, so no new blur filters, no new shadowBlur on anything drawn every frame, and reuse offscreen pictures for tints and edges.
Do not change any damage, range, timing, target, health, number, creature, wave, sound or word. Do not change how long a jam lasts. Do not move the Rift Anchor badge or the Rift label. Do not change the three pictures. Do not change src/components/PassageCard.tsx. Leave every other file alone, except docs/SESSION-LOG.md. Every older level must look as before.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-508: Blackout Hollow looks."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Build a Nova Bomb: you can see it load, the ring is easy to see on the pale road, and nothing flashes.
3. A moth swarm crawls and does not fly. A jammed tower goes dim with the Jam badge you know.
4. You like how it looks. If one thing is off, tell AI Studio directly.
5. **Sync now.** Then tell Claude for the test.

Claude tests after: no number, target or timing changed (diff); flash measure on the loading glow, the ring, the jam and both falls; calm motion; the ring's contrast on the road (2.4 or more); drawing cost with a full Wave 7; both labels where S-506 put them.

---

# Batch C, Fixes and balance: Blackout Hollow

Claude adds the fix prompts here after your listening list (stage 4) and the stage 6 test. One prompt is written now, because one doubt is already known: the Lab's robot almost never wins Hard, and a student who only follows the Intel cards loses it.

## S-509: Blackout Hollow Hard health 0.56 to 0.54

Status: ON HOLD. Do not run unless Mr. Scott plays Hard and finds it too hard
Prewritten code: yes, [studio-code/S-509](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-509)
Goes with: W8-L4 stage 7 (Build C). S-507 must be built.

Why: 0.56 is the number the rule for strong players picks. 0.54 is the next step down and still inside that rule.

PASTE INTO AI STUDIO:

```
Task S-509: Blackout Hollow Hard health 0.56 to 0.54. Do only this task. S-507 must already be built.

This is prewritten code: copy studio-code/S-509 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts: use the .edits.txt file with the same name.
Do not copy S-509.patch.
Leave alone: every other file and every other number.

In "Mr. Scott's decisions" in BUILD.md, in the line that starts "Blackout Hollow health:", change "Hard 0.56" to "Hard 0.54".

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-509: Blackout Hollow Hard health 0.56 to 0.54 (studio-code/S-509)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Blackout Hollow on Hard feels hard and fair.

Claude tests after: Studio equals studio-code/S-509; smart plans on Hard; no other level moved.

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
