# AI Studio Prompts

Claude writes each prompt. Mr. Scott copies everything inside the prompt box into Google AI Studio (the `rift-runners-studio` app), lets it build, plays the change, and syncs to GitHub after the last prompt of the batch (or right away when a prompt says "Sync now"). The next Claude chat tests it against the "Done when" list. Rules for writing prompts are in `CLAUDE.md` ("Writing AI Studio prompts").

Newest at the top.

## S-430: a mic miss before the ending points at the missed tile (Dec 24, Test 187)

Status: ready
Prewritten code: yes, [studio-code/S-430](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-430)
Goes with: Shifting Sands. Runs alone, any time after S-423. It does not wait for the stage 6 test. Sync after it.

Why: Mr. Scott read "espansion" for expansion. The mic was right to refuse it, but the Forge opened the -tion and -sion card, and he had read that ending correctly. The mic already knows the ending was heard. Now the Forge says so and lights the tile that was missed.

PASTE INTO AI STUDIO:

```
Task S-430: a mic miss before the ending points at the missed tile. Do only this task. S-415 to S-423 must already be built: if src/lib/speech.ts has no function named scorePartWord, stop and tell Mr. Scott.

This is prewritten code: copy studio-code/S-430 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/partWords.ts (1 block), src/lib/speech.ts (6 blocks), src/components/RuneForgePanel.tsx (8 blocks): use the .edits.txt file with the same name.
Do not copy S-430.patch or s430.test.mts.

What a student sees after this, in Shifting Sands only, on the first spoken miss of a real word:
- The ending was heard and the slip is in an earlier tile ("espansion" for expansion): the rule card stays closed. The line under the Forge button reads exactly: You got the ending. Check this part, then read the word again. The missed tile (ex) lights up in amber and plays its sound once.
- The ending was heard and the mic is not sure which tile: the line reads exactly: You got the ending. Check the first part, then read the word again. No tile lights.
- A root word with the slip before the root ("esport" for export): the line reads exactly: You got the root. Check this part, then read the word again.
- Everything else is as before: a wrong ending or an ending left off, the Sound check, a tap miss, the second miss, made-up words.

The look of the lit tile is yours. The edits give it the amber colours the Forge already uses plus a soft glow. You may adjust the look, but keep the data-check-tile mark on the tile button, keep the text Lexend, large and high contrast, and add no flashing.

Leave alone: every other file. Pass and miss must not change for any word. Speech checking, voice fits, the Spanish supports, tap mode, the rule cards of every level and save data must work as before. Add no clips.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- In Shifting Sands, when the mic hears the ending and the slip is in an earlier tile (espansion for expansion), the ending's rule card stays closed. The Forge says "You got the ending. Check this part, then read the word again." and lights the missed tile, which plays its sound. With no sure tile it says "Check the first part" and lights nothing. A root word says "You got the root." (Mr. Scott and Claude, Dec 24, S-430)
- The mic names a tile only when every missed sound sits in that one tile. Pass and miss never depend on it. (Claude, Dec 24, S-430)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-430: a mic miss before the ending points at the missed tile (studio-code/S-430)."
```

Done when (Mr. Scott checks, with a headset):
1. Lint and build pass, and AI Studio reports all 15 edits found.
2. In Shifting Sands, on a word such as expansion, extension or explosion, say it with the x as an s ("espansion"). No card opens. The line reads "You got the ending. Check this part, then read the word again." The ex tile is lit and you hear "ex".
3. Miss the same word a second time: the word is shown and read to you, as before.
4. On a word such as protection, say "protector". The -tion and -sion card opens, as before.
5. Read any word right: it forges, as before.
6. In Gilded Crypt, miss one word on the mic: its card opens, as before.
7. Sync now. Then tell Claude.

Claude tests after: Studio equals studio-code/S-430; `s430.test.mts` 7 of 7; `s430_e2e.py` 84 of 84; `mic_same.mts` 0 different on older words.

---

## W7-L4 Shifting Sands: the Words batch and the World batch (stage 2, Dec 24)

All eight prompts are in the Studio (45606ff). The Words batch, S-415 to S-418, is tested ([Test 186](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)) and moved to the [archive](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md). The World batch, S-420 to S-423, waits for Claude's stage 6 test. Do not run any of them again.

The third batch (Build C, fixes and balance) is written after that test. There is no S-419.

---

## S-420: Ion Beam, Sand Wraith and Shadow Twin

Status: built (Studio 45606ff, Dec 24). Claude tests it next (stage 6). Do not run again.
Prewritten code: yes, [studio-code/S-420](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-420)
Goes with: W7-L4 stage 5 (Build B, World). First in the batch. S-416 must be built. No sync.

