# AI Studio Prompts

Claude writes each prompt. Mr. Scott copies everything inside the prompt box into Google AI Studio (the `rift-runners-studio` app), lets it build, plays the change, and syncs to GitHub after the last prompt of the batch (or right away when a prompt says "Sync now"). The next Claude chat tests it against the "Done when" list. Rules for writing prompts are in `CLAUDE.md` ("Writing AI Studio prompts").

Newest at the top.

**Waiting: the Keeper Throne Words batch, S-434 to S-436 (run now), then the World batch, S-437 to S-440 (after the three sprites).** Everything through S-433 is built and tested; the finished prompts are in the [archive](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md).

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

## W7-L5 Keeper Throne, the World 7 boss (stage 2, Dec 25)

Seven prompts in two batches. Build C comes later.

1. **Words batch, run now:** S-434, S-435, S-436. One sync, after S-436. Then Claude rebuilds the listening page.
2. **World batch, after the three sprites are painted** ([art list, W7-L5-B to D](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W7.md)): S-437, S-438, S-439 (sync), S-440 (sync).
3. **Build C, fixes and balance:** written after Claude tests the World batch, because it holds what that test finds. It is expected to cover any health change, the alarms list, and sprite or look fixes.

There are no new words, rule cards or mic rules in this level, so it needs no robot voice test and only 26 new clips.

---

## S-434: Keeper Throne words, locks and scenes

Status: ready
Prewritten code: yes, [studio-code/S-434](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-434)
Goes with: W7-L5 stage 3 (Build A, Words). First in the batch. No sync.

Why: The boss level reviews all of World 7: its words, four locks and scene captions.

PASTE INTO AI STUDIO:

```
Task S-434: Keeper Throne words, locks and scenes. Do only this task. S-433 must already be built (it is).

This is prewritten code: copy studio-code/S-434 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/components/TitleScreen.tsx, src/data/buildGround.ts, src/data/ellSpanish.ts, src/data/level1.ts, src/game/sprites.ts: use the .edits.txt file with the same name.
Do not copy S-434.patch.
Leave alone: every other file. The Keeper Throne painting is already in src/assets/images; do not change it. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- World 7 Level 5 is Keeper Throne, the World 7 boss level, with 64 real words and 12 made-up words from Claude's list only, all from World 7 Levels 1 to 4, and four Rift Locks: -ed, -ly, re-, and -tion with -sion. (Claude, Dec 25, S-434)
- The Shifting Sands mic stays as it is. The vowel slips it cannot hear are left to tap mode. Add no extra Sound check and no stricter rule. (Mr. Scott, Dec 24)
- Keeper Throne: Mr. Scott approved the map, the boss rule (the Vault Keeper turns to sand for 3 seconds at two thirds and at one third of its health, and an Ion Beam hit makes it solid), Keeper health 4,400 to start, the name Phase Sniper, and both looks. No skulls, no bones. (Mr. Scott, Dec 24)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-434: Keeper Throne words, locks and scenes (studio-code/S-434)."
```

Done when (Mr. Scott checks):
1. Lint and build pass, and AI Studio reports every edit found.
2. The title page shows World 7 with Level 5, Keeper Throne. It looks like Shifting Sands until S-438. That is fine.
3. Start it: the four locks say -ed, -ly, re-, then -tion, -sion.
4. Do not sync yet. Run S-435.

Claude tests after: Studio equals studio-code/S-434; s434_435.test.mts after S-435; `w7l5_words_play.py` at both sizes.

---

## S-435: Keeper Throne battle orders and Rift Seal

Status: ready
Prewritten code: yes, [studio-code/S-435](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-435)
Goes with: W7-L5 stage 3 (Build A, Words). Run after S-434. No sync.

Why: 48 battle orders and the boss level's Rift Seal, "The Last Throne".

PASTE INTO AI STUDIO:

```
Task S-435: Keeper Throne battle orders and Rift Seal. Do only this task. S-434 must already be built.

This is prewritten code: copy studio-code/S-435 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/battleOrders.ts, src/data/riftSeal.ts: use the .edits.txt file with the same name.
Do not copy S-435.patch or s434_435.test.mts.
Leave alone: every other file. Every older order and Seal must stay as it is. Do not change the Rift Seal screen or its pay. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Keeper Throne cards call the Vault Keeper "the keeper", the Vault Drake "the vault drake" or "the drake", the Phase Sniper "the sniper", and the Ion Beam "the ion beam". (Claude, Dec 25, S-435)
- The Keeper Throne Rift Seal is "The Last Throne". (Claude, Dec 25, S-435)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-435: Keeper Throne battle orders and Rift Seal (studio-code/S-435)."
```

