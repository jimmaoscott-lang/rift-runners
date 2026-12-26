# AI Studio Prompts

Claude writes each prompt. Mr. Scott copies everything inside the prompt box into Google AI Studio (the `rift-runners-studio` app), lets it build, plays the change, and syncs to GitHub after the last prompt of the batch (or right away when a prompt says "Sync now"). The next Claude chat tests it against the "Done when" list. Rules for writing prompts are in `CLAUDE.md` ("Writing AI Studio prompts").

Newest at the top.

**Waiting: S-462, S-463 and S-464 (Dec 26), one batch, run in that order, one sync after the last.** S-447 to S-461 are built and tested (Tests 201 to 206). Everything older is tested too; the finished prompts are in the [archive](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md). The older prompts at the bottom of this page (S-185 and below) are optional or on hold.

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

## Mic and sound fixes (Dec 26, Tests 206 and 207)

Two prompts with prewritten code, **S-463** and **S-464**. Run them after S-462 (below), in number order. Sync once after S-464.

---

## S-463: Phrase reads on the mic: keep the first word, share the Forge's mic, judge quiet by the reader's voice

Status: ready
Prewritten code: yes, [studio-code/S-463](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-463) (tested on Studio 7c82bbf)
Goes with: [Test 206](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), problems 5, 9 and 10; [Test 207](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md).

Why: Mr. Scott read phrases correctly and the first word went amber every time he started speaking at the press. Twice a good read ended with "The mic could not check that one" (phrase: no-mic). With a TV on, the read never sent itself. All three would hit students.

PASTE INTO AI STUDIO:

```
Task S-463: fix three faults in phrase reads on the mic, using Claude's prewritten code. Do only this task.

Read studio-code/S-463/README.md in the jimmaoscott-lang/rift-runners repo (main branch) first.

Files to change: src/lib/speech.ts, src/lib/sealReading.ts, src/lib/phraseCard.ts, src/components/PhraseCard.tsx, BUILD.md, docs/SESSION-LOG.md.
Leave alone: everything else. Above all: scoreAzureWord and every speech rule, the word mic's listening code (listenAzureWithBackup), src/lib/noiseFloor.ts, the Rift Seal and Rift Scan screens, src/data/, src/game/, src/balance/, all words and clips, src/lib/audio.ts.

1. Apply the four edit files from studio-code/S-463/ exactly, in this order. Every FIND text appears once in its file. Keep every space. Do not retype, reorder, rename or improve anything.
   - speech.ts.edits.txt into src/lib/speech.ts (2 edits)
   - sealReading.ts.edits.txt into src/lib/sealReading.ts (8 edits)
   - phraseCard.ts.edits.txt into src/lib/phraseCard.ts (2 edits)
   - PhraseCard.tsx.edits.txt into src/components/PhraseCard.tsx (5 edits)
2. If any FIND text is not in its file, stop, change nothing more, and tell Mr. Scott which edit did not fit.
3. Do not change the look of the phrase card. Two texts change, and both are in the edit file: while the mic opens the button says "WAIT..." and the feedback line says "Wait. The mic is opening."
4. In BUILD.md, in the speech section, add this line:
- Phrase reads (S-463): a phrase card borrows the Forge's mic (speech.lendMic) and never opens its own; the card opens the mic when it shows (speech.prepareMic); nothing said after the press is thrown away; the read sends itself after 4 seconds of sound softer than 0.3 of the reader's own loudness; only a mic that never opened ends a read as "no-mic". Do not change these without Claude.
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-463: phrase reads keep the first word, share the Forge's mic, and judge quiet by the reader's voice (Claude's prewritten code)".

Must keep working: single words on the mic exactly as before (SAY IT, the Sound check, voice fits, the Spanish voice fit); the Rift Seal and the Rift Scan read aloud; Tap only mode never opens the mic; the phrase card by tap (three choices and Forge); amber words and tapping a word to hear it; phrase pay; the keys 1, 2, 3, F, M and H; save data.
```

Done when (Mr. Scott checks, with a headset, on Rift Edge):
1. Lint and build pass, and AI Studio reports that all 17 edits fit.
2. On a phrase card, press SAY IT and start reading at once. The first word does not go amber on a correct read.
3. Read three phrases in a row with a word card between them. None ends with "The mic could not check that one".
4. Read a phrase and stop. About 4 seconds later it checks itself with no tap.
5. A single word on the mic works as before.

Claude tests after: the four files against studio-code (byte for byte); `tools/studio-tests/s463_464/s463_mic.test.mts` 9 of 9 and `s463_quiet.test.mts`; the robot voice run `s463_first_word.mts` on one voice; the phrase card in headless Chrome at both sizes; the Rift Seal read aloud in headless Chrome.

---

## S-464: No silent words: try a failed sound download again, and fetch a scout report's sounds when it opens

Status: ready
Prewritten code: yes, [studio-code/S-464](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-464) (tested on Studio 7c82bbf)
Goes with: [Test 206](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), problem 8; [Test 207](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md). Run after S-462.

Why: on a slow connection Hear dropped "faster" and "last" from a scout report, and the first tap on "Jets" was silent. A word whose sound fails to download was skipped with no second try. Every word a student must read can be heard; a weak school connection must not break that.

PASTE INTO AI STUDIO:

```
Task S-464: make word sounds survive a failed download, using Claude's prewritten code. Do only this task.

Read studio-code/S-464/README.md in the jimmaoscott-lang/rift-runners repo (main branch) first.

Files to change: src/lib/audio.ts, src/components/ScoutReportCard.tsx, BUILD.md, docs/SESSION-LOG.md.
Leave alone: everything else. Above all: every sound file and manifest under public/assets/audio/, the look of the scout report card (S-462's hint line and Hear buttons stay as they are), src/lib/speech.ts, src/data/, src/game/, src/balance/.

1. Apply the two edit files from studio-code/S-464/ exactly. Every FIND text appears once in its file. Keep every space. Do not retype, reorder, rename or improve anything.
   - audio.ts.edits.txt into src/lib/audio.ts (5 edits)
   - ScoutReportCard.tsx.edits.txt into src/components/ScoutReportCard.tsx (1 edit)
2. If any FIND text is not in its file, stop, change nothing more, and tell Mr. Scott which edit did not fit.
3. Add no sound, change no sound, and change nothing a student sees.
4. In BUILD.md, in section 5 (Audio), add this line:
- Word sounds (S-464): a clip download that fails is tried twice more (fetchRangeRetry, 0.3 and 0.9 seconds); if all three fail, the browser's voice says the word; a scout report fetches its clips when the card opens (sound.preloadWords). A word is never skipped in silence.
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-464: word sounds retry a failed download, a backup voice, and scout report clips fetched when the card opens (Claude's prewritten code)".

Must keep working: tapping any word plays its recorded clip; Hear and Stop on the report and on the question; Slow blend and tile sounds; rule card sounds; Spanish word clips; the voice volume setting (at 0 nothing plays); save data.
```

Done when (Mr. Scott checks):
1. Lint and build pass, and AI Studio reports that all 6 edits fit.
2. On a scout report, press Hear. Every word is read, none skipped.
3. Tap three words. Each plays on the first tap.
4. Sync now is not needed for this prompt alone: sync once here, after S-462, S-463 and S-464.

Claude tests after: the two files against studio-code; `tools/studio-tests/s463_464/s464_hear.py` with one download in four failing, every other one failing, and all failing (38 of 38 words heard each time); a tap on a word on a fresh page; no console errors.

---

## Scout report: hearing help on the question (Dec 26, Test 206)

One small prompt, **S-462**. Run it first, before S-463 and S-464 above. One sync after S-464.

---

## S-462: Scout report: a hear hint that shows, and a Hear button on the question

Status: ready
Prewritten code: no (look and one small button; it reuses the card's own sound code)
Goes with: [Test 206](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), problem 3. Mr. Scott's play, Dec 26.

Why: On the scout report question, a student can tap a word to hear it, but nothing on the screen says so and there is no Hear button. Every word a student must read can be heard; the screen should say how.

PASTE INTO AI STUDIO:

```
Task S-462: in the scout report card, make the hearing help plain. Do only this task.

Files to change: src/components/ScoutReportCard.tsx, BUILD.md, docs/SESSION-LOG.md.
Leave alone: handleTapWord, handleHearAll and src/lib/audio.ts (the sound code works; use it, do not change it), the report text, the questions and answers (src/data/scoutReports.ts), what a right or wrong pick pays, the bonus card, src/game/, src/balance/, all words, clips and speech code.

1. The report step. The line "Tap any word to hear it." (and its Spanish line "Toca cualquier palabra para oírla.") is small and easy to miss. Show it at 14 px or larger, bold, with the small speaker icon the card already uses (Volume2) in front of it. Same words.
2. The question step. Under the question (data-testid "scout-report-question"), add the same line with the same icon: "Tap any word to hear it." and, when Spanish captions are on, "Toca cualquier palabra para oírla."
3. The question step. Add a Hear button beside or above the question, the same look as the report step's Hear button, with aria-label "Hear the question". A press reads the question's words in order, the same way handleHearAll reads the report (one word after another through sound.speakWord, with the word being read lit up). A second press stops it. A tap on a word, a pick, or leaving the card stops it. It does not read the three choices: each choice keeps its own speaker button.
4. No timer, no auto-play: nothing is read until the student presses.
5. Everything must still fit with no scrolling of the page at 1366 x 768, 1093 x 614, 1366 x 650 and 1093 x 500, on the look-back question too (the compact layout). If space is short at 1093 x 500, the hint line may sit on the same row as the Hear button.
6. In BUILD.md, under "Mr. Scott's decisions", add this line:
- The scout report question has its own Hear button and the line "Tap any word to hear it." under it; the same line on the report is bold with a speaker icon. (Mr. Scott, Dec 26, S-462)
7. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-462: scout report hearing help (hint and a Hear button on the question)".

Must keep working: tapping any word in the report or the question plays it; the report's Hear and Stop; the speaker button beside each choice; picking an answer and its pay; the bonus card; Spanish captions; Reduced Motion; save data.
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. On a scout report, the line "Tap any word to hear it." is easy to see.
3. On the question, there is a Hear button. Press it: the question is read. Press again: it stops.
4. Each of the three choices still has its own speaker button.

Claude tests after: the hint and the button at the four screen sizes, on a plain question and a look-back question; Hear reads only the question's words; a pick stops it; no console errors.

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