Why: The new tower and the two new creatures, the same in the game and in the Balance Lab.

PASTE INTO AI STUDIO:

```
Task S-420: Ion Beam, Sand Wraith and Shadow Twin. Do only this task. S-416 must already be built.

This is prewritten code: copy studio-code/S-420 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/components/BattleHUD.tsx, src/game/CanvasBattleEngine.ts, src/balance/bot.ts, src/data/ellSpanish.ts, src/data/intel.ts, src/data/level1.ts, src/balance/planned/plannedLevels.ts, src/balance/sim.ts, src/game/sprites.ts, src/balance/testPlans.ts: use the .edits.txt file with the same name.
Do not copy S-420.patch or s420_422.test.mts.
The pictures: after the edits, open src/game/sprites.ts. Three lines are marked "S-420 stand-in". In src/assets/images find the files whose names start with sprite_ion_beam_, sprite_sand_wraith_ and sprite_shadow_twin_, and point the lines ion, sandwraith and shadowtwin at them. That is the only change to the copied code you may make. If one of the three files is missing, leave its line as it is and tell Mr. Scott which one.
Leave alone: every other file. Do not change any picture. Every older level, tower and creature must work as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Only light (Laser Turret, Prism Tower, Orbital Laser, Ion Beam), Meteor and the Mega Rune Forge hurt a Sand Wraith. Other towers do not aim at it. An Ion Beam hit makes it solid for 3 seconds, and then every tower can hit it. (Mr. Scott and Claude, Dec 24, S-420)
- The Ion Beam holds one creature, on the ground or in the air, and gets stronger the longer it stays. The beam is steady and never blinks. Ion Spear is open now; Ion Storm opens in World 8. (Claude, Dec 24, S-420)
- The Shadow Twin is hidden until it is inside a ring of light, except on Easy. A beaten twin leaves two Glyph Wisps. (Claude, Dec 24, S-420)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-420: Ion Beam, Sand Wraith and Shadow Twin (studio-code/S-420)."
```

Done when (Mr. Scott checks):
1. Lint and build pass, and AI Studio names the three picture files it used.
2. Play any older level for one wave: it works as before.
3. Do not sync yet. Run S-421.

Claude tests after: Studio equals studio-code/S-420 except the three picture lines; s420_422.test.mts after S-422; golden plans 0 moved; check each sprite for gaps where the background was taken away.

---

## S-421: Shifting Sands map, waves and health

Status: built (Studio 45606ff, Dec 24). Claude tests it next (stage 6). Do not run again.
Prewritten code: yes, [studio-code/S-421](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-421)
Goes with: W7-L4 stage 5 (Build B, World). Run after S-420. No sync.

Why: The traced map with its fork, its tower ground, seven waves, and the health the smart plans set.

PASTE INTO AI STUDIO:

```
Task S-421: Shifting Sands map, waves and health. Do only this task. S-420 must already be built.

This is prewritten code: copy studio-code/S-421 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/game/CanvasBattleEngine.ts, src/data/buildGround.ts, src/data/level1.ts, src/game/sprites.ts: use the .edits.txt file with the same name.
Do not copy S-421.patch.
Leave alone: every other file. The Shifting Sands painting is already in src/assets/images; do not change it. Every older level must play as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Shifting Sands has one rift and one road that splits in two at the fork. No tower stands on the sand pit or the sunken floor. (Mr. Scott and Claude, Dec 24, S-421)
- Shifting Sands health: Easy 0.20, Normal 0.28, Hard 0.38, Expert 0.40 with 10% more creatures; 760 start crystals. Easy and Normal have their own wave lists. The Chrono Tower does two fifths of its harm here, as at Gilded Crypt. (Claude, Dec 24, smart plans on the traced map, S-421)
- On Shifting Sands the Rift Anchor badge sits to the left of the lamp post, as at Gilded Crypt. (Claude, Dec 24, S-421)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-421: Shifting Sands map, waves and health (studio-code/S-421)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Open Shifting Sands: one purple rift at the top left, one cream road that splits round a swirl of sand, and "Rift Anchor 20/20" beside the lamp post.
3. Try to place a tower on the sand pit: the game says "No tower can stand on the sand pit".
4. Start Wave 1: creatures take both roads after the fork.
5. Do not sync yet. Run S-422.

Claude tests after: Studio equals studio-code/S-421; `built_vs_draft.mts` 0 different; `tools/studio-tests/w7l4/w7l4_play.py`; the Anchor badge at 1366 x 650 and 1093 x 500.

---

## S-422: Shifting Sands scout reports

Status: built (Studio 45606ff, Dec 24). Claude tests it next (stage 6). Do not run again.
Prewritten code: yes, [studio-code/S-422](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-422)
Goes with: W7-L4 stage 5 (Build B, World). Run after S-421. **Sync now.**

Why: Six scout reports, each with a cause and effect question.

PASTE INTO AI STUDIO:

```
Task S-422: Shifting Sands scout reports. Do only this task. S-421 must already be built.