Done when (Mr. Scott checks):
1. Lint and build pass, and AI Studio reports every edit found.
2. Play Keeper Throne to Wave 3: a Battle Order opens. A few of its words use the robot voice until S-436.
3. Do not sync yet. Run S-436.

Claude tests after: Studio equals studio-code/S-435; s434_435.test.mts 8 of 8.

---

## S-436: Keeper Throne card word clips

Status: ready
Prewritten code: no (audio only)
Goes with: W7-L5 stage 3 (Build A, Words). Run after S-435. **Sync now.** Uses voice credits (26 clips).

Why: Students can tap any word on a card. These 26 card words have no recorded voice yet. The level's own words and tap choices all have one.

PASTE INTO AI STUDIO:

```
Task S-436: record 26 new clips into words2. Audio only: change no code. Do only this task. S-435 must already be built. If the voice limit stops you partway, keep what you recorded and tell Mr. Scott which clips are left.

Files to change: public/assets/audio/words2/sprite.mp3, public/assets/audio/words2/manifest.json, docs/SESSION-LOG.md.
Leave alone: everything in src/ and scripts/, every other clip, public/assets/audio/words/ (closed, S-337), the "es" Spanish audio, UI sounds and rule clips.

Before you start, run npm run check:audio and write down how many "en" clips words2/sprite.mp3 has (1064).
Voice Leda for every clip, American English, one word, normal speed, no pause in the middle. Record with the process in docs/VOICE-RECORDING.md.
1. The list is docs/drafts/w7l5-card-ipa.json in the rift-runners repo: 26 keys. Record every key except _note, using the key exactly as the clip name. "ipa" is how it must sound. The keys are: across, beats, corner, dent, drakes, fits, follows, fool, helper, keeper, older, oldest, powers, reports, rested, sees, slowest, sniper, spotted, strength, tried, very, waited, waiting, wings, wishing.
   Watch these:
   - sees, wings, powers and follows end in a z sound. drakes, beats, fits and reports end in a clear s.
   - rested, spotted and waited have two beats and end in "id". tried has one beat and ends in d.
   - strength keeps every sound: str, eng, k, th. The th is at the end.
   - oldest and slowest end in a clear st. older is OHL-der.
   - reports is ree-PORTS, loud at the end. fool rhymes with cool, never "full".
2. The blind check must match the "ipa" part by part: the same vowels, the same ending, no missing or extra sound, no pause. A weak vowel may be /ə/ or /ɪ/. Up to 5 tries per key; if a key still fails, leave it out, finish the rest and name it in your reply.
3. Clean them the same way as the other word clips: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, peak at -3 dB. Same settings as the rest of words2 (24,000 Hz, mono, 64 kbps constant bit rate). Append them to the end of public/assets/audio/words2/sprite.mp3 and add their entries to its manifest.json. Do not move any other clip.
4. Run npm run check:audio. words/ must still be closed at 33162477 bytes. words2/sprite.mp3 must show 26 more "en" clips than before you started (1090). None of the 26 new keys may appear on a FAIL line.
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-436: Keeper Throne card word clips (words2)" with the check:audio summary, the size of words2/sprite.mp3 in bytes, and any key that needed more than 2 tries.

Must keep working: tapping any word, choice, sound tile and rune; slow blend; rule cards; speech checking; Spanish clips; save data.
```

Done when (Mr. Scott checks):
1. Lint and build pass; AI Studio says words2 has 26 more clips and words/ is closed. If it left any clip out, tell Claude which ones.
2. In Keeper Throne, open a Battle Order and tap its words: each plays the recorded voice.
3. **Sync now.** Then tell Claude, so the listening page can be rebuilt.

Claude tests after: words2 gains exactly the 26 keys at its end, nothing else moved; `CLIPS=1` s434_435.test.mts 9 of 9; `CLIPS=1` `w7l5_words_play.py`; rebuild the listening page (stage 4).

---

## S-437: Phase Sniper, Vault Drake and the Vault Keeper

Status: ready
Prewritten code: yes, [studio-code/S-437](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-437)
Goes with: W7-L5 stage 5 (Build B, World). First in the batch. S-436 must be synced and the three sprites banked. No sync.

