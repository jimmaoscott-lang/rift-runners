# AI Studio Prompts

Claude writes each prompt. Mr. Scott copies everything inside the prompt box into Google AI Studio (the `rift-runners-studio` app), lets it build, plays the change, and syncs to GitHub after the last prompt of the batch (or right away when a prompt says "Sync now"). The next Claude chat tests it against the "Done when" list. Rules for writing prompts are in `CLAUDE.md` ("Writing AI Studio prompts").

Newest at the top.

**Ready (Dec 27): S-490**, the Net Boat in Hydra Pools. It is the first prompt below, and the only one to run now. Sync right after it.

World 8 Level 3, Hydra Pools ([brief](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L3.md)): S-483 to S-486 and S-489 are built and synced (Studio 174e909). Do not run them again; they wait for Claude's stage 6 test. S-487 is on hold.

S-447 to S-482 and S-488 are built and tested. Do not run them again. Finished prompts are in the [archive](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md). The older prompts at the bottom of this page (S-185 and below) are optional or on hold.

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

# Build C, first fix: the Net Boat

## S-490: The Net Boat comes back in Hydra Pools

Status: ready
Prewritten code: yes, [studio-code/S-490](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-490)
Goes with: [Test 220](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md). S-486 and S-489 must be built (they are). **Sync now.** This is the same change as the pasted "S-NET" prompt; run only one of the two.

Why: The Net Boat was only in The Leviathan Deep, because no later map had deep water. Mr. Scott asked for it here. It is the one tower that can use the middle of this map.

PASTE INTO AI STUDIO:

```
Task S-490: The Net Boat comes back in Hydra Pools. Do only this task. S-486 must already be built.

If src/data/level1.ts already has the text "S-NET", this change is in. Stop and tell Mr. Scott.

This is prewritten code: copy studio-code/S-490 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts and src/data/battleOrders.ts: use the .edits.txt file with the same name.
Do not copy S-490.patch.
Leave alone: every other file, every other level, and every health and wave number. Speech checking, voice fits, Spanish supports, tap mode and save data must work as before.

Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- The Net Boat comes back in Hydra Pools (W8-L3), on the pool, at most 2. Other levels get it only when they have deep water. (Mr. Scott, Dec 27, S-490)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-490: the Net Boat comes back in Hydra Pools; the pool is deep water (studio-code/S-490)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. In Hydra Pools the Net Boat is in the Loadout under Slow. It can be placed on the pool, and a third one is refused.
3. A Net Boat on the rock says "Boats go on deep water". An Archer Tower on the water says "Deep water".
4. **Sync now.** Then tell Claude for the stage 6 test.

Claude tests after: Studio equals studio-code/S-490; `s483_485.test.mts` 8 of 8; `s490_boat_play.py` 6 of 6 at both sizes; the stage 6 test with the boat in.

---

# Batch A follow-up: four clips

## S-489: The four Hydra Pools clips that are missing

Status: built (Dec 27, Studio 174e909); Claude tests it at stage 6
Prewritten code: no (audio only; three samples to hear are in [studio-code/S-489](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-489))
Goes with: [Test 219](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), problem 1. Run it any time, best before S-483. **Sync now.** Uses a few voice credits.

Why: AI Studio left out four clips after all its tries. Until they are in, the computer's own voice says them. Three can be made from clips the game already has. The fourth, transclug, failed only because the voice said "tranz". Many people say trans- that way, so it is now allowed.

PASTE INTO AI STUDIO:

```
Task S-489: add the four missing Hydra Pools clips to words2. Audio only: change no code. Do only this task.

Files to change: public/assets/audio/words2/sprite.mp3, public/assets/audio/words2/manifest.json, docs/SESSION-LOG.md.
Leave alone: everything in src/ and scripts/, public/assets/audio/words/ (closed, S-337; read it, never write it), every other clip, the "es" Spanish audio, UI sounds and rule clips.

