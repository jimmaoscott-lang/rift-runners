# AI Studio Prompts

Claude writes each prompt. Mr. Scott copies everything inside the prompt box into Google AI Studio (the `rift-runners-studio` app), lets it build, plays the change, and syncs to GitHub after the last prompt of the batch (or right away when a prompt says "Sync now"). The next Claude chat tests it against the "Done when" list. Rules for writing prompts are in `CLAUDE.md` ("Writing AI Studio prompts").

Newest at the top.

**Waiting: one mic fix, S-446 (run now, then sync).** S-441 to S-445 are in the Studio (c9fefcf); do not run them again. S-444 and S-445 are tested ([Test 196](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)); Claude still tests S-441 to S-443. Everything through S-440 is built and tested; the finished prompts are in the [archive](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md).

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

## S-446: Peen for pen is a miss

Status: ready
Prewritten code: yes, [studio-code/S-446](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-446)
Goes with: [Test 198](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md) problem 1. By itself. **Sync now.**

Why: "seend" for send was accepted, and robot voices show the same for pen, fin and 16 more words.

PASTE INTO AI STUDIO:

```
Task S-446: Peen for pen is a miss. Do only this task.

This is prewritten code: copy studio-code/S-446 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt file lists FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/lib/speech.ts: use speech.ts.edits.txt.
Leave alone: every other file and every other speech rule. Voice fits, Spanish supports, the Sound check screen, save data and every older level must work as before.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- When a word has short e or short i before n or m and the mic clearly hears a long e (peen for pen, feen for fin), it is a miss, or one Sound check when a short e or short i is close behind. "Pin" for pen still passes, words with ng and nk keep the old rule, and with the Spanish voice fit on a short i word passes as before. (Claude, Dec 25, S-446)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-446: long e before n or m is a miss or a Sound check (studio-code/S-446)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. **Sync now.**
3. With a headset, when send, pen or fin comes up: the right word passes, and the long e ("seend") is a miss or opens a Sound check.

Claude tests after: Studio equals studio-code/S-446; `cmp.mts` on every saved answer; rebuild the mic test page.

---

## Mic fixes: long vowels that got through (Dec 25)

From Mr. Scott's own mic tests. Both are built and tested; do not run them again.

---

## S-444: Matchees for matches opens a Sound check

Status: tested (Studio c9fefcf, Test 196)
Prewritten code: yes, [studio-code/S-444](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-444)
Goes with: [Test 195](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md) problem 1. Run before S-445.

Why: Mr. Scott read matches as "matchees" and the game accepted it every time.

PASTE INTO AI STUDIO:

```
Task S-444: Matchees for matches opens a Sound check. Do only this task.

This is prewritten code: copy studio-code/S-444 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt file lists FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/lib/speech.ts: use speech.ts.edits.txt.
Leave alone: every other file and every other speech rule. Voice fits, Spanish supports, the Sound check screen, save data and every older level must work as before.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- When an -es word (matches, boxes) is read with a clear long e at the end (matchees), the word passes and the Forge asks one Sound check. With the Spanish voice fit on, it passes as before. (Mr. Scott and Claude, Dec 25, S-444)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-444: long e in an -es ending is a Sound check (studio-code/S-444)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. With a headset, when an -es word comes up: "matchees" opens a Sound check, and "matches" passes with no check.

Claude tests after: Studio equals studio-code/S-444; `mic_same.mts` on every saved answer; the answers in `tools/robot-voice-test/2026-12-25-long-vowels/`.

---

## S-445: Haind for hand is a miss

Status: tested (Studio c9fefcf, Test 196)
Prewritten code: yes, [studio-code/S-445](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-445)
Goes with: [Test 195](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md) problem 2. Last in the batch. **Sync now.**

Why: Mr. Scott read hand as "haind" and the game accepted it two times out of three.

PASTE INTO AI STUDIO:

```
Task S-445: Haind for hand is a miss. Do only this task.

This is prewritten code: copy studio-code/S-445 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt file lists FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/lib/speech.ts: use speech.ts.edits.txt.
Leave alone: every other file and every other speech rule. Voice fits, Spanish supports, the Sound check screen, save data and every older level must work as before.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- When a word has short a before n or m and the mic clearly hears a long a (haind for hand), it is a plain miss. Words with ng and nk (hang, bank) keep the old rule. (Mr. Scott and Claude, Dec 25, S-445)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-445: long a before n or m is a miss (studio-code/S-445)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. **Sync now.**
3. With a headset, when hand comes up: "haind" is a miss, and "hand" passes.

Claude tests after: Studio equals studio-code/S-445; `mic_same.mts` on every saved answer; the answers in `tools/robot-voice-test/2026-12-25-long-vowels/`.

---

## W7-L5 Keeper Throne, the World 7 boss (Build C, Dec 25)

1. **Words batch: done and tested** ([Test 192](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), Studio 1a02511). S-434 to S-436 are in the [prompt archive](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md).
2. **World batch: done and tested** ([Test 193](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), Studio 4c4a225). S-437 to S-440 are in the same archive.
3. **Build C: built and synced** (S-441 to S-443, Studio a5b1dcb), Claude tests it next. Two small picture fixes and one mic fix. No health change and no re-records: Mr. Scott marked no wrong sounds.

There are no new words, rule cards or mic rules in this level, so it needs no robot voice test and only 26 new clips.

---

## S-441: Clear the white patches in the three Keeper Throne pictures

Status: built (Studio a5b1dcb)
Prewritten code: yes, [studio-code/S-441](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-441)
Goes with: W7-L5 stage 7 (Build C), [Test 193](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md) problem 1. First in the batch. No sync.

Why: White shows beside the Keeper's left arm, inside his key ring, in the Phase Sniper's fork and by the Vault Drake's legs. The background cutter only works in from the edges, so it needs these five spots.

PASTE INTO AI STUDIO:

```
Task S-441: Clear the white patches in the three Keeper Throne pictures. Do only this task. S-440 must already be built.

This is prewritten code: copy studio-code/S-441 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt file lists FIND and REPLACE blocks; each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/game/sprites.ts: use sprites.ts.edits.txt.
Leave alone: every other file. Do not change any picture. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-441: Keeper Throne picture gaps (studio-code/S-441)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Open Keeper Throne and build a Phase Sniper: you see the stone floor through its fork, with no white.
3. Do not sync yet. Run S-442.

Claude tests after: Studio equals studio-code/S-441; `s441_holes.py` (white pixels: Keeper 1,403 before, 8 after).

---

## S-442: Keep the Keeper's name and health bar in sight

Status: built (Studio a5b1dcb)
Prewritten code: yes, [studio-code/S-442](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-442)
Goes with: W7-L5 stage 7 (Build C), [Test 193](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md) problem 2. Run after S-441. Sync after S-443.

Why: On a Chromebook with the browser bars showing, the top bar covers the Keeper's name and health for about his first 12 seconds.

PASTE INTO AI STUDIO:

```
Task S-442: Keep the Keeper's name and health bar in sight. Do only this task. S-441 must already be built.

This is prewritten code: copy studio-code/S-442 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt file lists FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/game/CanvasBattleEngine.ts: use CanvasBattleEngine.ts.edits.txt.
Leave alone: every other file. Speech checking, voice fits, Spanish supports, save data, every other creature's health bar and every older level must work as before.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Near the top of the map the Vault Keeper's name and health bar slide down so the top bar never covers them. (Claude, Dec 25, S-442)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-442: the Keeper's name bar stays in sight (studio-code/S-442)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. In the Final Wave with full locks, you can read VAULT KEEPER and see its health bar as soon as it walks in.
3. Do not sync yet. Run S-443.

Claude tests after: Studio equals studio-code/S-442; `s442_namebar.py` at all four sizes; `w7l5_play.py`; `s440_looks.py` part k.

---

## S-443: "Explainer" for explorer is a miss

Status: built (Studio a5b1dcb)
Prewritten code: yes, [studio-code/S-443](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-443)
Goes with: W7-L5 stage 8 play, [Test 194](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md) problem 2. Last in the batch. **Sync now.**

Why: Mr. Scott read explorer as "explainer" and got a check instead of a miss. The rule had no line for a long a in the place of "or".

PASTE INTO AI STUDIO:

```
Task S-443: "Explainer" for explorer is a miss. Do only this task.

This is prewritten code: copy studio-code/S-443 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt file lists FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/lib/speech.ts: use speech.ts.edits.txt.
Leave alone: every other file and every other speech rule. Voice fits, Spanish supports, the Sound check screen, save data and every older level must work as before.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- When a word has a vowel with r and the mic clearly hears a long vowel in its place (explainer for explorer), it is a plain miss. "Explore" for explorer still opens the Sound check. (Mr. Scott and Claude, Dec 25, S-443)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-443: a long vowel in place of a vowel with r is a miss (studio-code/S-443)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. **Sync now.**
3. With a headset, when explorer comes up: "explainer" is a miss, and "explorer" passes.

Claude tests after: Studio equals studio-code/S-443; `mic_same.mts` on every saved answer; the 105 answers in `tools/robot-voice-test/2026-12-25-long-words/`.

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
