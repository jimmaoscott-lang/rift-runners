# AI Studio Prompts

Claude writes each prompt. Mr. Scott copies everything inside the prompt box into Google AI Studio (the `rift-runners-studio` app), lets it build, plays the change, and syncs to GitHub after the last prompt of the batch (or right away when a prompt says "Sync now"). The next Claude chat tests it against the "Done when" list. Rules for writing prompts are in `CLAUDE.md` ("Writing AI Studio prompts").

Newest at the top.

**Waiting: S-459, S-460 and S-461 (Dec 26).** S-447 to S-458 are built and tested (Tests 201 to 205). Everything older is tested too; the finished prompts are in the [archive](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md). The older prompts at the bottom of this page (S-185 and below) are optional or on hold.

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

## Rift Edge Hard, the Lab's Mega Forge pay, and the Loadout in groups (Dec 26, Test 205)

Three small prompts, in order: **S-459**, **S-460**, **S-461**. One sync after S-461. None adds art or audio. Before S-459, Mr. Scott can try its number on his dials: Hard, Creature health 111%, then back to 100% once S-459 is in.

---

## S-459: Rift Edge Hard health 0.36 to 0.40

Status: ready
Prewritten code: no (one number)
Goes with: [Test 205](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), problem 3. Mr. Scott won Hard with a full Anchor.

Why: Hard on Rift Edge gives a good build no trouble. At 0.40 a good build still wins about 39 times in 40, with less to spare.

PASTE INTO AI STUDIO:

```
Task S-459: on Rift Edge (w8-l1) only, Hard health goes from 0.36 to 0.40. One number. Do only this task.

Files to change: src/data/level1.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: every other level, every other number on Rift Edge (Easy 0.12, Normal 0.3, Expert 0.38, countScale, startCrystals 820, trapPower, waves), src/balance/, src/game/, all words, clips and speech code.

1. In src/data/level1.ts, in the level with id 'w8-l1', find this exact line (it appears once in the file):
  balance: { easy: 0.12, normal: 0.3, hard: 0.36, expert: 0.38 },
Replace it with:
  balance: { easy: 0.12, normal: 0.3, hard: 0.4, expert: 0.38 },
Two other levels have a Hard of 0.36 (w7-l1 and w7-l5). Do not touch them.
2. In the comment above that line, after "Do not change without Claude." add: " S-459 (Dec 26): Hard 0.40, was 0.36 (Mr. Scott won Hard with a full Anchor; Test 205)."
3. In BUILD.md, under "Mr. Scott's decisions", replace the line that starts "- Rift Edge health:" with:
- Rift Edge health: Easy 0.12 with half the creatures, Normal 0.30, Hard 0.40, Expert 0.38 with 10% more creatures; 820 start crystals. The Chrono Tower does two fifths of its harm here. Hard was 0.36 until Mr. Scott won it with a full Anchor. (Claude, Dec 26, S-459; replaces S-453)
4. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-459: Rift Edge Hard health 0.40 (was 0.36)".

Must keep working: Easy, Normal and Expert on Rift Edge exactly as now; every other level; speech checking, voice fits, Spanish supports, save data.
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. AI Studio says one number changed in one level.

Claude tests after: the diff is that one line, the comment and the BUILD.md line; `headroom.mts w8-l1 hard` reads the level's own health as 0.4.

---

## S-460: The Lab pays a Mega Forge what the game pays

Status: ready
Prewritten code: yes, [studio-code/S-460](https://github.com/jimmaoscott-lang/rift-runners/blob/main/studio-code/S-460/README.md)
Goes with: [Test 205](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), problem 1. Run after S-459.

Why: The game gives 115 crystals for a Mega Forge in every world. The Balance Lab gave its reader more in Worlds 4 to 8 (231 in World 8), so the Lab thought Expert was easier than it is. This changes the Lab only. Nothing a student sees or earns changes.

PASTE INTO AI STUDIO:

```
Task S-460: the Balance Lab pays the flat Mega Forge bonus, as the game does. Lab only. Do only this task.

Prewritten code is in the repo jimmaoscott-lang/rift-runners, folder studio-code/S-460/. Read its README.md first. Copy the code exactly: do not retype, reorder, rename or improve it.

Files to change: src/balance/sim.ts, src/balance/labTypes.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: src/components/RuneForgePanel.tsx and every other file a student's game uses (the game's pay is already right), src/data/, src/game/, src/balance/bot.ts, all words, clips and speech code.

