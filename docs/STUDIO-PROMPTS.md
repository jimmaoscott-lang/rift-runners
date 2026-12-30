# AI Studio Prompts

Claude writes each prompt. Mr. Scott copies everything inside the prompt box into Google AI Studio (the `rift-runners-studio` app), lets it build, plays the change, and syncs to GitHub after the last prompt of the batch (or right away when a prompt says "Sync now"). The next Claude chat tests it against the "Done when" list. Rules for writing prompts are in `CLAUDE.md` ("Writing AI Studio prompts").

Newest at the top.

**Ready:** S-554, then S-555, then sync once (Dec 29). Then S-556 by itself, with its own sync. S-535 to S-537 are cancelled; never run them.

S-478 to S-508, S-510, S-511, S-515 to S-529, S-531 to S-534, S-538 to S-541 and S-550 to S-553 are built and tested (S-487, S-509, S-512 to S-514, S-530 and S-535 to S-537 are cancelled). Do not run them again.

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

# Ready: the end scan in World 8

Mr. Scott's decision (Dec 29): the end scan is the same test as the World 1 scan, in the same three parts, one after each of World 8 Levels 1, 2 and 3, so it is finished before the final boss ([plan](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/RIFT-SCAN.md)). Run S-554, then S-555, then sync once.

## S-554: The end scan, in three parts

Status: ready
Prewritten code: yes, [studio-code/S-554](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-554)
Goes with: finish list F2. First in the batch. No sync.