This is prewritten code: copy studio-code/S-422 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/scoutReports.ts: use the .edits.txt file with the same name.
Do not copy S-422.patch.
Leave alone: every other file. Every older level's scout reports must stay as they are.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Shifting Sands scout reports ask about cause and effect, as at Gilded Crypt: why to plan for more beasts, what hurts a sand wraith, what the ion beam does to it, why one kind of cannon is not enough. (Claude, Dec 24, S-422)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-422: Shifting Sands scout reports (studio-code/S-422)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play Shifting Sands to Wave 2: a scout report opens and asks "Why must you plan for more beasts than you see? A shadow twin ...".
3. **Sync now.** Then run S-423.

Claude tests after: Studio equals studio-code/S-422; s420_422.test.mts 8 of 8; w7l4_play.py 39 of 39 at both sizes.

---

## S-423: Shifting Sands looks

Status: built (Studio 45606ff, Dec 24). Claude tests it next (stage 6). Do not run again.
Prewritten code: no (look only)
Goes with: W7-L4 stage 5. Run after S-422 is synced. **Sync now.**

Why: Claude's code draws a plain beam and a plain see-through wraith. The look is AI Studio's job.

PASTE INTO AI STUDIO:

```
Task S-423: Shifting Sands looks. Do only this task. S-422 must already be built and synced.

All drawing is in src/game/CanvasBattleEngine.ts. The places to restyle are marked "S-420 look".
1. The Ion Beam's beam (drawIonBeams). A smooth, steady violet-white beam from the smallest glass ring of the tower to the creature it holds. It starts thin and grows a little wider as beamStacks goes up, never more than twice as wide. Soft edges, no white flash, nothing that lights up the screen.
2. Ion Spear (specialty B). The same beam, a little thicker with a brighter core.
3. The Sand Wraith while it is sand. A little see-through, with a few loose grains of sand that trail behind it and fade in 0.6 seconds.
4. The Sand Wraith while it is solid. Plain and full, with a soft, steady violet-white edge. Use solidVis (0 to 1) to fade between the two looks. Keep the word "SOLID!".
5. The Sand Wraith's drift. Smooth and gliding, with no steps.
6. The Shadow Twin's run. Quick and low. When it breaks, a soft puff of dark smoke that fades in 0.5 seconds. Keep the word "SPLIT!".
No flashing: nothing may blink, flash the screen, or brighten and fade over and over. Follow the calm motion setting (this.isCalmMotion()): no grains, no smoke and no drift; the beam and the solid edge still show, and stay steady. Keep it light enough for a school Chromebook: no new blur filters, no new shadowBlur on anything drawn every frame, at most 4 grains on each wraith, and reuse offscreen pictures for the solid edge (getGammaGlowSprite shows how).
Do not change any damage, range, timing, target, health, number, creature, wave, sound or word. Do not change how faint a hidden Shadow Twin is. Do not move the Rift Anchor badge or the Rift label. Do not change the three pictures. Leave every other file alone, except docs/SESSION-LOG.md. Every older level must look as before.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-423: Shifting Sands looks."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play Shifting Sands on Easy and build an Ion Beam: a steady violet-white beam stays on one creature. A Sand Wraith it hits turns plain and solid, then fades back to sand. Nothing flashes.
3. You like how it looks. If one thing is off, tell AI Studio directly.
4. **Sync now.** Then tell Claude.

Claude tests after: diff is drawing only; s420_422.test.mts; w7l4_play.py at both sizes, normal and calm motion; frames of the beam and the solid edge checked for flicker; drawing time.

---

## S-411: Worlds 1 to 5 mic rule, a doubtful vowel opens the Sound check (Dec 24, Test 181)

Status: tested (Studio 1e670fa; Test 186, and Mr. Scott with a headset, Dec 24): the code equals studio-code/S-411 exactly. Do not run again.
Prewritten code: yes, [studio-code/S-411](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-411)
Goes with: S-406 (must be built first). It can run before or after S-404. Sync after it.

Why: robot voice tests found wrong vowels that pass on the mic in the early worlds: "jit" for jet, "chop" for chap, "curd" for card, "cone" for core. The speech checker cannot tell these from a right reading well enough to call them a miss. So when the checker's own first guess for the vowel is plainly another vowel, the Forge asks one Sound check with the word's three choices, the same step S-406 adds for World 6.

PASTE INTO AI STUDIO:

```
Task S-411: Worlds 1 to 5 mic rule. Do only this task. S-406 must already be built: if src/lib/speech.ts has no function named clearSoundDoubt, stop and tell Mr. Scott.