Part 1. Make three clips. Record nothing for these and call no voice model. Run these exact commands from the project root:
ffmpeg -y -i public/assets/audio/words2/sprite.mp3 -af "atrim=start=2141.3734:end=2141.7734,asetpts=PTS-STARTPTS,afade=t=out:st=0.33:d=0.07,apad=pad_dur=0.16" -ar 24000 -ac 1 /tmp/syl_bal.wav
ffmpeg -y -i public/assets/audio/words2/sprite.mp3 -af "atrim=start=2141.7884:end=2142.2134,asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.015,volume=2.5dB,apad=pad_dur=0.14" -ar 24000 -ac 1 /tmp/syl_ance.wav
ffmpeg -y -i public/assets/audio/words/sprite.mp3 -i public/assets/audio/words2/sprite.mp3 -filter_complex "[0]atrim=start=3038.4974:end=3038.8974,asetpts=PTS-STARTPTS,afade=t=out:st=0.30:d=0.10,volume=-3dB[a];[1]atrim=start=675.4888:end=676.3211,asetpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=0:a=1" -ar 24000 -ac 1 /tmp/imflotch.wav
The results are 0.56, 0.57 and 1.23 seconds long. Do not trim them, clean them or change their loudness. Their keys are syl:bal, syl:ance and imflotch.

Part 2. Record one made-up word. Voice Leda, American English, normal speed, no pause in the middle. Skip Step 1 of docs/VOICE-RECORDING.md and go straight to Step 2 (gemini-4-live, Leda, coaching in systemInstruction). Give the voice ONLY the "Say this" text, never the key spelling.
| Key name | Say this | Must sound like | Also fine | Must NOT sound like |
| transclug | trans-CLUG | TRANS as in "transport", then CLUG: rhymes with "plug" /tɹænsˈklʌg/ | a z sound at the end of trans: /tɹænzˈklʌg/; the check writes it as two words, "trans clug" | clug alone, transplug |
Up to 8 tries. If it still fails, leave it out, finish the rest and say so in your reply. The clip must be shorter than 2.2 seconds after cleaning. Throw away a take with any extra words. Clean it the same way as the other word clips: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, peak at -3 dB.

Part 3. Append all four to the end of public/assets/audio/words2/sprite.mp3 the same way S-482 appended its clips (24,000 Hz, mono, 64 kbps constant bit rate, the same quiet gap of about 0.3 seconds between clips). Add their entries to "en" in its manifest.json. Do not move any other clip.
Then run npm run check:audio. words/ must still be closed at 33162477 bytes. words2/sprite.mp3 must show 1589 "en" clips (1585 before). None of the four keys may appear on a FAIL line.
Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-489: four Hydra Pools clips, three made from older clips and one recorded (words2)" with the check:audio summary and the number of tries for transclug.

Must keep working: tapping any word, choice, sound tile and rune; slow blend; rule cards; speech checking; Spanish clips; save data.
```

Done when (Mr. Scott checks):
1. Lint and build pass; AI Studio says words2 has 1589 clips. If it left transclug out, tell Claude.
2. **Sync now.** Then on the [listening page](https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html), find imflotch, transclug, syl:bal and syl:ance and listen. Imflotch is two older clips joined, so listen for a gap.

Claude tests after: `clip_scan.py` against 337aab9 (four new clips, none changed); `s478_480.test.mts` with CLIPS=1 passes 14 of 14.

---

# Batch B: World

## S-483: Starfall Array, Rift Hydra and Shade Lord

Status: built (Dec 27, Studio 174e909); Claude tests it at stage 6
Prewritten code: yes, [studio-code/S-483](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-483)
Goes with: W8-L3 stage 5 (Build B, World). First in the batch. S-480 must be built. No sync.

Why: The new tower and the two new creatures, the same in the game and in the Balance Lab.

PASTE INTO AI STUDIO:

```
Task S-483: Starfall Array, Rift Hydra and Shade Lord. Do only this task. S-480 must already be built.

First look in src/assets/images for three pictures whose names start with sprite_starfall_array_, sprite_rift_hydra_ and sprite_shade_lord_. If one is missing, stop, change nothing and tell Mr. Scott which one.

