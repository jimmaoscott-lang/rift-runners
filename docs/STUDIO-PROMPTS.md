# AI Studio Prompts

Claude writes each prompt. Mr. Scott copies everything inside the prompt box into Google AI Studio (the `rift-runners-studio` app), lets it build, plays the change, and syncs to GitHub after the last prompt of the batch (or right away when a prompt says "Sync now"). The next Claude chat tests it against the "Done when" list. Rules for writing prompts are in `CLAUDE.md` ("Writing AI Studio prompts").

Newest at the top.

**Waiting: Rift Edge (World 8 Level 1), S-456 and S-452 to S-455.** S-447 to S-451 are built and tested (Test 201). Everything older is tested too; the finished prompts are in the [archive](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md). The older prompts at the bottom of this page (S-185 and below) are optional or on hold.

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

## W8-L1 Rift Edge: the Words batch and the World batch (stage 2, Dec 25)

The first World 8 level. Run one prompt at a time, in this order. The code was tested on Studio 02faa1d. The three pictures are already in the Studio.

**Words batch:** S-447 to S-451 are done.

**Clip fix**
1. **S-456** (dispute again, and the four clips left out). **Sync now.**

**World batch** (can start as soon as S-449 is built; it does not wait for the clips)
1. **S-452** (Photon Cannon, Rift Wraith, Void Hulk). No sync.
2. **S-453** (map, waves and health). No sync.
3. **S-454** (scout reports). **Sync now.**
4. **S-455** (how the light, the wraith and the hulk look). **Sync now.**

Then tell Claude for the test. Build C (fixes) is written after that.

---

## S-456: Five Rift Edge clips: dispute again, and the four left out

Status: ready
Prewritten code: no (audio only)
Goes with: Test 201, problems 1 and 2. Run it any time, before or after the World batch. **Sync now.** Uses voice credits.

Why: The clip for "dispute" is six seconds of the voice talking about its instructions. Four clips failed the check in S-450 and S-451, partly because Claude's check was too strict. It is easier here.

PASTE INTO AI STUDIO:

```
Task S-456: five Rift Edge clips in words2. Audio only: change no code. Do only this task.

Files to change: public/assets/audio/words2/sprite.mp3, public/assets/audio/words2/manifest.json, BUILD.md (one line), docs/SESSION-LOG.md.
Leave alone: everything in src/ and scripts/, every other clip, public/assets/audio/words/ (closed, S-337), the "es" Spanish audio, UI sounds and rule clips.

Voice Leda, American English, one word, normal speed, no pause in the middle. Skip Step 1 of docs/VOICE-RECORDING.md and go straight to Step 2 (gemini-4-live, Leda, coaching in systemInstruction). Give the voice ONLY the "Say this" text.
| Key name | Now | Say this | Must sound like | Also fine | Must NOT sound like |
| dispute | in words2, bad | dispute | dih-SPYOOT, loud at the end /dɪˈspjut/ | | any other words |
| insult | missing | insult | in-SULT /ɪnˈsʌlt/ | IN-sult, loud at the start | consult |
| tents | missing | tents | TENT with an s at the end /tɛnts/ | heard as "tense" | tent, tints |
| transblap | missing | trans-BLAP | TRANSS, then BLAP: rhymes with "clap" /tɹænsˈblæp/ | a z sound: tranz-BLAP | blap alone, interblap |
| syl:ma | missing | muh | the start of "mother", stopped before the th: "muh", short /mə/ | /mʌ/ | "mah" as in "mama", "may" |

1. The current dispute clip is 6.37 seconds long. In it the voice says it cannot fulfill the request. Record the word again and point the dispute entry at the new take. The old take stays in the file, unused.
2. Up to 5 tries per key. If a key still fails, leave it out, finish the rest and name it in your reply.
3. Length check, before packing: a one-word clip must be shorter than 2.2 seconds after cleaning. Throw away a longer take, or a take with any extra words, even when the blind check hears the right word in it.
4. Clean them the same way as the other word clips: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, peak at -3 dB. Same settings as the rest of words2 (24,000 Hz, mono, 64 kbps constant bit rate). Append them to the end of public/assets/audio/words2/sprite.mp3. Do not move any other clip.
5. Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Before packing, check the length of each new clip. A one-word clip of 2.2 seconds or more, or a phrase clip of 4 seconds or more, has extra talking in it: record it again. (Claude, Dec 25, S-456)
6. Run npm run check:audio. words/ must still be closed at 33162477 bytes. words2/sprite.mp3 must show 1261 "en" clips (1257 before). None of the five keys may appear on a FAIL line.
7. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-456: dispute recorded again; insult, tents, transblap and syl:ma recorded (words2)" with the check:audio summary and the length in seconds and number of tries for each key.

Must keep working: tapping any word, choice, sound tile and rune; slow blend; rule cards; speech checking; Spanish clips; save data.
```