This is prewritten code: copy studio-code/S-411 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. speech.ts.edits.txt lists FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/lib/speech.ts: use speech.ts.edits.txt (3 blocks).
Do not copy S-411.patch or s411.test.mts.
Leave alone: every other file. Do not change tapCheck.ts or RuneForgePanel.tsx: the Sound check screen, its line and its clip already exist and are used as they are. Do not change any word, tap choice, clip, score limit or payout.

Must keep working: pass and miss for every word exactly as now, voice fits, the easier mic, the Spanish voice fit and its two-choice Sound check, the ending Sound check (jump or jumped), the World 6 Sound check from S-406, tap mode for every word, Rift Scan, Rift Seal, Voice Check and save data.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Worlds 1 to 5 mic (Claude, Dec 24, S-411): when a one-beat word passes on the mic but the checker's first guess for its vowel is plainly another vowel, the Forge asks a Sound check with the word's own three choices. A right tap pays as a spoken read; a wrong tap is a normal miss. It is never a miss by itself.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-411: Worlds 1 to 5 mic rule, a doubtful vowel opens the Sound check (studio-code/S-411)."
```

Done when (Mr. Scott checks):
1. Lint and build pass, and AI Studio reports that all 3 blocks were found.
2. Play a World 1 level with a headset. Read five words the right way: they forge as before. Now and then a right reading may open the Sound check; tap the matching sound and it pays the same.
3. Read jet as "jit", or jab as "job", two or three times: the Sound check opens on some tries, with three sound buttons.
4. In World 5, read core as "cone": the Sound check opens on most tries.
5. Sync now.

Claude tests after: `s411.test.mts` 8 of 8 on the synced code; `tools/studio-tests/w1w5-mic/s411_e2e.py` all lines; older levels unchanged.

---

## S-406: World 6 mic rule, second pass (Dec 24, Test 178)

Status: tested (Studio 1e670fa; Test 186, and Mr. Scott with a headset, Dec 24): the code equals studio-code/S-406 exactly. Do not run again.
Prewritten code: yes, [studio-code/S-406](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-406)
Goes with: nothing else. Run it any time, alone, then sync. It does not wait for S-404, and S-404 can still run after it.

Why: on new words, about half of the wrong readings of World 6 words still passed on the mic ("plamet" for planet, "traivel" for travel). The speech checker cannot tell these apart from a right reading well enough to call them a miss. So when the checker's own first guess for a sound is another sound, the Forge now asks one Sound check with the word's three choices.

PASTE INTO AI STUDIO:

```
Task S-406: World 6 mic rule, second pass. Do only this task.

This is prewritten code: copy studio-code/S-406 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. Each .edits.txt file lists FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/lib/speech.ts: use speech.ts.edits.txt (11 blocks).
- src/lib/tapCheck.ts: use tapCheck.ts.edits.txt (2 blocks).
Do not copy S-406.patch or s406.test.mts.
Leave alone: every other file. Do not change RuneForgePanel.tsx: the Sound check screen, its line ("The mic could not tell those sounds apart. Tap the sound that matches the word, then press Forge.") and its clip already exist and are used as they are. Do not change any word, tap choice, clip, score limit or payout.

Must keep working: speech checking in Worlds 1 to 5 exactly as now, voice fits, the easier mic, the Spanish voice fit and its two-choice Sound check, the ending Sound check (jump or jumped), tap mode for every word, Rift Scan, Rift Seal, Voice Check and save data.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- World 6 mic, second pass (Claude, Dec 24, S-406): when a World 6 word passes on the mic but the checker's first guess for one sound is another sound, the Forge asks a Sound check with the word's own three choices. A right tap pays as a spoken read; a wrong tap is a normal miss. It is never a miss by itself. Prefix words wait for S-404's test.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-406: World 6 mic rule, second pass (studio-code/S-406)."
```

Done when (Mr. Scott checks):
1. Lint and build pass, and AI Studio reports that all 13 blocks were found.
2. Play Hangar Nine or Cloud Deck with a headset. Read five words the right way: they forge as before. Now and then a right reading may open the Sound check; tap the matching sound and it pays the same.
3. Read planet as "plamet" or travel as "traivel" two or three times: the Sound check opens on most tries, with three sound buttons.
4. Sync now.

Claude tests after: `s406.test.mts` 9 of 9 on the synced code; `tools/studio-tests/w6-mic/s406_e2e.py` 42 of 42; older levels unchanged.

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