Why: The new tower, the new flier and the boss with its Sand Form, the same in the game and in the Balance Lab.

PASTE INTO AI STUDIO:

```
Task S-437: Phase Sniper, Vault Drake and the Vault Keeper. Do only this task. S-435 must already be built.

This is prewritten code: copy studio-code/S-437 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/components/BattleHUD.tsx, src/game/CanvasBattleEngine.ts, src/data/ellSpanish.ts, src/data/intel.ts, src/data/level1.ts, src/balance/planned/plannedLevels.ts, src/balance/sim.ts, src/game/sprites.ts, src/balance/testPlans.ts: use the .edits.txt file with the same name.
Do not copy S-437.patch.
The pictures: after the edits, open src/game/sprites.ts. Three lines are marked "S-437 stand-in". In src/assets/images find the files whose names start with sprite_phase_sniper_, sprite_vault_drake_ and sprite_vault_keeper_, and point the lines phasesniper, vaultdrake and vaultkeeper at them. That is the only change to the copied code you may make. If one of the three files is missing, leave its line as it is and tell Mr. Scott which one.
Leave alone: every other file. Do not change any picture. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- The Phase Sniper takes one strong shot at a time, on the ground or in the air, with a very long reach. Metal and gold coats, shields and sand do not stop it. It sees hidden creatures by itself but lights no ring for other towers. At most 3 on the map. Void Round is open now; Ghost Round opens in World 8. (Mr. Scott and Claude, Dec 24, S-437)
- The Vault Drake is a flier made of sand and follows the Sand Wraith rule: only light, the Phase Sniper and Meteor hurt it until an Ion Beam hit makes it solid for 3 seconds. Health 300. (Claude, Dec 24, S-437)
- The Vault Keeper has 4,400 health. Under two thirds and again under one third of its health it turns to sand for 3 seconds and follows the Sand Wraith rule. The change is a slow fade, never a flash. The numbers are in KEEPER_RULES in src/data/level1.ts; the game and the Balance Lab both read them. (Mr. Scott and Claude, Dec 24, S-437)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-437: Phase Sniper, Vault Drake and the Vault Keeper (studio-code/S-437)."
```

Done when (Mr. Scott checks):
1. Lint and build pass, and AI Studio names the three picture files it used.
2. Play any older level for one wave: it works as before.
3. Do not sync yet. Run S-438.

Claude tests after: Studio equals studio-code/S-437 except the three picture lines; s437_439.test.mts after S-439; saved plans of the older levels 0 moved; check each sprite for gaps where the background was taken away.

---

## S-438: Keeper Throne map, waves and health

Status: ready
Prewritten code: yes, [studio-code/S-438](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-438)
Goes with: W7-L5 stage 5 (Build B, World). Run after S-437. No sync.

Why: The traced map, its tower ground, seven waves, and the health the smart plans set.

PASTE INTO AI STUDIO:

```
Task S-438: Keeper Throne map, waves and health. Do only this task. S-437 must already be built.

This is prewritten code: copy studio-code/S-438 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/game/CanvasBattleEngine.ts, src/data/buildGround.ts, src/data/level1.ts, src/game/sprites.ts: use the .edits.txt file with the same name.
Do not copy S-438.patch.
Leave alone: every other file. The Keeper Throne painting is already in src/assets/images; do not change it. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Keeper Throne has one rift behind the throne and one road. No tower stands on the throne steps, the north wall or the sunken floor. (Mr. Scott and Claude, Dec 24, S-438)
- Keeper Throne health: Easy 0.20, Normal 0.32, Hard 0.36, Expert 0.38 with 10% more creatures; 880 start crystals. Easy and Normal have their own wave lists. The Chrono Tower does two fifths of its harm here. The Vault Keeper comes only in the Final Wave with full locks. (Claude, Dec 24, smart plans on the traced map, S-438)
- On Keeper Throne the Rift label sits on the wall to the right of the door, and the Rift Anchor badge to the right of the lamp. (Claude, Dec 25, S-438)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-438: Keeper Throne map, waves and health (studio-code/S-438)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Open Keeper Throne: one purple rift behind the throne at the top, one cream road, and "Rift Anchor 20/20" beside the crates.
3. Try to place a tower on the throne steps: the game says "No tower can stand on the throne steps".
4. Do not sync yet. Run S-439.

Claude tests after: Studio equals studio-code/S-438; `built_vs_draft.mts` 0 different; `w7l5_play.py` parts a and b; both labels at 1366 x 650 and 1093 x 500.

---

## S-439: Keeper Throne scout reports

Status: ready
Prewritten code: yes, [studio-code/S-439](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-439)
Goes with: W7-L5 stage 5 (Build B, World). Run after S-438. **Sync now.**

Why: A scout report before Waves 2 to 7, each with a cause and effect question.

PASTE INTO AI STUDIO:

```
Task S-439: Keeper Throne scout reports. Do only this task. S-438 must already be built.