Done when (Mr. Scott checks):
1. Lint and build pass; AI Studio says words2 has 1261 clips and gives a length under 2.2 seconds for each of the five.
2. **Sync now.** Then find "dispute" on the [listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html): you hear one word.

Claude tests after: `clip_scan.py --hear` against 833e47f; exactly these five entries changed; `s447_449.test.mts` with CLIPS=1 passes 13 of 13.

---

## S-452: Photon Cannon, Rift Wraith and Void Hulk

Status: ready
Prewritten code: yes, [studio-code/S-452](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-452)
Goes with: W8-L1 stage 5 (Build B, World). First in the batch. S-449 must be built. No sync.

Why: The new tower and the two new creatures, the same in the game and in the Balance Lab.

PASTE INTO AI STUDIO:

```
Task S-452: Photon Cannon, Rift Wraith and Void Hulk. Do only this task. S-449 must already be built.

This is prewritten code: copy studio-code/S-452 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/components/BattleHUD.tsx, src/game/CanvasBattleEngine.ts, src/data/ellSpanish.ts, src/data/intel.ts, src/data/level1.ts, src/balance/planned/plannedLevels.ts, src/game/sprites.ts, src/balance/testPlans.ts: use the .edits.txt file with the same name.
Do not copy S-452.patch.
The three pictures are already in src/assets/images and the code points at them. Do not change them.
Leave alone: every other file. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- The Photon Cannon sends one slow, wide blast of light, on the ground and in the air. No coat, shell or sand takes anything off it. No limit on how many. Both of its specialties, Photon Burst and Photon Lance, are open from the start. (Mr. Scott and Claude, Dec 25, S-452)
- The Rift Wraith follows the Sand Wraith rule: only light, true damage and Meteor hurt it until an Ion Beam hit makes it solid. Health 420. (Claude, Dec 25, S-452)
- The Void Hulk has 1,500 health, walks very slowly and wears thick plates. A slow does half as much to it. (Claude, Dec 25, S-452)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-452: Photon Cannon, Rift Wraith and Void Hulk (studio-code/S-452)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play any older level for one wave: it works as before.
3. Do not sync yet. Run S-453.

Claude tests after: Studio equals studio-code/S-452; s452_454.test.mts after S-454; saved plans of the older levels 0 moved.

---

## S-453: Rift Edge map, waves and health

Status: ready
Prewritten code: yes, [studio-code/S-453](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-453)
Goes with: W8-L1 stage 5 (Build B, World). Run after S-452. No sync.

Why: The traced map, its tower ground, seven waves, and the health the smart plans set.

PASTE INTO AI STUDIO:

```
Task S-453: Rift Edge map, waves and health. Do only this task. S-452 must already be built.