Why: Today only a teacher can start a second scan, and it runs in one long sitting. The part lines also need to say what a student earns (Mr. Scott's note, Dec 27).

PASTE INTO AI STUDIO:

```
Task S-554: the end scan in three parts. Do only this task.

This is prewritten code: copy studio-code/S-554 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. Do not retype, reorder or change anything.
- src/lib/riftScan.ts: replace the whole file with studio-code/S-554/riftScan.ts.
- src/components/RiftScanScreen.tsx: use RiftScanScreen.tsx.edits.txt. It has one FIND and REPLACE block. If the FIND is not in the file, stop and tell Mr. Scott.
Do not copy s554.test.mts.
Leave alone: every other file, every level, word list, tap choice, sound file and number. The scan's words, stories, questions and stop rules do not change.

The three part lines have new text and no recorded clip yet, so the computer voice says them for now. S-555 records them. Record nothing in this task.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Rift Scan (Mr. Scott, Dec 29, S-554; replaces the older Rift Scan lines where they differ): two scans, the same test, 48 words and three stories. The first scan comes in three parts after the first wins on W1-L1, W1-L2 and W1-L3. The end scan comes in the same three parts after the first wins on W8-L1, W8-L2 and W8-L3, so it is finished before the final boss. 10 cogs for each finished part, the same for any answers. No other re-scans. A teacher can start the whole test in one sitting at any time. Everything lives in src/lib/riftScan.ts; change it only through Claude.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-554: the end scan in three parts after W8-L1 to W8-L3 (studio-code/S-554)."

Must keep working: the first scan in World 1, every level, the Rune Forge, speech checking, voice fits, Spanish supports, Rift Seals, the skin shop, teacher settings, save data and the teacher report.
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Do not sync yet. Run S-555.

Claude tests after: `apply_edits_check.py`, riftScan.ts byte for byte, `s554.test.mts`, `tools/studio-tests/s554.py` at 1366 x 768 and 1093 x 614, no other file moved.

---

## S-555: Record the three part lines

Status: ready
Prewritten code: no (audio only)
Goes with: finish list F2. Last in the batch. **Sync now.** Uses voice credits: 3 clips.

Why: The part lines now say what a student earns, so they need new recordings.

PASTE INTO AI STUDIO:

```
Task S-555: record 3 lines for the ui pack. Audio only: change no code. Do only this task. S-554 must already be built.

Files to change: public/assets/audio/ui/sprite.mp3, public/assets/audio/ui/manifest.json, docs/SESSION-LOG.md.
Leave alone: everything in src/ and scripts/, every word pack, every other clip, the "es" Spanish audio.

First look in public/assets/audio/ui/manifest.json. A key below that is already there is done: skip it.

Voice Leda, American English, normal speed, clear and friendly, with a short pause after each sentence. Record with the process in docs/VOICE-RECORDING.md. Add the clips at the end of the ui pack. The clip id comes first; give the voice only the text after it.
   scan.part1of3: Gear check, part 1 of 3. A few words and one short story. There is no timer. Each part you finish earns 10 cogs. Cogs buy skins for your towers.
   scan.part2of3: Gear check, part 2 of 3. A few words and one short story. There is no timer. Finish it to earn 10 cogs for skins.
   scan.part3of3: Gear check, part 3 of 3. A few words and one short story. There is no timer. Finish it to earn 10 cogs for skins.
Leave the older clips scan.part1, scan.part2 and scan.part3 where they are.

The blind check must hear every word, in order, with nothing added. At most 5 tries a line. If a line still fails, leave it out and name it in your reply.

Then run npm run check:audio. ui/manifest.json must show 218 "en" clips (215 before), and no older clip may move. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-555: three Rift Scan part lines (ui)" with the size of ui/sprite.mp3 in bytes.

Must keep working: every spoken line, word, sound tile and rule card.
```

Done when (Mr. Scott checks):
1. Lint and build pass; AI Studio says the ui pack has 218 clips.
2. **Sync now**, then tell Claude.

Claude tests after: `clip_scan.py --hear` on the three clips, no older clip changed, `s554.py` with CLIPS.

---

# Ready: the World 8 boss victory video

## S-556: The World 8 boss victory video

Status: ready
Prewritten code: yes, [studio-code/S-556](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-556) (the finished video and one line)
Goes with: Mr. Scott's three clips (Dec 29), the last scene of the game. Run by itself in a NEW AI Studio chat. **Sync now**, in its own sync (the S-555 sound file is 14.3 MB by itself, so the two must not share a sync).

Before you paste:
1. Download the finished video: https://github.com/jimmaoscott-lang/rift-runners/raw/main/studio-code/S-556/w8-boss-victory.mp4 (it saves to your Downloads, 8.9 MB).
2. In AI Studio, start a new chat with the + button.
3. Attach the file to your message, then paste the prompt below with it.

PASTE INTO AI STUDIO:

```
Task S-556: add the World 8 boss victory video. Do only this task.

I attached w8-boss-victory.mp4. It is finished. Do not edit, trim, re-encode, compress or stitch it. Do not open it to work on it. Save it exactly as it is at public/assets/video/w8-boss-victory.mp4. It must be 8,873,119 bytes. If you cannot save it unchanged, stop and tell Mr. Scott.

Add one line to src/App.tsx, in BOSS_VICTORY_VIDEOS, right after the 'w7-l5' line, copied exactly:
    'w8-l5': '/assets/video/w8-boss-victory.mp4',
Leave alone: every other file, every other video, every picture and sound. Change no number.

Add this line to the "Mr. Scott's decisions" section of BUILD.md, copied exactly:
- World 8 boss win video (Mr. Scott, Dec 29, S-556): Heart of the Rift now has its own video, 44 seconds, the last scene of the game. The Rift Warden is in it on purpose. Never edit or compress it.

Must keep working: every level, the other seven boss videos and their Skip button, speech checking, voice fits, Spanish supports and save data.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-556: World 8 boss victory video added (studio-code/S-556)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Win Heart of the Rift (any difficulty): the video plays after the Level Report, with sound, and Skip works.
3. Sync now.

CLAUDE TESTS AFTER:
The Studio file equals studio-code/S-556/w8-boss-victory.mp4 byte for byte; App.tsx has the one line; LEVELS=7-5,8-5 `tools/studio-tests/boss_video.py` 14 of 14 at both sizes; LEVELS=8-5 `boss_video_end.py` 3 of 3.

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
