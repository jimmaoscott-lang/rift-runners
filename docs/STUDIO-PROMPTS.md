# AI Studio Prompts

Claude writes each prompt. Mr. Scott copies everything inside the prompt box into Google AI Studio (the `rift-runners-studio` app), lets it build, plays the change, and syncs to GitHub after the last prompt of the batch (or right away when a prompt says "Sync now"). The next Claude chat tests it against the "Done when" list. Rules for writing prompts are in `CLAUDE.md` ("Writing AI Studio prompts").

Newest at the top.

**Ready, in this order:** S-521, S-520, then sync. If S-520 is already in, run S-521 and sync. No voice time is used. S-509 is ON HOLD.

S-478 to S-508, S-510, S-511 and S-515 to S-519 are built and tested (S-487 and S-512 to S-514 are cancelled, S-509 is on hold). Do not run them again.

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

# Batch C, Fixes and balance: Blackout Hollow

S-518 and S-519 are in and pass ([Test 240](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)). S-521 is ready: "Read it again" before the second and third read of a passage. S-520 is ready: the one clip Mr. Scott marked Wrong. S-509 waits for his play on Hard.

## S-521: A passage says "Read it again" before reads 2 and 3

Status: ready
Prewritten code: yes, [studio-code/S-521](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-521)
Goes with: W8-L4 stage 7 (Build C), [Test 241](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md). See the [picture](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/S-521-read-again.png).

Why: Mr. Scott twice clicked past the second or third read by accident. The same text came back with only tiny print to say it was a new read, and the big button sat where the word buttons had been.

PASTE INTO AI STUDIO:

```
Task S-521: a passage says "Read it again" before its second and third read. Do only this task. S-501 must already be built.

This is prewritten code: copy studio-code/S-521 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. Each .edits.txt file lists FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/components/PassageCard.tsx: use the .edits.txt file with the same name (21 edits).
- src/components/RuneForgePanel.tsx: use the .edits.txt file with the same name (2 edits).
Do not copy S-521.patch.
Leave alone: every other file. Record nothing. Pay, scoring, the mic, the tap questions, the passages, saved records and the number of words between reads must not change. Speech checking, voice fits, Spanish supports and save data must work as before.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- The second and third read of a passage open on a gold "Read it again" card with the passage put away. The student taps "Start read 2" or "Start read 3" to begin. When a new part of the passage card shows, its big button waits 0.9 seconds, so a leftover tap does nothing. (Mr. Scott and Claude, Dec 28, S-521)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-521: Read it again before the second and third read of a passage (studio-code/S-521)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. In Blackout Hollow, when a passage comes back, a gold card says "Read it again" and the passage is hidden until you tap "Start read 2".
3. The button then says "READ IT ALOUD AGAIN" (or "I read it again" in Tap only mode).
4. Do not sync yet. Run S-520. If S-520 is already in, sync now.

Claude tests after: Studio equals studio-code/S-521; `words_all.sh` all parts at 1366 x 768 and 1093 x 614.

---

## S-520: "photocopies" with its first sound back

Status: ready
Prewritten code: no (audio only; a sample to hear is in [studio-code/S-520](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-520))
Goes with: W8-L4 stage 7 (Build C), [Test 240](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md) problem 1. **Sync now.** Uses no voice credits.

Why: Mr. Scott marked "photocopies" Wrong. The clip lost its f, the very sound that ph teaches. The game's "photocopy" has a clean f, so the new clip takes "photo" from there and keeps its own "copies".

PASTE INTO AI STUDIO:

```
Task S-520: replace one clip, photocopies, in words2. Audio only: change no code. Record nothing and call no voice model. Do only this task.

Files to change: public/assets/audio/words2/sprite.mp3, public/assets/audio/words2/manifest.json, docs/SESSION-LOG.md.
Leave alone: everything in src/ and scripts/, public/assets/audio/words/ (closed, S-337), every other clip (photocopy too), the "es" Spanish audio, UI sounds and rule clips.

1. Run this exact command from the project root:
ffmpeg -y -i public/assets/audio/words2/sprite.mp3 -filter_complex "[0]asplit[x][y];[x]atrim=start=1770.8383:end=1771.2833,asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.01,afade=t=out:st=0.437:d=0.008[a];[y]atrim=start=2357.7112:end=2358.5130,asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.006[b];[a][b]concat=n=2:v=0:a=1,apad=pad_dur=0.12" -ar 24000 -ac 1 -c:a pcm_s16le /tmp/photocopies.wav
The result is 1.37 seconds long. Do not trim it, clean it or change its loudness. Its key is photocopies.
2. Append it to the end of public/assets/audio/words2/sprite.mp3 by Step 5 of docs/VOICE-RECORDING.md, and point the "photocopies" entry in "en" at it by Step 6. The first sound is a soft f: the entry must start before the f, about 0.18 seconds before the first vowel. The old take stays in the file, unused. Do not move any other clip.
3. Run npm run check:audio. words/ must still be closed at 33162477 bytes. words2/sprite.mp3 must still show 1705 "en" clips. The new photocopies entry is about 1.25 seconds long. photocopies may not appear on a FAIL line.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-520: photocopies has its first sound back, made from photocopy and photocopies (words2)" with the check:audio summary.

Must keep working: tapping any word, choice, sound tile and rune; slow blend; rule cards; speech checking; Spanish clips; save data.
```

Done when (Mr. Scott checks):
1. Lint and build pass; AI Studio says words2 still has 1705 clips.
2. **Sync now.** Then on the [listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html), tick Changed only. Two sounds show: photocopies (it starts with a clear f) and syl:thy (it says "thee" with the th of thin).

Claude tests after: `clip_scan.py` against 7ab8eef (0 new clips, only photocopies changed); the speech checker on it (f 90 or better).

---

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