This is prewritten code: copy studio-code/S-453 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/buildGround.ts, src/game/CanvasBattleEngine.ts, src/data/level1.ts, src/game/sprites.ts: use the .edits.txt file with the same name.
Do not copy S-453.patch.
Leave alone: every other file. The Rift Edge painting is already in src/assets/images; do not change it. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Rift Edge has two rifts and two roads that run side by side with a glowing crack between them. They meet only at the camp. No tower stands on the crack or over the open rift. (Mr. Scott and Claude, Dec 25, S-453)
- Rift Edge health: Easy 0.12 with half the creatures, Normal 0.30, Hard 0.36, Expert 0.38 with 10% more creatures; 820 start crystals. The Chrono Tower does two fifths of its harm here. (Claude, Dec 25, smart plans on the traced map, S-453)
- World 8 opens Arc Spear, Gamma Burst, Ion Storm and Ghost Round. Nothing is locked on Rift Edge. (Mr. Scott's reward rule, Dec 9; S-453)
- On Rift Edge the Rift label sits to the right of the first road, and the Rift Anchor badge up and to the left of the lamp. (Claude, Dec 25, S-453)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-453: Rift Edge map, waves and health (studio-code/S-453)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Open Rift Edge: your own map, two purple rifts, and two pale roads with a violet crack between them.
3. The label "The Rift" is to the right of the first road. "Rift Anchor 20/20" is up and to the left of the lamp.
4. Try to place a tower on the crack: the game says no.
5. Do not sync yet. Run S-454.

Claude tests after: Studio equals studio-code/S-453; `built_vs_draft.mts` 0 different; `w8l1_world_play.py` parts a and b; both labels at 1366 x 650 and 1093 x 500.

---

## S-454: Rift Edge scout reports

Status: ready
Prewritten code: yes, [studio-code/S-454](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-454)
Goes with: W8-L1 stage 5 (Build B, World). Run after S-453. **Sync now.**

Why: A scout report before Waves 2 to 7. In World 8 each question asks the student to work something out from the clues.

PASTE INTO AI STUDIO:

```
Task S-454: Rift Edge scout reports. Do only this task. S-453 must already be built.

This is prewritten code: copy studio-code/S-454 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/scoutReports.ts: use the .edits.txt file with the same name.
Do not copy S-454.patch or s452_454.test.mts.
Leave alone: every other file. Every older level's scout reports must stay as they are. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- World 8 scout reports ask inference questions: each report leaves one thing unsaid, and the student works it out from the clues. (Claude, Dec 25, S-454)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-454: Rift Edge scout reports (studio-code/S-454)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play Rift Edge to Wave 2: a scout report opens and asks "The ground shakes with each step. What can you tell about the hulk? It is ...".
3. **Sync now.** Then run S-455.

Claude tests after: Studio equals studio-code/S-454; s452_454.test.mts 7 of 7; `w8l1_world_play.py` 40 of 40 at both sizes.

---

## S-455: Rift Edge looks

Status: ready
Prewritten code: no (look only)
Goes with: W8-L1 stage 5. Run after S-454 is synced. **Sync now.**

Why: Claude's code draws a plain ball of light, a plain ring, and simple walks. The look is AI Studio's job.

PASTE INTO AI STUDIO:

```
Task S-455: Rift Edge looks. Do only this task. S-454 must already be built and synced.

All drawing is in src/game/CanvasBattleEngine.ts. The places to restyle are marked "S-452 look".
1. The Photon Cannon's shot. A slow, round ball of pale gold light with a soft edge and a short soft tail. Move the start point so the ball leaves the mouth of the cannon in the picture, facing left and facing right. Photon Burst (specialty A): a bigger ball. Photon Lance (specialty B): a smaller, brighter ball.
2. The Photon Cannon's blast. One soft gold ring that opens to the exact edge of the blast and fades in half a second, with a light gold wash inside it. The size of the ring must stay the size of the blast, because it shows students what was hit. No white flash, no shaking screen.
3. The Rift Wraith. It drifts just above the ground with a slow sway and leans into its walk. Up to 4 violet wisps trail behind it and fade in 0.6 seconds. It must stay easy to see on the grey rock and on the pale road. When an Ion Beam makes it solid it gets the same steady violet-white edge as the Sand Wraith (solidVis).
4. The Void Hulk. A slow, heavy, four-legged walk: each step presses down, with a small puff of stone dust at the foot. It should look like the heaviest creature in the game. No shaking screen. Keep it at its present size or a little larger, never so large that it covers its own health bar.
5. How they fall. The Rift Wraith breaks up into violet mist. The Void Hulk settles and crumbles over about 0.6 seconds. Both soft, no bright flash.
No flashing: nothing may blink, flash the screen, or brighten and fade over and over. Follow the calm motion setting (this.isCalmMotion()): no wisps, no dust, no sway and no tail, and the blast is one thin ring that does not move. Keep it light enough for a school Chromebook: no new blur filters, no new shadowBlur on anything drawn every frame, and reuse offscreen pictures for tints and edges.
Do not change any damage, range, timing, target, health, number, creature, wave, sound or word. Do not move the Rift Anchor badge or the Rift label. Do not change the three pictures. Leave every other file alone, except docs/SESSION-LOG.md. Every older level must look as before.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-455: Rift Edge looks."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Build a Photon Cannon on Rift Edge: the ball of light leaves the mouth of the cannon, the ring opens softly, and nothing flashes.
3. The hulk looks heavy and the wraith is easy to see on both roads.
4. You like how it looks. If one thing is off, tell AI Studio directly.
5. **Sync now.** Then tell Claude for the test.

Claude tests after: no number, target or timing changed (diff); flash measure on the blast and both falls; calm motion; drawing cost; the ring equals the blast; both labels where S-453 put them.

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