This is prewritten code: copy studio-code/S-483 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/components/BattleHUD.tsx, src/game/CanvasBattleEngine.ts, src/data/ellSpanish.ts, src/data/intel.ts, src/data/level1.ts, src/data/loadoutGroups.ts, src/balance/planned/plannedLevels.ts, src/balance/sim.ts, src/game/sprites.ts, src/balance/testPlans.ts: use the .edits.txt file with the same name.
Do not copy S-483.patch.
Then make one change of your own in src/game/sprites.ts: the three lines marked "S-483 stand-in" (starfall, rifthydra, shadelord) point at older pictures. Point each one at the newest picture with the name in its comment, and change each comment to "// S-483". Change no other line.
Leave alone: every other file. Do not change any picture. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- The Starfall Array rains bolts on a wide patch of road from very far away, on the ground and in the air. No coat, shell or shield takes anything off it. It can not aim at a hidden creature. No limit on how many. Both of its specialties, Meteor Rain and Star Spear, are open from the start. (Mr. Scott and Claude, Dec 27, S-483)
- The Rift Hydra is big and slow. When it falls, three Null Swarm come out side by side. (Mr. Scott and Claude, Dec 27, S-483)
- The Shade Lord is hidden until a Radar Tower or a Sentinel Lens shows it, and it has a shield. The Phase Sniper can hit it with no help. On Easy it is plainly visible. (Mr. Scott and Claude, Dec 27, S-483)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-483: Starfall Array, Rift Hydra and Shade Lord (studio-code/S-483), with their three pictures."
```

Done when (Mr. Scott checks):
1. Lint and build pass, and AI Studio names the three pictures it used.
2. Play any older level for one wave: it works as before.
3. Do not sync yet. Run S-484.

Claude tests after: Studio equals studio-code/S-483 except the three picture lines; s483_485.test.mts with ART=1 after S-485; saved plans of the older levels 0 moved.

---

## S-484: Hydra Pools map, waves and health

Status: built (Dec 27, Studio 174e909); Claude tests it at stage 6
Prewritten code: yes, [studio-code/S-484](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-484)
Goes with: W8-L3 stage 5 (Build B, World). Run after S-483. No sync.

Why: The traced map, its tower ground, seven waves, and the health the smart plans set.

PASTE INTO AI STUDIO:

```
Task S-484: Hydra Pools map, waves and health. Do only this task. S-483 must already be built.

This is prewritten code: copy studio-code/S-484 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/game/CanvasBattleEngine.ts, src/data/buildGround.ts, src/data/level1.ts, src/game/sprites.ts: use the .edits.txt file with the same name.
Do not copy S-484.patch.
Leave alone: every other file. The Hydra Pools painting is already in src/assets/images; do not change it. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Add these lines to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- Hydra Pools has one rift and one road that runs most of the way round a long pool and then hooks round to the camp. No tower stands in the pool. (Mr. Scott and Claude, Dec 27, S-484)
- Hydra Pools health: Easy 0.28 with its own smaller waves, Normal 0.42, Hard 0.56, Expert 0.56 with 10% more creatures; 820 start crystals. The Chrono Tower does two fifths of its harm here, and the Gamma Ray's glow does half. (Claude, Dec 27, smart plans on the traced map, S-484)
- On Hydra Pools the Rift label sits on the rock beside the rift. (Claude, Dec 27, S-484)

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-484: Hydra Pools map, waves and health (studio-code/S-484)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Open Hydra Pools: your own map, one purple rift, the long pool, and one pale road round it.
3. Try to place a tower in the water: the game says "No tower can stand in the pool".
4. Place a Starfall Array on the rock north of the pool: it can be built there, and its ring reaches the road on the far side.
5. Do not sync yet. Run S-485.

Claude tests after: Studio equals studio-code/S-484; `built_vs_draft.mts`; `w8l3_world_play.py` parts a and b; both labels at 1366 x 650 and 1093 x 500.

---

## S-485: Hydra Pools scout reports

Status: built (Dec 27, Studio 174e909); Claude tests it at stage 6
Prewritten code: yes, [studio-code/S-485](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-485)
Goes with: W8-L3 stage 5 (Build B, World). Run after S-484. **Sync now.**

Why: Scout reports for Hydra Pools. Each holds a spoken line, and the question asks what it means or how the speaker feels.

PASTE INTO AI STUDIO:

```
Task S-485: Hydra Pools scout reports. Do only this task. S-484 must already be built.

This is prewritten code: copy studio-code/S-485 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/scoutReports.ts: use the .edits.txt file with the same name.
Do not copy S-485.patch or s483_485.test.mts.
Leave alone: every other file. Every older level's scout reports must stay as they are. Speech checking, voice fits, Spanish supports, save data and every older level must work as before.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-485: Hydra Pools scout reports (studio-code/S-485)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Play Hydra Pools to Wave 2: a scout report opens and asks about a radar that beeps when no beast is in sight.
3. **Sync now.** Then run S-486.

Claude tests after: Studio equals studio-code/S-485; s483_485.test.mts 8 of 8; `w8l3_world_play.py` a, b and c at both sizes.

---

## S-486: Hydra Pools looks

Status: built (Dec 27, Studio 174e909); Claude tests it at stage 6
Prewritten code: no (look only)
Goes with: W8-L3 stage 5 (Build B, World). Run after S-485 is synced. **Sync now.**

Why: Claude's code draws plain streaks and gives the two creatures the walks of older ones. The look is AI Studio's job.

PASTE INTO AI STUDIO:

```
Task S-486: Hydra Pools looks. Do only this task. S-485 must already be built and synced.