1. Apply studio-code/S-460/sim.ts.edits.txt to src/balance/sim.ts (3 edits, in order). Each FIND text appears exactly once. If one is missing, stop and tell Mr. Scott.
2. Apply studio-code/S-460/labTypes.ts.edits.txt to src/balance/labTypes.ts (1 edit). The robot version becomes 'v3.3 (S-460, Dec 26 2026)'.
3. In BUILD.md, under "Mr. Scott's decisions", add this line:
- A Mega Forge pays a flat 115 crystals in every world, in the game and in the Balance Lab. The world's reading pay scale applies to the word, never to the Mega Forge bonus. Lab robot v3.3. Lab numbers from before v3.3 for Worlds 4 to 8 are not compared with newer ones. (Claude, Dec 26, S-460)
4. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-460: the Lab pays the flat Mega Forge bonus (robot v3.3)".

Must keep working: the Balance Lab screen (Builder Mode) opens and runs a level; the game's own crystals for words, runes, phrases and Mega Forges exactly as now; save data.
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. AI Studio says it changed two code files, both in src/balance/.

Claude tests after: the two files equal the tested ones (`apply_edits_check.py`); `tools/studio-tests/s460/s460.test.mts` passes 5 of 5; new golden plans saved for Worlds 4 to 8.

---

## S-461: The Loadout window in groups (Light, Blast, Zap and so on)

Status: ready
Prewritten code: yes for the group list, [studio-code/S-461](https://github.com/jimmaoscott-lang/rift-runners/blob/main/studio-code/S-461/README.md); the look is AI Studio's
Goes with: Mr. Scott's ask, Dec 26. Run after S-460. **Sync after this one.**

Why: The Loadout window lists up to 28 defenders in one long run. Groups by what a defender does let a student find "something with light" fast.

PASTE INTO AI STUDIO:

```
Task S-461: in the Loadout window, show the defenders in named groups. Do only this task.

Prewritten code is in the repo jimmaoscott-lang/rift-runners, folder studio-code/S-461/. Read its README.md first. Copy loadoutGroups.ts exactly to src/data/loadoutGroups.ts: do not retype, reorder, rename or improve it. Which defender is in which group, and the group names, are Claude's.

Files to change: src/data/loadoutGroups.ts (new), src/App.tsx (the Loadout window only: the block that starts with "{loadoutOpen && otherDefenders.length > 0 && ("), BUILD.md, docs/SESSION-LOG.md.
Leave alone: the bottom bar and its 6 most recent defenders, handleSelectFromLoadout and what a tap does, every cost and number, src/data/level1.ts, src/game/, src/balance/, all words, clips and speech code.

1. In the Loadout window, replace the one grid of otherDefenders with one section for each entry of groupLoadout(otherDefenders), in the order it returns them.
2. Each section has a heading with the group's name in large bold text (at least 16 px, Lexend, high contrast) and its hint beside or under it in small text. When settings.spanishCaptions is on, show nameEs and hintEs under them in the cyan caption style the window already uses.
3. Under each heading, show that group's defenders with the same cards as now (picture, name, Select, cost, "Open ground" or "On trail", Total, description, Spanish line), in the same two-column grid. Do not change a card.
4. The look is yours: give each heading a thin line or a little space so the groups are easy to tell apart, in the window's own colors. No new art, no icons that need new files, no flashing or motion.
5. The window must still scroll inside itself and never push off the screen at 1366 x 768, 1093 x 614, 1366 x 650 and 1093 x 500. Keep the top line, the X button, the bottom note and the Close button.
6. In BUILD.md, under "Mr. Scott's decisions", add this line:
- The Loadout window shows its defenders in groups by what they do: Light, Blast, Zap, Shots, Slow, Acid, On the road, See hidden. The groups and their members live in src/data/loadoutGroups.ts; a new defender is added to a group there by Claude. (Mr. Scott, Dec 26, S-461)
7. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-461: the Loadout window in groups".

Must keep working: tapping a defender in the Loadout picks it, closes the window and puts it on the bottom bar; Escape and the X close the window; the count in "Loadout (N Ready)"; Spanish supports; save data; student screens show no developer tools.
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. On Rift Edge, open Loadout: headings Light, Blast, Zap, Shots, Slow, Acid, On the road, See hidden (a group whose defenders are all on your bottom bar does not show).
3. Tap a defender in any group: the window closes and it is on the bottom bar, ready to place.
4. **Sync now.**

Claude tests after: `tools/studio-tests/s461/s461.test.mts` 9 of 9; the window at the four screen sizes on Rift Edge and on a World 1 level (few defenders); a tap still selects; the file equals the prewritten one.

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