This is prewritten code: copy studio-code/S-439 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/scoutReports.ts: use the .edits.txt file with the same name.
Do not copy S-439.patch or s437_439.test.mts.
Leave alone: every other file. Every older level's scout reports must stay as they are. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Keeper Throne scout reports ask about cause and effect, as in the rest of World 7. The Wave 7 report names the keeper only when the locks are full. (Claude, Dec 25, S-439)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-439: Keeper Throne scout reports (studio-code/S-439)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play Keeper Throne to Wave 2: a scout report opens and asks "Why will you not see a wisp without a ring of light? It is ...".
3. **Sync now.** Then run S-440.

Claude tests after: Studio equals studio-code/S-439; s437_439.test.mts 8 of 8; `w7l5_play.py` 46 of 46 at both sizes.

---

## S-440: Keeper Throne looks

Status: ready
Prewritten code: no (look only)
Goes with: W7-L5 stage 5. Run after S-439 is synced. **Sync now.**

Why: Claude's code draws a plain sniper line and a plain fade to sand. The look is AI Studio's job.

PASTE INTO AI STUDIO:

```
Task S-440: Keeper Throne looks. Do only this task. S-439 must already be built and synced.

All drawing is in src/game/CanvasBattleEngine.ts. The places to restyle are marked "S-437 look".
1. The Phase Sniper's shot. One thin, straight pale blue line that starts at the tip of the long barrel in the new picture and ends on the creature. Move the start point so it touches the barrel tip facing left and facing right. Soft edges, fades out in under 0.3 seconds. Void Round (specialty B): the same line, a little thicker. No white flash, nothing that lights up the screen.
2. The Vault Keeper while it is sand (sandVis, 0 to 1). It fades over half a second to a warm sand color, a little see-through, with a few loose grains that trail behind it and fade in 0.6 seconds. It fades back the same way. Keep the words "TURNS TO SAND!".
3. The Vault Keeper when an Ion Beam makes it solid. The same soft, steady violet-white edge as the Sand Wraith (solidVis).
4. The Vault Keeper's gold shell ring. Thin, soft and steady at its feet, sized to the new picture.
5. The Vault Keeper's walk. Slow and heavy, with a small lean. No shaking screen.
6. The Vault Keeper's fall. It breaks up into falling sand and settles over about 1 second, as soft as the Overlord's break-up (cr.type === 'overlord' shows how). No big flash and no bright rings. Keep the words "THE KEEPER FALLS!".
7. The Vault Drake. Smooth wing movement in the air, the same see-through sand and grains as the Sand Wraith, and the same solid edge.
No flashing: nothing may blink, flash the screen, or brighten and fade over and over. Follow the calm motion setting (this.isCalmMotion()): no grains, no lean and no drift; the sand color, the solid edge and the ring still show, and stay steady. Keep it light enough for a school Chromebook: no new blur filters, no new shadowBlur on anything drawn every frame, at most 4 grains on each drake and 8 on the Keeper, and reuse offscreen pictures for tints and edges.
Do not change any damage, range, timing, target, health, number, creature, wave, sound or word. Do not move the Rift Anchor badge or the Rift label. Do not change the three pictures. Leave every other file alone, except docs/SESSION-LOG.md. Every older level must look as before.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-440: Keeper Throne looks."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play Keeper Throne on Easy with full locks. In the Final Wave the Keeper turns to sand twice, slowly, and nothing flashes.
3. Build a Phase Sniper: its line starts at the tip of the barrel.
4. You like how it looks. If one thing is off, tell AI Studio directly.
5. **Sync now.** Then tell Claude.

Claude tests after: diff is drawing only; s437_439.test.mts; `w7l5_play.py` at both sizes, normal and calm motion; frames of the fade and the fall checked for flicker; drawing time.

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