All drawing is in src/game/CanvasBattleEngine.ts. The places to restyle are marked "S-483 look".
1. The Starfall Array's bolts. Thin pale gold streaks that fall straight down from the sky and land together, with one soft gold ring where they land that opens to the exact edge of the blast and fades once over half a second. Keep the dark brown edge on every streak: without it students can not see pale gold on the pale road. Meteor Rain (specialty A): five thinner streaks spread over the wider blast. Star Spear (specialty B): one long, thicker streak and a small tight ring. When the tower fires, its five prongs may glow softly once. No flash, no white screen, no shaking screen.
2. The Rift Hydra. A heavy, slow walk with weight in each step. Its three necks may sway a little. Keep it at its present size, and easy to see on the grey brown rock, the pale road and beside the dark water.
3. The hydra splits. When it falls, the pale seams part, the body sinks and fades over about 0.5 seconds, and the three Null Swarm are plain to see at once, side by side. Keep the word SPLIT! No bright burst.
4. The Shade Lord. A tall, steady, upright walk with its round shield held in front and its cape trailing. Outside a Radar or Lens ring it stays faint, as now; it fades in smoothly when a ring shows it. When its shield cuts a hit, use the Obsidian Knight's shield shimmer, no brighter. When it falls, the cape folds and it fades to dark smoke over about 0.6 seconds.
No flashing: nothing may blink, flash the screen, or brighten and fade over and over. Follow the calm motion setting (this.isCalmMotion()): still streaks, one thin still ring, no sway and no shimmer. Keep it light enough for a school Chromebook: no new blur filters, no new shadowBlur on anything drawn every frame, and reuse offscreen pictures for tints and edges.
Do not change any damage, range, timing, target, health, number, creature, wave, sound or word. Do not change where the three Null Swarm come out. Do not change how faint a hidden Shade Lord is. Do not move the Rift Anchor badge or the Rift label. Do not change the three pictures. Leave every other file alone, except docs/SESSION-LOG.md. Every older level must look as before.

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-486: Hydra Pools looks."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Build a Starfall Array on Hydra Pools: the bolts are easy to see on the pale road, and nothing flashes.
3. Beat a hydra: you can count three small beasts at once.
4. A Shade Lord is faint until a Radar shows it.
5. You like how it looks. If one thing is off, tell AI Studio directly.
6. **Sync now.** Then tell Claude for the test.

Claude tests after: no number, target or timing changed (diff); flash measure on the bolts, the split and both falls; calm motion; the streaks' contrast on the road (2.4 or more, as in Test 215); drawing cost with a full Wave 7; both labels where S-484 put them.

---

# Batch C: Fixes and balance

Claude adds the fix prompts here after your listening list (stage 4) and the stage 6 test. One prompt is written now, because one doubt is already known: a student who only follows the Intel cards loses Hard.

## S-487: Hydra Pools Hard health 0.56 to 0.52

Status: on hold (AI Studio: do not run this unless Mr. Scott types "Run S-487")
Prewritten code: yes, [studio-code/S-487](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-487)
Goes with: W8-L3 stage 7 (Build C). Only if Mr. Scott plays Hard and finds it too hard. S-485 must be built.

Why: 0.56 is the number the rule for strong players picks. 0.52 is the next step down. Strong players then have a little more room than the rule likes, so this waits for his play.

PASTE INTO AI STUDIO:

```
Task S-487: Hydra Pools Hard health 0.56 to 0.52. Do only this task. S-485 must already be built.

This is prewritten code: copy studio-code/S-487 from the jimmaoscott-lang/rift-runners repo exactly. Read its README.md first. The .edits.txt files list FIND and REPLACE blocks; apply them in order, each FIND appears once. Do not retype, reorder or change anything. If a FIND is not in the file, stop and tell Mr. Scott.
- src/data/level1.ts: use the .edits.txt file with the same name.
Do not copy S-487.patch.
Leave alone: every other file and every other number.

In "Mr. Scott's decisions" in BUILD.md, in the line that starts "Hydra Pools health:", change "Hard 0.56" to "Hard 0.52".

Then run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-487: Hydra Pools Hard health 0.56 to 0.52 (studio-code/S-487)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Hydra Pools on Hard feels hard and fair.

Claude tests after: Studio equals studio-code/S-487; smart plans on Hard; no other level moved.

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
