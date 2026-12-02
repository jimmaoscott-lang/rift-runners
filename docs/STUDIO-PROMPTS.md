# AI Studio Prompts

Claude writes each prompt. Mr. Scott copies everything inside the prompt box into Google AI Studio (the `rift-runners-studio` app), lets it build, plays the change, then syncs to GitHub. The next Claude chat tests it against the "Done when" list. Rules for writing prompts are in `CLAUDE.md` ("Writing AI Studio prompts").

Newest at the top.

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

## S-42: Bot crystal estimate and wave length estimate use countScale

Status: ready
Goes with: Test 28 problem 1

```
Task S-42: make two estimates respect countScale. Do only this task.

Files to change: src/balance/bot.ts, src/components/RuneForgePanel.tsx, docs/SESSION-LOG.md.
Leave alone: all level data and balance numbers, CanvasBattleEngine.ts, sim.ts, words, speech, audio, the tutorial, save data.

1. In computeWaveShardsEstimate in src/balance/bot.ts, multiply the non-boss count by (level.countScale?.[difficulty] ?? 1), along with diffCfg.countMult and countPct.
2. In estimateAverageWaveSeconds in src/components/RuneForgePanel.tsx, multiply the non-boss count by (level.countScale?.[difficulty] ?? 1), along with diffCfg.countMult.
3. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-42: bot crystal estimate and wave length estimate now use countScale."

Done when:
- Lint and build pass.
- Balance Lab, seed 101, shows about: W1-L4 Hard random wins 45%, best plan 90% wins / 74% Anchor; W2-L5 Normal 47%, 100% / 97%.
```

CLAUDE TESTS AFTER: diff touches only those files; those two Lab cells match; W2-L4 Normal rechecked on eight rolls.

---

## S-40: Fewer, tougher creatures setting (countScale), code only

Status: tested (Test 28; follow-up S-42)
Goes with: CHECKLIST Step 8 (W1-L4 Hard needs a wave change; six cells still off), Test 27

Why: health alone cannot fix W1-L4 Hard, W2-L4 Normal, W2-L5 Normal or W3-L2 Normal. Raising health makes good plans lose before random plans stop winning. Claude's Lab tests (Dec 2) found that fewer creatures with more health each (about the same total health) works: a careless build lets them through, a planned build still wins. This prompt adds the setting only. Nothing changes in the game until S-41 uses it.

```
Task S-40: add a per-level, per-difficulty creature count setting. Code only; no level uses it yet. Do only this task.

Files to change: src/data/level1.ts (LevelConfig type only), src/game/CanvasBattleEngine.ts, src/balance/sim.ts, BUILD.md, docs/SESSION-LOG.md.
Leave alone: every level's numbers, waves, balance values, DIFFICULTIES, Builder Mode dials, the Lab screen, words, speech, audio, the tutorial, save data.

1. In the LevelConfig interface in src/data/level1.ts, right under the balance field, add:
   // Per-level creature count scale for one difficulty. 1.0 = no change. Bosses are never scaled.
   countScale?: Partial<Record<DifficultyId, number>>;
2. In CanvasBattleEngine.ts, where each wave group's spawn count is worked out (the line with baseCount * diffCfg.countMult * dial.countPct), multiply by the level's count scale for the current difficulty:
   const levelCount = this.level.countScale?.[this.difficulty] ?? 1;
   count = Math.max(1, Math.round((baseCount * diffCfg.countMult * levelCount * dial.countPct) / 100));
   Bosses keep baseCount, as now. Splitter children (Rift Wisps from a Splitter) are not scaled.
3. Make the same change in src/balance/sim.ts at the matching line (baseCount * diffCfg.countMult * this.dial.countPct), so the Balance Lab plays exactly like the game. Keep the "Keep in sync with CanvasBattleEngine.ts" rule.
4. Add to "Mr. Scott's decisions" in BUILD.md: "When health alone cannot balance a level on one difficulty, Claude may set countScale (fewer, tougher creatures) for that difficulty. The game and the Balance Lab both read it. (Dec 2, S-40)"
5. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-40: countScale setting added (no level uses it yet)."

Done when:
- No level has countScale, so every level plays exactly as before. Spot check: W1-L4 Hard Wave 1 still sends 4 Rift Splitters and 10 Rift Bats.
- Lint and build pass.
```

CLAUDE TESTS AFTER: diff touches only the files above; both count lines match; Lab rerun at seed 101 matches the Dec 2 baseline on W1-L4 Hard (any 96%, best plan 100%W / 86%A).

---

## S-41: Balance numbers for the six cells still off (W1-L4 Hard included)

Status: tested (Test 28; follow-up S-42)
Goes with: CHECKLIST Step 8 (W1-L4 Hard wave change; "Opus picks numbers for the six cells still off"), Test 27

Why: Claude reran the Lab robot on eight rolls per cell (Dec 2). These six cells were more than 10 points from their "any plan wins" target. W1-L4 Hard was the biggest miss (71% of random plans won, target 49%).

```
Task S-41: change balance numbers on six level and difficulty cells. Data only. Do only this task. S-40 must already be built.

Files to change: src/data/level1.ts (only the balance and countScale lines of the levels below), BUILD.md, docs/SESSION-LOG.md.
Leave alone: all waves, all other levels and difficulties, startCrystals, DIFFICULTIES, prices, code, words, speech, audio, the tutorial.

Set exactly these values (other difficulties in each balance line stay as they are):
1. w1-l4 (Sunless Ruins): balance hard 0.50 -> 0.63. Add countScale: { hard: 0.77 }
2. w1-l5 (Thornking's Heart): balance hard 0.50 -> 0.48
3. w2-l4 (Crucible Bastion): balance normal 0.37 -> 0.49. Add countScale: { normal: 0.77 }
4. w2-l5 (The Furnace Core): balance normal 0.45 -> 0.56. Add countScale: { normal: 0.77 }
5. w3-l1 (Dawnbreak Terrace): balance normal 0.48 -> 0.44
6. w3-l2 (Stonewatch Pass): balance normal 0.35 -> 0.45. Add countScale: { normal: 0.77 }

Add to "Mr. Scott's decisions" in BUILD.md: "Dec 2 balance (Claude, S-41): W1-L4 Hard 0.63 with countScale 0.77; W1-L5 Hard 0.48; W2-L4 Normal 0.49, W2-L5 Normal 0.56 and W3-L2 Normal 0.45, each with countScale 0.77; W3-L1 Normal 0.44. Do not change these without Claude."

Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-41: six balance cells set (Claude's Dec 2 Lab check)."

Done when:
- W1-L4 Hard Wave 1 sends 3 Rift Splitters and 8 Rift Bats (was 4 and 10). W1-L4 Normal Wave 1 still sends 4 and 10.
- W2-L4 Normal Wave 1 sends 4 Shieldbearers, 2 Forge Weavers and 8 Cinder Imps. W2-L4 Hard is unchanged.
- The Iron Warden still comes once in W2-L5 Waves 5 and 7 on Normal.
- In Builder Mode, the Balance Lab on these six cells (seed 101) shows about: W1-L4 Hard any 45%, best plan 90%W / 74%A; W1-L5 Hard any 49%, 100%W / 89%A; W2-L4 Normal any 78%, 100%W / 95%A; W2-L5 Normal any 47%, 100%W / 97%A; W3-L1 Normal any 59%, 100%W / 99%A; W3-L2 Normal any 65%, 100%W / 100%A.
```

CLAUDE TESTS AFTER: diff is only these six lines plus docs; spawn counts in the real engine headless; Lab cells match the numbers above. Then Mr. Scott plays W1-L4 Hard the way he did Nov 30.

---

## S-38: Tutorial cannot trap a student who cancels the Archer

Status: tested (Test 27, passed)
Goes with: Test 26 problem 1

```
Task S-38: fix a trap in the Level 1 tutorial. Do only this task.

Problem: at step 8, a right-click or two-finger tap on the battlefield cancels the Archer Tower selection. The Archer button is dimmed, so only Skip tutorial gets out.

Files to change: src/App.tsx (tutorial advancement), docs/SESSION-LOG.md.
Leave alone: right-click cancel outside the tutorial, all other tutorial steps and text, voice clips, balance, words, speech.

1. While the tutorial is on step 8 (advance "defenderPlaced"), if no defender has been placed and the build selection is no longer "archer", go back to step 7 so the Archer Tower button is spotlighted again.
2. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-38: tutorial returns to step 7 if the Archer selection is cancelled."

Done when:
- At step 8, two-finger tap the battlefield: step 7 comes back, tapping Archer Tower returns to step 8, and placing it moves to step 9.
- Placing the tower normally still goes straight to step 9.
```

---

## S-39: Recorded voice for every word on the intel cards

Status: tested (Test 27, passed; Claude added the 145 new words to docs/word-ipa.json so check:audio shows 0)
Goes with: Test 26 problem 2

```
Task S-39: give every word on the intel cards a recorded Leda clip. Do only this task.

Files to change: public/assets/audio/words/sprite.mp3, public/assets/audio/words/manifest.json, docs/SESSION-LOG.md.
Leave alone: all code, card text, existing clips and their timing, the UI sprite.

1. List every different English word in the does and beats text in src/data/intel.ts and in the creature names. Lowercase, punctuation removed, apostrophes kept (can't).
2. For each word with no entry under "en" in the words manifest, record it in Leda, one clear word, and add it under that exact lowercase key. About 130 words are missing. Do not replace any existing entry.
3. Batch the TTS requests. Keep 64 kbps mono. Keep this sync under 15 MB.
4. Run npm run check:audio (0 problem clips), npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-39: intel card words recorded in Leda."

Done when:
- Open Intel in Level 1 and tap "small", "comes" and "tower": Leda says each one, no robot voice.
- Forge words sound the same as before.
```

---

## S-37: Intel cards read aloud in Leda's recorded voice

Status: tested, passed (Test 26)
Goes with: CHECKLIST Step 7 (Mr. Scott found the robot voice on Read all, Dec 2)

Why: Read all on an intel card calls speakUI("intel-<creature id>"). No clip with that id exists in the UI manifest, so the game falls back to the browser's robot voice. Claude confirmed this in src/components/RiftIntelModal.tsx (handleReadAll) and src/lib/audio.ts (speakUI) at feddb6c. Adding the clips under those exact ids fixes it with no code change.

```
Task S-37: record the 13 intel card lines in the Leda voice. Do only this task.

Files to change: public/assets/audio/ui/sprite.mp3, public/assets/audio/ui/manifest.json, docs/SESSION-LOG.md.
Leave alone: all code, card text in src/data/intel.ts, the Intel button, the S-35 setting, word clips, cutscenes.

1. Generate these clips with Leda, the same calm, clear voice as the walkthrough and hero power lines. Say exactly the text after the colon, nothing added. The id is the text before the colon.
   intel-wisp: Rift Wisp. It is small and fast. It comes in big packs. Any tower can stop it.
   intel-thornback: Thornback. It is slow but tough. Thorns stop some arrows. Spike Pits and Golems hit it hard.
   intel-bramble: Bramble Stalker. It runs fast and hits hard. Frost does not slow it much. Use Ember Cannons and Archer Towers.
   intel-bat: Rift Bat. It flies over the trail. Spike Pits and Golems can't reach it. Archer Towers shoot it down.
   intel-splitter: Rift Splitter. When it falls, it makes two Wisps. Shock does not hurt it much. Ember Cannons burn it and the Wisps.
   intel-brute: Ironbark Brute. It is big and slow. Bark armor blocks some harm. Hit it hard and often. A Meteor cuts through the bark.
   intel-thornking: The Thornking. The Thornking rules the woods. Bark armor guards it. Frost slows it just a bit. Build a long line of towers. Save a Meteor for the king.
   intel-cinderimp: Cinder Imp. Cinder Imps dash down the trail in fast swarms. Frost only slows them a little. Archer Towers and Tesla Spires catch them quickly.
   intel-shieldbearer: Shieldbearer. Its huge shield blocks half of most tower damage. Arrows barely hurt it. The Rail Turret punches straight through the shield.
   intel-shrieker: Rift Shrieker. Shriekers fly over the trail in armored shells. Spike Pits and Golems can't touch them. Rail Turrets pierce their armor, and Archers help.
   intel-weaver: Forge Weaver. The Weaver heals the creatures around it. It also gives them a short shield. Fire barely burns it. Take out the Weaver first with Rail Turrets.
   intel-ironwarden: The Iron Warden. The Iron Warden rules the Foundry. It shields nearby creatures and calls in Cinder Imps. Fire and frost barely hurt it. Rail Turrets pierce its armor. Keep fast towers ready for the Imps.
   intel-galewraith: Gale Wraith. The Gale Wraith rides the wind. Every few seconds it dashes ahead in a burst of speed, but cold stops the dash. Shock and gravity barely hurt it. Chill it with a Frost Totem, because a cold Wraith cannot dash. Then burn it with Ember Cannons.
2. Before recording, check each line against src/data/intel.ts and the creature names in src/data/level1.ts. If any card text or name differs, record what the game shows and note the difference in the session log.
3. Batch the lines into as few TTS requests as you can. Add them to public/assets/audio/ui/sprite.mp3 (64 kbps mono) with entries under "en" in public/assets/audio/ui/manifest.json using those exact ids. Do not shift or change any existing clip.
4. Run npm run check:audio (must show 0 problem clips), npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-37: intel card Read all lines recorded in Leda."
```

Done when (Mr. Scott checks, then syncs):
1. Turn on Teacher Mode, then "Read intel cards aloud". Open Intel in a World 3 level and press Read all on two creatures: Leda reads them, no robot voice.
2. In a World 1 level, Read all on the Rift Wisp and the Thornking: Leda reads them.
3. Tap a single word on a card: it still speaks. Tell Claude if a tapped word sounds robotic.
4. Hero power and walkthrough voices sound the same as before.

CLAUDE TESTS AFTER:
- Only the UI sprite, UI manifest and session log changed; 13 new ids present; check:audio 0 problems; existing clip offsets unchanged.

---

## S-36: Level 1 becomes a spotlight tutorial with voice; Basic Training goes away

Status: tested (Test 26); one trap, fixed by S-38
Goes with: Mr. Scott's request, Dec 1, after his first student playtest ("do away with the basic training and just turn level one into great tutorials ... the screen is greyed out and the area you need to look at is spotlighted ... voice to walk them through paired with the text"); replaces the Nov 27 rule that the walkthrough runs inside Basic Training

Why: the first student playtest went well, and Basic Training is an extra step before the fun starts. Level 1 (Thornwood Edge) now teaches everything, one spotlight at a time, like Mr. Scott's Hold the Keep tutorial: the whole screen dims, one spot stays bright, and a voice reads the same words shown on the card. Students who are ahead get moved up by the teacher instead of by a placement test.

Placement (Claude's call, confirmed by Mr. Scott Dec 1): every student starts at World 1 Level 1, since the easier levels build confidence and teach how the game works. A new Teacher Mode setting opens levels up to a chosen level for a student who is ahead. The placement code stays in the files, unused, so it can come back.

```
Task S-36: turn World 1 Level 1 into a spotlight tutorial with voice, and take Runner Basic Training out of the student path. Do only this task.

Files to add or change:
- NEW src/components/SpotlightTutorial.tsx (the dim layer, the bright cutout, the card)
- NEW src/data/tutorial.ts (the 15 steps below, English and Spanish)
- src/App.tsx (start, advance, skip, replay; remove the old WALKTHROUGH_STEPS card)
- src/components/BattleHUD.tsx (a data-tut="..." attribute on each target listed below; remove the old walkthrough card and its pulse rings)
- src/game/CanvasBattleEngine.ts (a small exported helper that returns screen boxes for battlefield targets, and a tutorial freeze)
- src/components/TitleScreen.tsx, src/lib/metrics.ts, src/components/SettingsModal.tsx (Basic Training removal, teacher starting level, Replay tutorial)
- src/data/level1.ts (w1-l1 hasWalkthrough true) and src/data/placement.ts (hasWalkthrough false; otherwise leave the file alone)
- public/assets/audio/tts-cache/ (15 new Leda clips)
- docs/SESSION-LOG.md and BUILD.md (decisions below)

Leave alone: word lists, runes, speech checking, voice fits, balance, waves, prices, creature stats, the Loadout and Intel panels, the Balance Lab, the intro video file, the miss instruction card.

1. TAKE BASIC TRAINING OUT
- Title screen: remove the Runner Basic Training strip and the Start Basic Training and Retake Basic Training buttons. The main start button starts the selected level. Change the locked-level line "Pass earlier skills in Runner Basic Training or seal the prior level to open ..." to "Win the level before this one to open ...".
- Level select and the world map never show the placement level.
- getUnlockedLevelIds: start from w1-l1 only (drop 'placement'). Keep reading progress.placement.unlockedLevelIds so no student loses levels they already opened.
- The intro video (rift-intro.mp4) now plays the first time a student starts World 1 Level 1 on this device, then the battle opens with the tutorial. Keep any existing Watch Intro or replay button working.
- Do not delete src/data/placement.ts, the placement report code or the placement types. They stay unused.
- Teacher note: leave out the placement report lines when there is no placement data.

2. TEACHER STARTING LEVEL
- In Teacher Mode settings, add "Starting level" with a dropdown of every campaign level in order. Default: World 1, Level 1.
- Choosing a level opens every level up to and including it on this device. It never locks a level that is already open.
- Students never see this setting.

3. THE SPOTLIGHT (SpotlightTutorial)
- A layer over the whole game. Everything is dimmed (black at about 72%) except one rounded cutout around the current target, padded about 12 px, with a soft amber glow ring that pulses slowly.
- Only the cutout and the tutorial card take clicks and taps. Taps anywhere else do nothing.
- The cutout follows its target when the window resizes or the target moves. Read the box every animation frame while a step is open.
- HUD targets: find them by data-tut attribute (getBoundingClientRect). Battlefield targets (spawn, anchor, a stretch of trail, open ground beside the trail, a placed defender): get a screen box from a new exported helper in CanvasBattleEngine, for example getTutorialTargetRect(name).
- If a target is missing (for example no Intel button), skip that step.
- The card sits beside the cutout on the side with the most room and never covers the cutout. It shows "Step X of 15", the step text in large high-contrast Lexend (or OpenDyslexic when chosen), the Spanish text under it in smaller cyan when Spanish captions are on, a speaker button to replay the voice, and a Next button only on steps that use Next.
- A small "Skip tutorial" button sits in the top right corner during every step. It opens an in-game Yes/No box (never a browser confirm). Yes removes the tutorial and the battle runs normally.
- Must fit at 1366 x 768 and at 1093 x 614 (Chromebook at 125% zoom) with nothing cut off.

4. THE VOICE
- Each step's text is spoken in Leda when the step opens, through audioManager.speakNarration with ids tut.01 to tut.15. The words spoken are exactly the words on the card.
- Pre-record the 15 clips into public/assets/audio/tts-cache/ (64 kbps mono mp3, the same way as other cached clips) so the tutorial never spends live TTS quota.
- A new step stops the old step's voice. The voice never plays over a word reading or a sound button: word audio wins, and the step voice waits until it ends.
- The speaker button replays the step voice. The volume slider controls it like other narration.
- When Spanish captions are on, a small tap-to-hear button plays the Spanish line (live TTS is fine for Spanish, as the old walkthrough did).

5. THE BATTLE DURING THE TUTORIAL
- No creatures move and the wave timer does not run until step 15 sends Wave 1. The Forge, building, upgrading and selling all work.
- Crystals earned in the tutorial count. Words read in the tutorial count toward the Rift Locks (decided Nov 27). A missed word shows the normal miss instruction card; the tutorial waits under it.
- The tutorial runs by itself the first time a student plays World 1 Level 1 on this device. Save tutorialDone when it finishes or is skipped. Restarting the level does not replay it.
- Settings gets a "Replay tutorial" button (students can see it). It restarts World 1 Level 1 with the tutorial.

6. THE 15 STEPS (src/data/tutorial.ts). Use this text exactly.

| # | Spotlight (data-tut or battlefield target) | English text (card and voice) | Spanish caption | Moves on when |
|---|---|---|---|---|
| 1 | spawn (battlefield) | Welcome, Runner. Creatures come out of the rift right here. | Bienvenido, Runner. Las criaturas salen de la grieta justo aquí. | Next |
| 2 | anchor (battlefield) | They follow the trail to your Rift Anchor. Do not let them reach it. | Siguen el camino hasta tu Ancla de la Grieta. No dejes que lleguen. | Next |
| 3 | anchor-health (top bar) | This shows your Anchor's health. If it hits zero, you lose the level. | Esto muestra la salud de tu Ancla. Si llega a cero, pierdes el nivel. | Next |
| 4 | crystals (top bar) | These are your crystals. You spend them to build defenders. | Estos son tus cristales. Los usas para construir defensores. | Next |
| 5 | forge (Rune Forge panel) | This is the Rune Forge. Read words here to earn crystals. | Esta es la Forja de Runas. Lee palabras aquí para ganar cristales. | Next |
| 6 | forge-controls (Say It and sound buttons) | Press Say It and read the word out loud. Or tap each sound, then press Forge. | Presiona Say It y lee la palabra en voz alta. O toca cada sonido y luego presiona Forge. | One word forged right |
| 7 | def-archer (bottom bar) | Nice reading! Now tap the Archer Tower. | ¡Buena lectura! Ahora toca la Torre de Arqueros. | Archer selected |
| 8 | open-ground (battlefield, beside the first bend) | Tap open ground beside the trail. Green means you can build there. | Toca el terreno libre junto al camino. Verde significa que puedes construir ahí. | One defender placed |
| 9 | def-spike (bottom bar, then the trail) | Spike Pits go on the trail. Tap Spike Pit, then tap the trail. | Las trampas de púas van en el camino. Toca Spike Pit y luego toca el camino. | Spike Pit placed, or Next if crystals are short |
| 10 | placed-archer (battlefield) | Tap your Archer Tower. You can make it stronger, or sell it to build somewhere else. | Toca tu Torre de Arqueros. Puedes hacerla más fuerte o venderla para construir en otro lugar. | Its popup opens, then Next |
| 11 | defender-bar (bottom bar) | More defenders are here. Each one is good against different creatures. | Aquí hay más defensores. Cada uno es bueno contra criaturas diferentes. | Next |
| 12 | intel-button (bottom bar; skip if missing) | Tap Intel to see the creatures in this level and what beats them. | Toca Intel para ver las criaturas de este nivel y qué las vence. | Next |
| 13 | locks (left side) | Read words right to fill the Rift Locks. Full locks open the final wave. | Lee bien las palabras para llenar los Candados de la Grieta. Los candados llenos abren la ola final. | Next |
| 14 | hero-powers (top bar, with the volume slider in the same cutout if they sit together; otherwise powers only) | When these glow, tap them for a big boost. Turn the sound up or down here. | Cuando brillen, tócalos para un gran impulso. Sube o baja el sonido aquí. | Next |
| 15 | wave-button (top bar) | Ready? Tap here to send the first wave. Keep reading during the battle to earn more crystals. | ¿Listo? Toca aquí para enviar la primera ola. Sigue leyendo durante la batalla para ganar más cristales. | Wave 1 sent; the tutorial ends |

If the volume slider is not near the hero powers, drop "Turn the sound up or down here." from step 14 (card and voice) and its Spanish sentence.

7. REMOVE THE OLD WALKTHROUGH
- Remove WALKTHROUGH_STEPS, the small purple walkthrough card in BattleHUD, its Show/Hide Walkthrough button and the tutorial pulse rings. Leave SPANISH_WALKTHROUGH_STEPS in ellSpanish.ts if anything else uses it; otherwise remove it too.

8. HOUSEKEEPING
- Run npm run lint and npm run build and fix anything they report.
- docs/SESSION-LOG.md entry: "S-36: Level 1 spotlight tutorial with Leda voice; Basic Training removed from the student path; Teacher Mode starting level."
- In BUILD.md "Mr. Scott's decisions", replace the Nov 27 line "the guided walkthrough tutorial now runs inside Runner Basic Training ..." with: "World 1 Level 1 is the tutorial: dimmed screen, one spotlighted spot, Leda voice reading the same words as the card. Runner Basic Training is out of the student path; its code stays unused. Every student starts at World 1 Level 1; the teacher can open levels up to a chosen level in Teacher Mode. (Dec 1)" Also update the Nov 27 intro video note: the intro now plays the first time World 1 Level 1 starts.

Done when:
- A fresh device (cleared site data) shows no Basic Training anywhere. Start goes to the intro video, then World 1 Level 1 with step 1 spotlighted and spoken.
- All 15 steps run in order, each with the right spot bright and everything else dim, and taps outside the bright spot do nothing.
- Each step's voice matches its card word for word, never talks over a word reading, and stops when the next step opens.
- No creature moves before step 15. Wave 1 starts when the wave button is tapped in step 15.
- Skip tutorial asks Yes/No, then the battle plays normally. Restarting the level does not replay it. Replay tutorial in Settings does.
- Teacher Mode Starting level opens levels up to the one picked and never locks an open level.
- Everything fits at 1093 x 614. Spanish captions show under each step when turned on.
- Lint and build pass.
```

CLAUDE TESTS AFTER:
- Fresh profile in headless Chrome at 1366 x 768 and 1093 x 614: screenshot every step; check the cutout sits on the right target and the card never covers it.
- Click outside the cutout on each step and confirm nothing happens; confirm creature positions do not change before step 15.
- Check the 15 tts-cache clips exist, are Leda, and match the step text (listen to a sample).
- Saved progress with an old placement: those levels stay open. Teacher starting level opens the right set.
- Console clean. Balance Lab still runs.

---

## S-34: Rift Intel button beside Loadout, with a card for each creature

Status: tested by Mr. Scott (Dec 2: good)
Goes with: Mr. Scott's request, Dec 1 ("a thing like the loadout screen right beside it ... a card for each type"); CHECKLIST "Creature intel cards that fade audio by world"; ARSENAL.md section 2 (reading levels and audio fade, approved Nov 22)

Why: students win by matching towers to creatures, but nothing in the game tells them what each creature does. The card text is the reading: short in World 1, longer by World 3, per the ARSENAL.md grade ramp. Claude checked every fact on the cards against the Studio code at 2a13cec (CREATURES in src/data/level1.ts and the creature abilities in CanvasBattleEngine.ts).

```
Task S-34: add a Rift Intel button and creature cards. Do only this task.

Files to add or change:
- NEW src/data/intel.ts (card text below)
- NEW src/components/RiftIntelModal.tsx
- src/App.tsx (the button beside Loadout, open and close state, pause while open)
- A small exported helper so the card picture uses the same drawing code as the battlefield (for example drawCreaturePortrait(ctx, type, size) beside drawCreatureSprite in src/game/CanvasBattleEngine.ts). No new image files.
- docs/SESSION-LOG.md, and add this rule to "Mr. Scott's decisions" in BUILD.md: "Rift Intel button beside Loadout shows a card for every creature in the level (Dec 1). Card audio follows ARSENAL.md: Read all plus tap a word in Worlds 1 and 2, tap a word only in Worlds 3 and 4, no audio from World 5 on."

Leave alone: CREATURES stats, waves, balance, prices, the Loadout modal itself, speech checking, word lists, the Forge, voice fits, save data, the Balance Lab.

1. THE BUTTON
- In the bottom defender bar, put a button right beside the Loadout button, same size and shape. Label "Intel", icon ScanEye (lucide), rose colors (border-rose-400/75, bg-rose-950/55, text-rose-200).
- It shows in every battle, including levels where the Loadout button is hidden (then it sits where Loadout would be).
- Tooltip: "See the creatures in this level".

2. THE PANEL (RiftIntelModal)
- Same look and size as the Loadout modal, with a rose border. Escape, the X button and tapping outside close it.
- Opening it pauses the battle. Closing it un-pauses only if the battle was running when it opened.
- Header: small label "RIFT INTEL", title "Creatures in This Level", line "Tap a creature to read its card."
- When Spanish captions are on, add under the line: "Toca una criatura para leer su tarjeta."
- Below: a grid of tiles, one per creature type that appears in this level's waves (include bonus and Final Waves, on the current difficulty), in the order they first appear. Each tile: the creature picture (about 72 px) and its name. Bosses get a small gold "BOSS" tag.
- Tapping a tile opens that creature's card inside the same panel, with a "Back" button to the grid.

3. THE CARD
- Big picture (about 140 px), the name in large Lexend (or OpenDyslexic when chosen), then two parts with headings "What it does" and "What beats it", using the text from intel.ts exactly.
- Text is large and high contrast, Lexend or OpenDyslexic, same as Forge words.
- When Spanish captions are on, show the Spanish text from intel.ts under each English part, smaller, in cyan, like other Spanish captions.
- No defender pictures on the card. Defender names appear in the text only.

4. AUDIO (by the world of the current level: w1 = World 1, and so on)
- Worlds 1 and 2: a "Read all" button reads the English card text with sound.speakUI('intel-' + creature id, full text). Every English word is also a button: tap it to hear that word with sound.speakWord(word).
- Worlds 3 and 4: tap a word only. No Read all button.
- World 5 and up: no card audio (the teacher setting in S-35 will turn it back on).
- Tapping a word or Read all stops any card audio already playing. No narrator speaks when the panel opens.

5. THE CARD TEXT (put in src/data/intel.ts keyed by creature id; copy exactly)

wisp (Rift Wisp)
 Does: It is small and fast. It comes in big packs.
 Beats: Any tower can stop it.
 ES does: Es pequeño y rápido. Llega en grupos grandes.
 ES beats: Cualquier torre lo puede detener.

thornback (Thornback)
 Does: It is slow but tough. Thorns stop some arrows.
 Beats: Spike Pits and Golems hit it hard.
 ES does: Es lento pero fuerte. Sus espinas detienen algunas flechas.
 ES beats: Los Spike Pits y los Golems le hacen mucho daño.

bramble (Bramble Stalker)
 Does: It runs fast and hits hard. Frost does not slow it much.
 Beats: Use Ember Cannons and Archer Towers.
 ES does: Corre rápido y golpea fuerte. El hielo casi no lo frena.
 ES beats: Usa Ember Cannons y Archer Towers.

bat (Rift Bat)
 Does: It flies over the trail. Spike Pits and Golems can't reach it.
 Beats: Archer Towers shoot it down.
 ES does: Vuela sobre el camino. Los Spike Pits y los Golems no lo alcanzan.
 ES beats: Las Archer Towers lo derriban.

splitter (Rift Splitter)
 Does: When it falls, it makes two Wisps. Shock does not hurt it much.
 Beats: Ember Cannons burn it and the Wisps.
 ES does: Cuando cae, se convierte en dos Wisps. Los rayos casi no le hacen daño.
 ES beats: Los Ember Cannons lo queman a él y a los Wisps.

brute (Ironbark Brute)
 Does: It is big and slow. Bark armor blocks some harm.
 Beats: Hit it hard and often. A Meteor cuts through the bark.
 ES does: Es grande y lento. Su armadura de corteza bloquea parte del daño.
 ES beats: Golpéalo fuerte y seguido. Un Meteor atraviesa la corteza.

thornking (The Thornking)
 Does: The Thornking rules the woods. Bark armor guards it. Frost slows it just a bit.
 Beats: Build a long line of towers. Save a Meteor for the king.
 ES does: The Thornking gobierna el bosque. Una armadura de corteza lo protege. El hielo lo frena solo un poco.
 ES beats: Construye una larga fila de torres. Guarda un Meteor para el rey.

cinderimp (Cinder Imp)
 Does: Cinder Imps dash down the trail in fast swarms. Frost only slows them a little.
 Beats: Archer Towers and Tesla Spires catch them quickly.
 ES does: Los Cinder Imps corren por el camino en grupos rápidos. El hielo solo los frena un poco.
 ES beats: Las Archer Towers y las Tesla Spires los atrapan rápido.

shieldbearer (Shieldbearer)
 Does: Its huge shield blocks half of most tower damage. Arrows barely hurt it.
 Beats: The Rail Turret punches straight through the shield.
 ES does: Su gran escudo bloquea la mitad del daño de casi todas las torres. Las flechas casi no le hacen daño.
 ES beats: La Rail Turret atraviesa el escudo.

shrieker (Rift Shrieker)
 Does: Shriekers fly over the trail in armored shells. Spike Pits and Golems can't touch them.
 Beats: Rail Turrets pierce their armor, and Archers help.
 ES does: Los Shriekers vuelan sobre el camino con caparazones blindados. Los Spike Pits y los Golems no los alcanzan.
 ES beats: Las Rail Turrets atraviesan su armadura, y los Archers ayudan.

weaver (Forge Weaver)
 Does: The Weaver heals the creatures around it. It also gives them a short shield. Fire barely burns it.
 Beats: Take out the Weaver first with Rail Turrets.
 ES does: El Weaver cura a las criaturas a su alrededor. También les da un escudo corto. El fuego casi no lo quema.
 ES beats: Elimina primero al Weaver con Rail Turrets.

ironwarden (The Iron Warden)
 Does: The Iron Warden rules the Foundry. It shields nearby creatures and calls in Cinder Imps. Fire and frost barely hurt it.
 Beats: Rail Turrets pierce its armor. Keep fast towers ready for the Imps.
 ES does: The Iron Warden gobierna la Fundición. Protege a las criaturas cercanas y llama a Cinder Imps. El fuego y el hielo casi no le hacen daño.
 ES beats: Las Rail Turrets atraviesan su armadura. Ten torres rápidas listas para los Imps.

galewraith (Gale Wraith)
 Does: The Gale Wraith rides the wind. Every few seconds it dashes ahead in a burst of speed, but cold stops the dash. Shock and gravity barely hurt it.
 Beats: Chill it with a Frost Totem, because a cold Wraith cannot dash. Then burn it with Ember Cannons.
 ES does: The Gale Wraith viaja con el viento. Cada pocos segundos se lanza hacia adelante con mucha velocidad, pero el frío detiene el impulso. Los rayos y la gravedad casi no le hacen daño.
 ES beats: Enfríalo con un Frost Totem, porque un Wraith frío no puede lanzarse. Luego quémalo con Ember Cannons.

If any creature in CREATURES has no entry here, show its name and picture with the line "Intel coming soon." and log a console warning. Do not write new card text yourself.

6. HOUSEKEEPING
- Run npm run lint and npm run build. Fix anything they flag.
- Add a docs/SESSION-LOG.md entry.

DONE WHEN:
- An "Intel" button sits beside Loadout in every battle, W1-L1 through W3-L2, and shows on levels with no Loadout button.
- W1-L1 shows exactly two tiles: Rift Wisp and Thornback. W2-L5 shows seven, with BOSS on The Iron Warden.
- Each card shows the picture, name and the exact text above. Spanish lines show only when Spanish captions are on.
- Opening the panel during a wave freezes the battle; closing it resumes. Opening it while already paused leaves it paused after closing.
- W1 and W2 cards have Read all and tappable words. W3 cards have tappable words and no Read all.
- Escape, X and tapping outside all close the panel.
- Battle, Forge, speech checking, Loadout and save data work as before. Lint and build pass.
```

CLAUDE TESTS AFTER:
- Headless at 1366 x 768 and 1093 x 614: button present on all 12 levels, tile lists match each level's waves, panel pauses and resumes, no console errors.
- Card text in the build matches this prompt word for word (script compare against intel.ts).
- Reading check of the English card text against the ARSENAL.md grade targets.
- Mr. Scott checks by hand: Read all and tapped words play audio; pictures look like the battlefield creatures.

---

## S-35: Teacher setting "Read intel cards aloud"

Status: built (feddb6c). Setting works, but Read all used the robot voice; fixed by S-37
Goes with: ARSENAL.md section 2 item 4 (approved Nov 22); hard rule "Every word can be heard" (intel cards are the approved exception, and this setting keeps the read-aloud accommodation)

Why: students whose IEP lists read-aloud, or whose EB plan calls for it, must still get full audio on intel cards in every world.

```
Task S-35: add the teacher setting "Read intel cards aloud". Do only this task.

Files to change: the settings type and default settings (where spokenRunes or other teacher-only settings live), src/components/SettingsModal.tsx (teacher mode section only), src/components/RiftIntelModal.tsx (audio rule only), docs/SESSION-LOG.md, BUILD.md decisions.
Leave alone: card text, the Intel button, pause behavior, speech checking, words, balance, save data format other than adding this one setting.

1. Add a boolean setting readIntelAloud, default false, saved with the other settings. Old saves without it load as false.
2. In Settings, teacher mode only (behind the teacher lock), add a toggle:
   Label: "Read intel cards aloud"
   Help line: "For students with read-aloud on their IEP or EB plan. Intel cards keep Read all and tap-a-word in every world."
   Spanish help line (when Spanish captions are on): "Para estudiantes con lectura en voz alta en su IEP o plan EB. Las tarjetas de Intel mantienen Leer todo y tocar una palabra en todos los mundos."
3. In RiftIntelModal: when readIntelAloud is true, every world gets Read all plus tap-a-word. When false, keep the S-34 rule (Worlds 1 and 2 both, Worlds 3 and 4 tap only, World 5 and up none).
4. Students cannot see or change this toggle outside teacher mode.
5. Add to "Mr. Scott's decisions" in BUILD.md: "Teacher setting Read intel cards aloud, off by default, gives full card audio in every world (accommodation)."
6. Run npm run lint and npm run build. Add a docs/SESSION-LOG.md entry.

DONE WHEN:
- The toggle shows only in teacher mode and is off on a fresh save and an old save.
- With it on, a W3 card shows Read all. With it off, a W3 card shows no Read all but words still tap to speak.
- Everything from S-34 still works. Lint and build pass.
```

CLAUDE TESTS AFTER:
- Toggle hidden for students, present in teacher mode, default off, saved across reload; W3 card Read all appears only when on.

---

## S-33: The wave button says which wave, in plain words

Status: cancelled (Nov 30). Mr. Scott ran it in AI Studio, did not sync, and undid it: he likes the old button font and look. What he wanted was the level shown on screen so Claude can tell which level a screenshot is from. Do not run.
Goes with: Mr. Scott's request, Nov 30 ("add the wave somewhere on the screen")

Why: between waves the top bar button reads "W2 · 8w Send now". Students will not know that W2 means Wave 2 or that 8w means 8 more words before it starts, and there is no total, so nobody knows how far into the level they are. During a wave it reads "Wave 3" with no total. Claude read this in src/components/BattleHUD.tsx at 8656304.

```
Task S-33: show the wave number and total in plain words on the top bar. Do only this task.

File to change: src/components/BattleHUD.tsx (the wave button and the in-wave wave label only), plus docs/SESSION-LOG.md.
Leave alone: wave timing, wordsUntilWave, Send now behavior, the Finish button, bonus waves logic, speech, words, balance, save data.

1. Use the HUD snapshot's totalWaves for the total. If totalWaves does not count the Final Wave, add 1 so the Final Wave is the last number (a level with 5 waves plus the Final Wave shows "of 6").
2. Between waves (build or between phase), the button text becomes:
   Normal wave: "Wave 2 of 6 · 8 words" then "Send now" as today.
   Last word before the wave: "Build first! Wave 2 of 6 · 1 word".
   Final Wave next: "Final Wave · 8 words".
   Bonus: "Bonus 1 of 3 · 8 words".
   Use "word" when the number is 1, "words" otherwise.
3. During a wave the label becomes "Wave 3 of 6" (Final Wave and Bonus labels stay as they are, with "of" in place of "/").
4. The top bar must still fit on one line at 1093 x 614 (Chromebook at 125% zoom) and 1366 x 768. If it does not fit at 1093 wide, use "Wave 2/6 · 8 words" at that width only.
5. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-33: wave button shows Wave X of Y and words in plain words."
```

Done when (Mr. Scott checks, after syncing):
1. Before Wave 1 the button reads "Wave 1 of ..." with the right total for that level.
2. During a wave the top bar shows "Wave 2 of ..." (or whichever wave is running).
3. On a Chromebook the top bar still fits on one line.

CLAUDE TESTS AFTER:
- Diff touches only BattleHUD.tsx wave text and the log.
- Screenshot the top bar at 1093 x 614 and 1366 x 768.

---

## S-32: Rift Locks start empty every time a level starts

Status: tested (code read, Dec 2; built 2a13cec)
Goes with: CHECKLIST Step 5f (Mr. Scott's request, Nov 30)

Why: Rift Locks are saved per level on the device, and starting a level does not reset them. The lock bonus pays only when a lock goes from open to filled, so a replay earns no bonus. Claude confirmed this by reading the Studio code at 8656304 (not by playing it). Mr. Scott first asked for a reset after a loss, then chose a reset on every start. Only this version should be built.

```
S-32: Rift Locks start empty every time a level starts

PASTE INTO AI STUDIO:
Why: Rift Locks stay saved on the device, so on a replay the student cannot earn the lock bonus again.

This replaces any earlier S-32 rule that reset locks only after a loss. If that rule was already built, remove its win or loss check and any matching line in BUILD.md.

Change only src/App.tsx, plus BUILD.md and docs/SESSION-LOG.md.

1. In src/App.tsx, in the effect that creates the new BattleEngine for a battle, before the engine's starting lock state is worked out: for every campaign level (not placement), call clearPatternLocks(progressRef.current, undefined, lv.id). Do this every time, whether the last attempt was a win, a loss, unfinished, or there was no earlier attempt. Put the result in progressRef.current and pass it to setProgress.
2. Use this up-to-date progress (progressRef.current) in the getPatternLocks call that sets engine.setLocksReady, so the engine and the lock bar both start with open locks.

Rules:
- Reset only the locks for the level being started. Do not change other levels' locks, progress.patterns (overall reading history), totalForged, battles, stars or wins.
- Do not clear anything when a battle ends. The results screen and Teacher Note must still show the locks from that attempt.
- Locks must not reset during a battle that is still running, including between waves, when paused, or during bonus waves.
- Do not change the lock bonus amount, lock requirements, balance numbers or Teacher Mode tools.

Run npm run lint and npm run build and fix anything they report. Add to "Mr. Scott's decisions" in BUILD.md: "Rift Locks start empty every time a level is started or restarted, so the lock bonus can be earned again. (Nov 30)" Add a docs/SESSION-LOG.md entry: "S-32: Rift Locks reset every time a level starts."
```

Done when (Mr. Scott checks, then syncs):
1. Fill a lock and lose. The results screen still shows the lock progress. Press Play Again: the locks are empty.
2. Fill a lock again: the +100 crystal bonus pays.
3. Fill a lock, leave before the battle ends, start that level again: the locks are empty.
4. Replay a level already won: the locks are empty.
5. In one battle, pause and play into the next wave: filled locks stay filled.

The title screen may still show the last locks until the level starts.

CLAUDE TESTS AFTER:
- Only src/App.tsx, BUILD.md and the Studio session log changed; lint and build pass.
- Seed saved filled locks on two levels, start one: only that level's locks clear, and progress.patterns, battles, stars and wins are unchanged.
- Opening Settings or other overlays during a battle does not reset the locks.

---

## S-31: Speak mode catches wrong vowels Azure is sure about

Status: tested (8656304, Nov 30; replay of both fixtures matches Claude's test exactly)
Goes with: Test 23 (Mr. Scott's mic test after S-29, Nov 30), problem 1

Why: After S-29, Mr. Scott's second test showed that vowel mistakes between neighbors still pass: peg read as "pig" (twice), beg as "big" and "bag", rip as "rep", mix as "max" and "mex". In each, Azure's first vowel guess was the wrong vowel at 95 or higher, and the right vowel was weak (under 80) or not near the top. The game let them through because Azure's overall score for the vowel stayed above 60. The same test turned away a correct "net" where Azure could not split short e from short a (a 100, e 95). Claude replayed both of his test files (116 tries) with this change: all 7 vowel misreads now miss, the correct "net" passes, and nothing else changes, in plain, grace and Spanish L1 modes. Reading call (Claude): a short vowel is the heart of a CVC word, so a confident wrong vowel must fail. Vowels after j, ch, sh and y are left alone, because those sounds pull the vowel forward in Azure's ear (a correct "jut" looked like "jet").

```
S-31: Speak mode catches wrong vowels Azure is sure about

PASTE INTO AI STUDIO:
Change only src/lib/speech.ts, plus BUILD.md and docs/SESSION-LOG.md. Make exactly these changes inside scoreAzureWord.

1. Just before the line "const vowelPass =", add:
     const vowelCands = bestList.filter((b) => VOWELS.includes(b.p));
     const targetCand = vowelCands.find((b) => ok.includes(b.p));
     const targetCandScore = targetCand ? targetCand.score || 0 : 0;
     const targetRank = targetCand ? vowelCands.indexOf(targetCand) : 99;
     const prevSound = vi > 0 ? ph[vi - 1].p : '';
     const palatalBefore = ['dʒ', 'tʃ', 'ʃ', 'j', 'ʒ'].includes(prevSound);
     const sureOtherVowel =
       !isRune && !offGuess && topOther && !relaxedShortIOK && !spanishShortIOK && !palatalBefore &&
       (bestList[0]?.score || 0) >= 95 &&
       (targetCandScore < 80 || targetRank >= 2);
     const closeSecond = !isRune && !offGuess && topOther && targetRank === 1 && targetCandScore >= 90;

2. Change the vowelPass statement so it reads:
     const vowelPass =
       !heardDroppedSilentE &&
       !sureOtherVowel &&
       (offGuess
         ? topOK || runeSecondOK || spanishShortIOK
         : spanishShortIOK ||
           (topOK && vs >= 10) ||
           relaxedShortIOK ||
           (vs >= vowelMin && !(topOther && vs < vowelClearMiss && !closeSecond)));
   Keep every other part of that statement exactly as it is now.

3. A sureOtherVowel miss uses the existing vowel_swap diagnostic branch (it already runs when vowelPass is false), so the readout shows the vowel Azure heard. No new diagnostic kind.

The numbers 95, 80 and 90 are fixed. Voice fits, Mic Grace and voice profiles do not change them, but a vowel a student's saved voice profile allows still counts as right (it is in ok).

Leave everything else alone: the S-29 consonant swap rule and glitch redo, S-30 voice fit changes, digraph rules, silent e rule, nasal rules, rune rules, SPEECH_SCORE_CONFIG numbers, Chrome fallback, Mic Grace, Spanish L1 fit, tap mode, crystals and save data.

4. Add to the Mr. Scott's decisions list in BUILD.md: "Speak mode fails a short vowel word when Azure's first vowel guess is a different vowel at 95 or higher and the right vowel scores under 80 or is not in its top two, unless the vowel follows j, ch, sh or y. When the right vowel is a close second (90 or higher), it is not called a swap. (Claude, Nov 30, from Mr. Scott's second mic test)"
5. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-31: sure wrong vowel check in speech.ts."
```

Done when (Mr. Scott checks, after syncing, Speak mode on, Level 3):
1. Read "peg" as "pig", "beg" as "bag", "rip" as "rep", "mix" as "max". Each one misses.
2. Read every Level 3 word correctly once. Nothing misses.
3. Read a few Level 2 short u words correctly, including "jut" and "jub". They pass.

CLAUDE TESTS AFTER:
- The diff touches only scoreAzureWord, BUILD.md and the session log.
- Replay both fixtures (mic-fixtures/2026-11-30.json and 2026-12-01.json) with mic_replay.mts in plain, grace and Spanish modes. Expected: the 7 vowel misreads in 2026-12-01 miss, the 00:00:37 "net" passes, nothing else changes.

---

## S-29: Speak mode catches wrong consonants; Azure glitches get a free redo

Status: built (e063468; Claude checked Nov 30: only listed files, lint and build pass, replay of 78 tries matches expected in plain, grace and Spanish L1 modes; mic-test.html rebuilt; Mr. Scott's mic check pending)
Goes with: Test 22 (Mr. Scott's mic test, Nov 30), problems 1 and 3

Why: In Mr. Scott's mic test he misread Level 3 words on purpose and nearly all passed. Every one had the right vowel and a wrong consonant (let read as "led", dig as "big", pin as "pim"). Azure heard the wrong sound clearly (for "let" it rated d at 100 and t at 22), but the game checks consonants only with a floor of 8 and an average of 35, so the word passed. Claude replayed all 78 of his tries through the game's own scoring code with this change: it catches 10 of his planted errors, still accepts every good reading in the file, and also fixes three good readings that were turned away. Reading call (Claude): a decoding game must catch a wrong consonant as surely as a wrong vowel, but only when Azure is confident, so accents and soft final sounds still pass.

```
S-29: Speak mode catches wrong consonants; Azure glitches get a free redo

PASTE INTO AI STUDIO:
Change only src/lib/speech.ts, plus BUILD.md and docs/SESSION-LOG.md. Make exactly these four changes inside scoreAzureWord and the Azure result handling. Copy the code as written.

1. Vowel guess ignores a consonant in first place. In scoreAzureWord, replace these two lines:
     const bestList = Array.isArray(v.best) ? v.best : [];
     const top = bestList[0]?.p || null;
   with:
     const rawBest = Array.isArray(v.best) ? v.best : [];
     const vowelOnlyBest = rawBest.filter((b) => VOWELS.includes(b.p));
     const bestList = rawBest[0] && !VOWELS.includes(rawBest[0].p) && vowelOnlyBest.length ? vowelOnlyBest : rawBest;
     const top = bestList[0]?.p || null;
   (Why: a "y" glide at the start made Azure's first guess for the vowel "j", so a correct "mib" failed.)

2. Consonant swap check. Just after the line "const NASAL = ['m', 'n', 'ŋ'];" add:
     const CONS_PLAIN: Record<string, string> = {
       b: 'b', d: 'd', f: 'f', g: 'g', h: 'h', j: 'y', k: 'k', l: 'l', m: 'm', n: 'n', p: 'p', s: 's', t: 't',
       v: 'v', w: 'w', z: 'z', ɹ: 'r', ŋ: 'ng', ʃ: 'sh', tʃ: 'ch', dʒ: 'j', θ: 'th', ð: 'th', ʒ: 'zh',
     };
   Then in scoreAzureWord replace the line:
     const consPass = avg >= consAvgMin && consEachOK && !digraphSwapMiss;
   with:
     const CONS_SAME: Record<string, string[]> = spanishL1
       ? { z: ['z', 's'], dʒ: ['dʒ', 'tʃ'], v: ['v', 'b'], b: ['b', 'v'], ð: ['ð', 'd'], d: ['d', 'ð'] }
       : { z: ['z', 's'], dʒ: ['dʒ', 'tʃ'] };
     let consSwap: { want: string; heard: string; score: number } | null = null;
     for (let ci = 0; ci < consPh.length; ci++) {
       const cp = consPh[ci];
       if (cp.p === 'ʃ' || cp.p === 'tʃ') continue;
       const nb = Array.isArray(cp.best) ? cp.best : [];
       const t1 = nb[0];
       if (!t1 || VOWELS.includes(t1.p)) continue;
       const same = CONS_SAME[cp.p] || [cp.p];
       if (same.includes(t1.p)) continue;
       const selfInList = nb.find((b) => same.includes(b.p));
       if ((t1.score || 0) >= 85 && (cp.score || 0) < 60 && !(selfInList && (selfInList.score || 0) >= 60)) {
         consSwap = { want: cp.p, heard: t1.p, score: Math.round(cp.score || 0) };
         break;
       }
     }
     const consPass = avg >= consAvgMin && consEachOK && !digraphSwapMiss && !consSwap;
   In the diagnostic chain, add this branch right after the "} else if (digraphSwapMiss) {" branch and before "} else if (!vowelPass) {":
     } else if (consSwap && vowelPass) {
       diagnostic = {
         kind: 'consonant',
         expected: CONS_PLAIN[consSwap.want] || consSwap.want,
         heard: CONS_PLAIN[consSwap.heard] || consSwap.heard,
         score: consSwap.score,
         usedGrace: graceActive,
         usedProfile: Boolean(activeProfile || usedSpanishL1),
         observed: primaryObserved,
       };
   In the note line, put this right after ${digraphDetail}:
     ${consSwap ? `, swap ${CONS_PLAIN[consSwap.want] || consSwap.want}>${CONS_PLAIN[consSwap.heard] || consSwap.heard}` : ''}
   The numbers 85 and 60 are fixed. Voice fits, Mic Grace and voice profiles do not change them.

3. Glitch flag. In scoreAzureWord, just before "const nasalSchwa =", add:
     const tops = ph.map((p) => (Array.isArray(p.best) && p.best[0] ? p.best[0].p : ''));
     const sameTopEverywhere = ph.length >= 2 && tops[0] !== '' && tops.every((x) => x === tops[0]) && !ph.some((p) => p.p === tops[0]);
     const simpleWord = /^[a-z]+$/.test(targetCleanLower) && !/(sh|ch|th|wh|ck|ng|qu|ll|ss|ff|zz|ee|oo|ea|ai|oa|e$)/.test(targetCleanLower);
     const expectedSounds = simpleWord ? targetCleanLower.length + (targetCleanLower.match(/x/g) || []).length : 0;
     const glitchRedo = (sameTopEverywhere && Math.round(w.accuracy || 0) < 50) || (simpleWord && ph.length < expectedSounds);
   Add glitchRedo?: boolean to the return type next to alignmentDrop, and return glitchRedo next to alignmentDrop.

4. Glitch gets a free redo. In the Azure result handling (where scoreAzureWord's result is used, near the "aligner glitch" branch), add a new branch right after the spanishSBlendMatch branch and before the "scored.outcome === 'nothing'" branch:
     } else if (scored.glitchRedo) {
       finish({
         outcome: 'again',
         engine: 'azure',
         heard: heardText,
         note: `azure glitch (${scored.note})`,
       });
   This must never turn into a pass, and never into a miss. Leave the existing alignmentDrop branches as they are.

Leave everything else alone: vowel rules, digraph rules, the soft final sound rule, SPEECH_SCORE_CONFIG numbers, Chrome fallback, warm mic and pre-roll, Mic Grace, voice profiles, word voice fits, Spanish L1 fit, noSpeak runes, tap mode, crystals and save data.

5. Add to the Mr. Scott's decisions list in BUILD.md: "Speak mode fails a word when Azure clearly hears a different consonant (its first guess 85 or higher, the right sound under 60 and not a close second at 60 or higher). s and z, and ch and j, count as the same; in Spanish L1 mode b and v, and d and th, also count as the same. When Azure returns noise (every sound guessed the same) or loses part of a simple word, the student gets a free redo. (Claude, Nov 30, from Mr. Scott's mic test)"
6. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-29: consonant swap check and Azure glitch redo in speech.ts."
```

Done when (Mr. Scott checks, after syncing, Speak mode on):
1. Level 3: read "let" as "led", "dig" as "big", "pin" as "pim". Each one misses.
2. Level 3: read every word correctly once. Nothing misses that passed before.
3. Level 1 and 2: read the words correctly. Same results as your test today.
4. Test mode readout on a consonant miss shows "swap" with the two sounds, for example "swap t>d".

CLAUDE TESTS AFTER:
- The diff touches only speech.ts, BUILD.md and the session log.
- Replay all 78 tries in tools/studio-tests/mic-fixtures/2026-11-30.json through the new scoreAzureWord with tools/studio-tests/mic_replay.mts. Expected: 10 planted errors now miss, mib (9:12 pm) passes, map (7:55 pm) and mub (9:21 pm) give a free redo, every other good reading still passes, in plain, grace and Spanish L1 modes.
- Rebuild mic-test.html (tools/mic-test/build.mjs) so the test page uses the new code.

---

## S-30: Voice fits can never switch the checker off; consonant misses never open Voice Check

Status: tested (24a1063, Nov 30; diff checked; a fit saved for "map" no longer accepts "map" text)
Goes with: Test 22, problem 2

Why: When a student saves a word fit in Voice Check after an Azure miss, the game saves the text Azure "heard". With Azure, that text is always the target word itself (Azure scores against the word; it never writes down what was said). From then on every reading of that word passes, right or wrong, because Azure's text always matches. Mr. Scott decided voice fits stay on (Nov 29); this keeps them on and closes the hole. Also, a consonant swap from S-29 should not count toward Voice Check, since Voice Check tunes vowels and a fit saved there would loosen the vowel for no reason.

```
S-30: Voice fits can never switch the checker off; consonant misses never open Voice Check

PASTE INTO AI STUDIO:
Change only src/lib/speech.ts and src/components/RuneForgePanel.tsx, plus BUILD.md and docs/SESSION-LOG.md.
1. In src/lib/speech.ts, in saveWordVoiceOverride, after "const tokens = normTokens(heardText).filter((t) => t.length >= 2);" drop any token equal to the word itself: filter out t === key. If no tokens and no heardIpa are left, return null as today.
2. In matchesWordVoiceOverride, skip any accepted token equal to the target word (lowercase), so fits saved before this change stop matching everything. The heardIpa match stays.
3. In matchesWordVoiceOverride, add a fourth optional parameter diagnosticKind?: string. If it is 'consonant', return null. In the Azure result handling, pass scored.diagnostic?.kind as that argument where learnedWordMatch is computed.
4. In src/components/RuneForgePanel.tsx, where a spoken miss adds to spokenMissCountRef.current[pat], also skip the count when res.diagnostic?.kind === 'consonant' (same as rune misses today). The miss still shows normal feedback and retry and counts in stats.
5. Leave everything else alone: Voice Check, Mic Grace, voice profiles, Spanish L1 fit, the S-29 rules, tap mode, crystals, save data.
6. Add to the Mr. Scott's decisions list in BUILD.md: "A word voice fit never accepts the target word's own text, so it can widen the checker for a student's voice but never switch it off. Consonant swap misses do not count toward Voice Check. (Claude, Nov 30)"
7. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-30: word voice fits cannot accept everything; consonant misses skip Voice Check."
```

Done when (Mr. Scott checks, after syncing):
1. Miss a short a word three times on the vowel ("map" as "mop"): Voice Check still opens.
2. Miss "let" three times as "led": Voice Check does not open.
3. In Voice Check, save a word fit for "map". Then read "map" as "mad": it still misses.

CLAUDE TESTS AFTER:
- The diff touches only the listed functions.
- Unit check: saveWordVoiceOverride('map', 'map', 'æ') stores no "map" token; matchesWordVoiceOverride('map', ['map']) returns null.

---

## S-27: New creature health for every built level (balance numbers only)

Status: tested (fa2ca86; Claude checked the diff, Nov 30: only the 12 balance lines and two docs; Lab run matches the sweep; Mr. Scott's playtests played as expected)
Goes with: CHECKLIST Step 8 (rebalance); docs/BALANCE-RESULTS.md "Run after S-26" and "Sweep, Nov 30"

Why: the S-26 run showed most random plans winning on Hard and Expert in Worlds 1 and 2 (up to 100%), while W3-L1 Hard could not be won (Mr. Scott lost about 7 times; the Lab won 0% of random plans). The old health cuts (0.25 to 0.45) were set for the weaker robot before S-23. Claude ran the Lab's own code headlessly on every graded cell, two seeds each, and picked the creature health (balance) that puts each cell near its tries-to-win target while the robot's best plans still win (Easy and Normal 100%, Hard and Expert 90% or more). Data only: no waves, creatures, defenders or costs change. W3-L2 Expert stays 0.43 (Mr. Scott's Expert reference). Start crystals stay as they are.

```
Task S-27: set new creature health numbers for every built level. Do only this task.

File to change: src/data/level1.ts (only the balance lines named below), plus docs/SESSION-LOG.md and BUILD.md (decisions list only).
Leave alone: every other field in every level (startCrystals, waves, words, runes, defenders, anchor, maps), creatures, defenders, costs, difficulty settings, the Balance Lab code, speech, voices, Spanish supports, save data.

1. Set each level's balance line to exactly these numbers (easy, normal, hard, expert):
   W1-L1 Thornwood Edge: it has no balance line today. Add one right after its startCrystals line:
     balance: { easy: 0.70, normal: 1.0, hard: 0.80, expert: 1.05 },
   W1-L2 Bramble Crossing: balance: { easy: 0.60, normal: 0.95, hard: 0.60, expert: 0.90 },
   W1-L3 Hollow Bridge: balance: { easy: 0.50, normal: 0.75, hard: 0.65, expert: 0.70 },
   W1-L4 Sunless Ruins: balance: { easy: 0.55, normal: 0.75, hard: 0.50, expert: 0.65 },
   W1-L5 Thornking's Heart: balance: { easy: 0.60, normal: 0.70, hard: 0.50, expert: 0.55 },
   W2-L1 Ashgate Outpost: balance: { easy: 0.50, normal: 0.60, hard: 0.50, expert: 0.55 },
   W2-L2 Smelter Causeway: balance: { easy: 0.20, normal: 0.45, hard: 0.35, expert: 0.50 },
   W2-L3 Ironrift Crossing: balance: { easy: 0.45, normal: 0.50, hard: 0.45, expert: 0.55 },
   W2-L4 Crucible Bastion: balance: { easy: 0.35, normal: 0.37, hard: 0.30, expert: 0.40 },
   W2-L5 The Furnace Core: balance: { easy: 0.40, normal: 0.45, hard: 0.30, expert: 0.35 },
   W3-L1 Dawnbreak Terrace: balance: { easy: 0.35, normal: 0.48, hard: 0.30, expert: 0.40 },
   W3-L2 Stonewatch Pass: today it copies W3-L1's balance (balance: W3_LEVEL1.balance ? { ...W3_LEVEL1.balance } : undefined). Replace that line with its own:
     balance: { easy: 0.20, normal: 0.35, hard: 0.30, expert: 0.43 },
2. Change nothing else. The Lab and the game both read these lines, so no other file needs a change.
3. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-27: new balance numbers for W1-L1 to W3-L2 from Claude's Lab sweep." Add to the Mr. Scott's decisions list in BUILD.md: "Level balance is set from the Lab so each difficulty matches its tries-to-win target: Easy 1 to 2 tries, Normal 2 to 3, Hard 3 to 5, Expert 8 to 12, while a good plan still wins. W3-L2 Expert stays the Expert reference. (Nov 30)"
```

Done when (Mr. Scott checks, after syncing):
1. Play W1-L1 on Easy: it should feel easy.
2. Play W3-L1 on Hard: it should be beatable in a few tries.
3. Play one World 2 level on Expert: you should not win it without a loss on your first try.

CLAUDE TESTS AFTER:
- The diff changes only the 12 balance lines (11 edited, 1 added) and the two docs.
- Run the Lab (All levels, Ramp) after S-28 and compare with the sweep.

---

## S-28: Lab aims at tries-to-win, with targets measured from Mr. Scott's games

Status: tested (abb7e51; Claude checked, Nov 30: only listed files, sim.ts and bot.ts untouched, grades match; Lab suggestion estimates are not reliable, see BALANCE-RESULTS.md)
Goes with: docs/BALANCE-RESULTS.md "Calibrating any plan wins"

Why: S-26's "any plan wins" targets were guesses. Mr. Scott's own games now calibrate them: W3-L2 Expert took him 10 to 12 tries and the Lab's random plans win 22%; W1-L4 Hard and W2-L5 Expert he won on his first try (Lab 96% and 79%); W3-L1 Hard he never won (Lab 0%). Fitting those gives new targets for his tries table. The Lab's suggestions should also aim at this number (how many tries a student needs), since that is the feel Mr. Scott asked for. Builder Mode Lab only.

```
Task S-28: update the Balance Lab's "any plan wins" targets and aim suggestions at them. Do only this task.

Files to change: src/balance/labTypes.ts, src/balance/labRunner.ts, src/components/BalanceLabScreen.tsx (text only if needed), docs/SESSION-LOG.md, BUILD.md (decisions list only).
Leave alone: src/balance/sim.ts, src/balance/bot.ts, level data, and everything the game uses. "W1-L1 (old)" grading works exactly as now.

1. In labTypes.ts ANY_PLAN_WIN_TARGETS, set (top is W1-L1, bottom is W8-L5; tolerances unchanged):
   easy: top 95, bottom 80. normal: top 65, bottom 50. hard: top 50, bottom 36. expert: top 27, bottom 21.
2. Change ANY_PLAN_SUMMARY_LINE to:
   "Any plan wins (random plans that win; W1-L1 to W8-L5): Easy 95 to 80% | Normal 65 to 50% | Hard 50 to 36% | Expert 27 to 21% (about 1 to 2, 2 to 3, 3 to 5 and 8 to 12 tries)"
3. Suggestions in Ramp mode aim at the any-plan target instead of the Anchor ramp:
   - Make a suggestion for a target cell when its any-plan grade is red, or its best plans win under 90%.
   - "Easier than target" means the probe's report.winRateRandom is above the any-plan target and its best plans win 90% or more. Anything else is harder.
   - Distance to target is the any-plan gap in points, plus 100 when best plans win under 90%.
   - Keep the same search steps and bounds (startCrystals 1x to 2x, balance 0.10 to 1.20). Notes say "any plan wins target".
4. The Anchor ramp grade stays in the table and the target lines exactly as now, as a second check. It no longer drives suggestions.
5. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-28: any plan wins targets calibrated from Mr. Scott's games; suggestions aim at them." Add to the Mr. Scott's decisions list in BUILD.md: "Tries to win is the main balance target. The Lab's any plan wins targets come from Mr. Scott's own games: Easy 95 to 80%, Normal 65 to 50%, Hard 50 to 36%, Expert 27 to 21%. (Nov 30)"
```

Done when (Mr. Scott checks, after syncing):
1. Balance Lab, Ramp: the header shows "Easy 95 to 80% | Normal 65 to 50% | Hard 50 to 36% | Expert 27 to 21%".
2. Run All levels and paste Copy results to Claude.

CLAUDE TESTS AFTER:
- Only the listed files changed; sim.ts and bot.ts untouched.
- Grades match tools/studio-tests/regrade_ramp.py with the new table, and each cell matches the Nov 30 sweep at the S-27 numbers.

---

## S-26: Lab grades every level on the difficulty ramp and reports "any plan wins"

Status: tested (db8d5a7; Lab run pasted Nov 30; 45 of 48 grades match regrade_ramp.py, the other 3 sit on a grade edge where the Lab uses unrounded Anchor, so the Lab is right)
Goes with: CHECKLIST Step 8 (Lab targets); docs/BALANCE-RESULTS.md ("Losing is part of the fun" and the difficulty ramp, both OK'd by Mr. Scott Nov 29)

Why: today the Lab compares every level to W1-L1, so a later level that is harder on purpose shows red. The ramp gives each level its own target: a little harder each level, each new world starting a bit easier than the last world's final level. The Lab also only grades the robot's best plans (a student who has figured the level out). Mr. Scott wants students to lose some first tries, so the Lab adds a second number: the share of the robot's random plans that win, as a stand-in for a first try. Measurement call (Claude): use the random plans only (bot.ts winRateRandom). The refined plans are small tweaks of the best plans and would make first tries look too easy. This changes only the Builder Mode Balance Lab.

```
Task S-26: grade the Balance Lab on the difficulty ramp and report "any plan wins". Do only this task.

Files to change: src/balance/labTypes.ts, src/balance/labRunner.ts, src/components/BalanceLabScreen.tsx, docs/SESSION-LOG.md, BUILD.md (decisions list only).
Leave alone: src/balance/sim.ts, src/balance/bot.ts, and everything the game uses (CanvasBattleEngine.ts, RuneForgePanel.tsx, App.tsx, level data, creatures, defenders, costs, balance numbers, waves, words, speech, voices, Spanish supports, difficulty settings, save data). Both robots must play exactly as now.

1. Grading setting. Add a Lab setting "Grade against" next to "Robot", with "Ramp" (default) and "W1-L1 (old)". "W1-L1 (old)" must work and print exactly as now, Expert ceiling included. Steps 2 to 6 apply to Ramp only. In Ramp mode skip the W1-L1 calibration run.

2. Ramp targets. In labTypes.ts add getRampTarget(levelId, difficulty). World number w comes from the level's worldId ('w3' is 3), level number n from level.num. Best-plan Anchor target, in percent:
   Easy: 95 on every level.
   Normal: 95 - 0.5*(n-1) - 0.5*(w-1).
   Hard: 92 - 1.5*(n-1) - 1.5*(w-1).
   Expert: 86 - 1.5*(n-1) - 1.5*(w-1), then kept between 70 and 85.
   Check numbers: W1-L1 Hard 92, W1-L5 Hard 86, W2-L5 Expert 78.5, W3-L2 Expert 81.5, W1-L1 Expert 85.

3. Ramp grade for each target cell (Easy at 40%, Normal at 60%, Hard at 80%, Expert at 100%), using the cell's winRate and anchorPct as today:
   Red "Too hard" if winRate is under 90%.
   Otherwise compare anchorPct to the ramp target: Green within 5 points; Yellow within 10; Red beyond 10. Yellow and Red are labeled "Too hard" when Anchor is below the target and "Too easy" when above.
   In Ramp mode there is no separate Expert ceiling check (the ramp replaces it).

4. Any plan wins. Add anyPlanWinRate to LabCellResult, set from report.winRateRandom in buildLabCell. Give each target cell a second grade against this per-difficulty table (put it in labTypes.ts as one table so it can be changed later):
   Easy: top 90%, bottom 75%. Normal: top 60%, bottom 40%. Hard: top 30%, bottom 15%. Expert: top 10%, bottom 2%.
   Level index i = 5*(w-1) + (n-1), from 0 (W1-L1) to 39 (W8-L5). Target = top - (top - bottom) * i / 39.
   Green within 10 points of the target (Expert: within 4); Yellow within 20 (Expert: within 8); Red beyond. Label "Too hard" when below, "Too easy" when above.
   This grade is report only. It does not change suggestions.

5. Suggestions in Ramp mode. Red ramp cells get suggestions as today, aimed at the ramp target instead of W1-L1: a result counts as "easier than target" when winRate is 90% or more and anchorPct is above the ramp target; anything else counts as harder. Distance to target is the Anchor gap in points, plus 100 when winRate is under 90%. Keep the same search steps and the same bounds (startCrystals 1x to 2x, balance 0.10 to 1.20). Notes say "ramp" instead of "W1-L1 green band".

6. Copy results text in Ramp mode:
   Header lines: "Robot: ..." as now, then "Grading: Ramp", then
   "Ramp (best plans, Anchor left): Easy 95 | Normal 95, -0.5 per level and per world | Hard 92, -1.5 per level and per world | Expert 86, -1.5 per level and per world, kept 70 to 85"
   "Any plan wins (random plans that win; W1-L1 to W8-L5): Easy 90 to 75% | Normal 60 to 40% | Hard 30 to 15% | Expert 10 to 2%"
   "Markers: first [G/Y/R] is the ramp (G within 5 pts, Y within 10, R beyond or wins under 90%); second is any plan wins"
   Remove the "W1-L1 targets" and "Expert ceiling" lines in Ramp mode only.
   Widen each column to 34 characters. Target cells print like this:
   "100%W / 78%A [G] any 6% [G]"
   Non-target cells print as now.
   Under each level's table add one line per difficulty with the targets and grades, for example:
   "  Expert target 81.5% Anchor (got 78%, G) | any plan wins target 8.4% (got 6%, G)"
   Round targets to one decimal.

7. Lab screen: in Ramp mode, the legend says "Green: within 5 pts of the ramp", "Yellow: within 10 pts", "Red: beyond 10 pts or wins under 90%", and the W1-L1 targets strip is replaced by the ramp and any-plan lines from step 6. Each target cell shows its any-plan number and color under its main number.

8. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-26: Lab grades on the difficulty ramp; reports any plan wins." Add to the Mr. Scott's decisions list in BUILD.md: "The Balance Lab grades every level on the difficulty ramp, not against W1-L1: a little harder each level, each new world a bit easier than the last world's final level. Every Expert level stays about as hard as W3-L2 Expert (Anchor 70 to 85%). (Nov 29)" and "Losing is part of the fun. The Lab reports the share of random plans that win as a stand-in for a student's first try. Targets: Easy 90 to 75%, Normal 60 to 40%, Hard 30 to 15%, Expert 10 to 2%, from World 1 to World 8. (Nov 29)"
```

Done when (Mr. Scott checks, after syncing):
1. Builder Mode, Balance Lab: "Grade against" shows, set to Ramp.
2. Run All levels. Each target cell shows a second number ("any") with its own color.
3. Under each level, the target lines show (for example "Expert target 81.5% Anchor").
4. Switch to "W1-L1 (old)" and run W1-L1 only: it looks like before.
5. Click Copy results (Ramp, all levels) and paste them to Claude.

CLAUDE TESTS AFTER:
- Only the listed files changed; sim.ts and bot.ts untouched, so wins and Anchor numbers match the S-23 run.
- Regrade the pasted run with tools/studio-tests/regrade_ramp.py; the Lab's grades must match.
- Read the any-plan numbers on W3-L2 Expert and set exact any-plan targets from it (BALANCE-RESULTS.md).

---

## S-25: Runes Azure cannot judge go tap only; rune misses never open Voice Check

Status: built (c4fc193, Nov 30; diff checked by Claude: only the three noSpeak entries and the rune miss guard; his mic checks pending)
Goes with: B5 (Azure cannot judge "baf"); Mr. Scott's report Nov 29 that baf and yit are read right, miss, and open Voice Check

Why: Azure scores a reading against how it thinks a word sounds. For a made-up word it guesses, and for baf and yit it guesses wrong, so a correct reading fails (B5). Three of those false misses open Voice Check, and a voice fit saved there would loosen that vowel for real words too. Reading call (Claude): voice fits get built only from real-word misses, where the checker knows the right sounds. Runes Azure cannot judge become tap only, like the old build did for baf. Mr. Scott decided Voice Check and voice fits stay on (Nov 29).

```
S-25: Runes Azure cannot judge go tap only; rune misses never open Voice Check

PASTE INTO AI STUDIO:
Change only src/data/level1.ts and src/components/RuneForgePanel.tsx, plus BUILD.md and docs/SESSION-LOG.md.
1. In src/data/level1.ts add noSpeak: true to every entry whose w is 'baf' or 'yit' (today: baf near line 507, yit near line 1617, baf near line 1902). Keep every other field on those entries. These runes stay tap only even when the Spoken Runes setting is on.
2. In src/components/RuneForgePanel.tsx, where a spoken miss adds to spokenMissCountRef.current[pat], count it only when the current word's kind is not 'rune'. A rune miss still shows the normal miss feedback and retry, and still counts as a miss in the stats. It just never moves toward opening Voice Check or the voice check offer.
3. Leave everything else alone: src/lib/speech.ts, QuickVoiceCheckModal.tsx, saved voice fits, Spanish L1 Voice Fit, the Spoken Runes setting, tap mode, crystals and save data all work exactly as now.
4. Add to the Mr. Scott's decisions list in BUILD.md: "Voice Check and voice fits stay on. A student could train a voice fit to accept a wrong reading; Mr. Scott judges the benefit worth that risk. (Nov 29)" and "Made-up runes Azure cannot judge (baf, yit) are tap only. Rune misses never open Voice Check; voice fits come only from real-word misses. (Nov 29)" and "Spoken Runes is on by default. Speech checking was balanced well enough to turn it back on. (Nov 29)"
5. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-25: baf and yit tap only; rune misses never open Voice Check."
```

Done when (Mr. Scott checks, after syncing):
1. Spoken Runes on: baf and yit show no Say it button. Other runes still do.
2. Say three runes wrong on purpose in one level: Voice Check does not open.
3. Say three real short a words wrong on purpose in one level: Voice Check still opens.
4. Write down any other rune you read right that still misses, so Claude can add it to the tap-only list.

CLAUDE TESTS AFTER:
- The diff touches only the three data entries and the miss counter.
- Headless check that baf and yit come up tap only with Spoken Runes on.

---

## S-24: Two more cognate fixes (clip, mix)

Status: tested (f68e967, Nov 29; only the two entries changed)
Goes with: Spanish supports; Claude's cognate check of src/data/ellSpanish.ts after the chat and pin fix (5dd3f6f)

Why: a cognate tag tells a Spanish speaker "this English word looks and sounds like the Spanish one." For clip, the Spanish shown (sujetador / recortar) looks nothing like clip, though Spanish does use "clip" for a paper clip. For mix, mezclar is too far from mix in spelling and sound to help a reader. Reading call (Claude): show "clip" first for clip and keep its tag; remove the tag from mix.

```
S-24: Two more cognate fixes (clip, mix)

PASTE INTO AI STUDIO:
Change only src/data/ellSpanish.ts. Touch no other file except docs/SESSION-LOG.md.
1. The clip entry: change es to 'clip / sujetador'. Keep enDef and keep cognate: true.
2. The mix entry: remove cognate: true. Keep es 'mezclar' and keep enDef.
3. Change nothing else in the file. Every other word, translation, definition and cognate tag stays exactly as it is.
4. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-24: clip shows 'clip / sujetador'; mix is no longer marked as a cognate."
```

Done when (Mr. Scott checks, after syncing):
1. Spanish supports on: the clip card shows "clip / sujetador" with the cognate tag.
2. The mix card shows "mezclar" with no cognate tag.

CLAUDE TESTS AFTER:
- The diff touches only those two entries in ellSpanish.ts.

---

## S-23: Lab robot buys during waves, tries Rail openings, spends its crystals

Status: built (synced 324e92d, Nov 29; Lab only, behind Builder Mode; waiting on Mr. Scott's Copy results)
Goes with: CHECKLIST Step 8 (World 3 Lab robot); Test 19 (corrected)

Why: the Lab fights like the real game (checked side by side), but the robot does not play like Mr. Scott. It buys only between waves, puts new towers ahead of upgrades, never tries his openings or layout, fires powers as soon as they charge, and stops spending (Tests 19 and 20). Played his way, the Lab wins World 3 Expert, rarely, like his 10 to 12 tries (Test 19). This changes only the Builder Mode Balance Lab. Students and teachers never see it.

PASTE INTO AI STUDIO:

```
Task S-23: make the Balance Lab robot play like Mr. Scott. Do only this task.

Files to change: src/balance/sim.ts, src/balance/bot.ts, src/balance/labRunner.ts, src/balance/labTypes.ts, src/components/BalanceLabScreen.tsx, docs/SESSION-LOG.md, BUILD.md (decisions list only).
Leave alone: everything the game uses (CanvasBattleEngine.ts, RuneForgePanel.tsx, App.tsx, level data, creatures, defenders, costs, balance numbers, waves, words, speech, voices, Spanish supports, difficulty settings, save data).

Mr. Scott's method: press Fluent, build, start the wave, add towers during the wave with crystals from kills, then Fluent and build again. He does not read during waves.

1. Buying during waves. In sim.ts run(), while a wave runs, check every 0.5 seconds of wave time and buy the robot's next planned builds and upgrades that it can pay for, in plan order. Planned items for the next wave may be bought during the current wave.
2. Spend leftover crystals. Before every wave, after the planned buys, spend what is left on the cheapest upgrade of a defender the robot owns (level 2, then level 3, then the specialization the plan picked, else the Lab's smart choice). Repeat until nothing is affordable.
3. Mr. Scott's openings. In bot.ts generateRandomGenes, make 40 percent of random plans start with one of these two openings (half each), then follow the normal counter-aware rules: (a) one Rail Turret upgraded all the way to Piercing Rail (spec a), target Strong, plus one Archer Tower upgraded as soon as crystals allow; (b) as many Rail Turrets as the start crystals plus one Fluent round can buy (at most 4), plus one Gravity Snare on the trail past the first quarter if crystals are left. Try many spots for the first towers: placement changes wave 1 losses from 1 to 14 Anchor.
3b. Plan order. Today buildActionQueue in sim.ts sorts every new tower ahead of every upgrade in the same wave, so the robot cannot upgrade an Archer while saving for its next Rail. Keep each plan's own order instead (an upgrade may come before a later new tower).
3c. Mr. Scott's layout. Add one more opening template from his W3-L2 Expert win (BUILD.md decisions list, Test 20 in jimmaoscott-lang/rift-runners docs/STUDIO-TESTS.md): Rail Turrets on tower spots beside the first 45 percent of the trail, nearest the Rift, preferring spots whose range covers two passes of the trail; Archer Towers (Volley) beside the last 25 percent near the Anchor; Gravity Snares on the trail between the Rails. On W3-L1 and W3-L2 also try his exact spots (u, v): Rails 0.371 0.429, 0.535 0.372, 0.313 0.290, 0.173 0.403, 0.624 0.385; Archers 0.624 0.618, 0.733 0.668; Snares 0.453 0.309, 0.641 0.221; Tesla 0.696 0.661.
3d. Save hero powers. Add a robot choice that holds Rally, Meteor and Freeze until the Final Wave (and Bonus waves). Try both and report the better.
4. Better budget guess. In estimateCumulativeBudgetAtWave, replace the flat 75 kill crystals per wave with 0.9 times the shards of every creature in the wave before it. Raise maxTowers by 4 in each style (12, 14, 16) and let the spend loop take up to 14 steps per wave instead of 6.
5. Old robot switch. Add a Lab setting "Robot" with "Current" and "Plays like Mr. Scott" (default). "Current" must give exactly the same results as before this task.
6. W1-L1 targets. Green, yellow and red compare every level to W1-L1 measured by the same robot. Measure W1-L1 again with the chosen robot and use those targets (the same way custom dials already recompute them). Show them in the Copy results text, and put "Robot: Plays like Mr. Scott" or "Robot: Current" in its header.
6b. Expert ceiling. Mr. Scott decided W3-L2 Expert as it is now is close to the hardest Expert should be. After the robot changes, run W3-L2 Expert at 100% and save its win rate and Anchor as the "Expert ceiling" in labTypes.ts. Mark any Expert target cell that is harder than the ceiling as red "Too hard", even when W1-L1 says otherwise. Show the ceiling numbers in the Copy results text.
7. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-23: Lab robot buys during waves, tries Rail openings, spends leftover crystals". Add to the Mr. Scott's decisions list in BUILD.md: "The Balance Lab robot plays like Mr. Scott: Fluent between waves, buys during waves with kill crystals, spends everything. (Nov 29)" and "W3-L2 Expert as it is now is close to the ceiling for Expert. Do not make Expert harder than this; the Lab uses it as the top of the Expert scale. (Nov 29)"
```

Done when (Mr. Scott checks, after syncing):
1. Builder Mode, Balance Lab: the Robot setting shows. Run W3-L2 with the default.
2. Expert at 100% shows at least some wins (today it shows 0).
3. The Copy results text shows the Expert ceiling numbers.
4. Click Copy results and paste them to Claude.

CLAUDE TESTS AFTER:
- Only the listed files changed; nothing the game uses changed.
- "Current" gives the same numbers as Test 13 (W3) and Run 4 (W2).
- Compare W3-L2 and W3-L1 with Test 19; then decide whether World 3 Hard needs retuning (Test 19 problem 2).

---

## S-22: Re-record three wrong sounds (chib, grem, wh)

Status: tested (031949b, Nov 29; voices accepted by Mr. Scott, no more re-records)
Goes with: Test 14; Mr. Scott's listening check after S-21, Nov 29

PASTE INTO AI STUDIO:

```
Task S-22: re-record 4 clips in public/assets/audio/words/sprite.mp3. Do only this task.

Files to change: public/assets/audio/words/sprite.mp3, public/assets/audio/words/manifest.json ("en" section; "es" timings only if they have to move), docs/SESSION-LOG.md.
Leave alone: everything in src/, scripts/, docs/word-ipa.json, all other word and sound clips, the "es" Spanish audio, UI sounds, narration, word lists and levels.

Record in Leda's voice, American English, each from a new take. Mr. Scott marked the current clips wrong.

1. "chib" /tʃɪb/. Made-up word. It rhymes with "rib" and "bib". The last sound is a clear voiced b with a slightly longer vowel before it. It must not sound like "chip". No "uh" after the b.
2. "grem" /gɹɛm/. Made-up word. It rhymes with "them" and "stem", with the same vowel as "get" and "bed". It must not sound like "gram" or "grim".
3. "snd:wh" and "snd:w" /w/. Use one new take for both. It is a quick glide that starts with round lips, like the very start of "wet". End it before the mouth opens into "ah" or "uh". Aim for about 0.2 seconds of sound.

Clean them the same way as S-21: sound starts within 0.03 seconds, 0.12 seconds of quiet after it ends, never cut while still sounding, words peak at -3 dB, "snd:" clips peak at -6 dB.

Before packing, listen back to each new take (or have the model write down what it hears). If it does not match the notes above, record it again. In your reply, say how you checked each one.

Must keep working: tapping any word, choice, sound tile and recent word; slow blend; the rule card; speech checking; Spanish clips; save data.

Run npm run check:audio (0 problem clips), npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-22: re-recorded chib, grem, snd:wh, snd:w" with the check:audio output.
```

Done when (Mr. Scott checks, after syncing):
1. Open https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html.
2. chib ends in b. grem has the short e in "get". The wh and w tiles sound right.
3. Play chip, grid, when and whip to be sure they still sound right.

CLAUDE TESTS AFTER:
- Only the listed files changed; the 4 clips are new and the others keep the same lengths.
- Timing and loudness measure on all 512 clips; Spanish clips unchanged.

---

## S-21: Rebuild the word sound file (every clip, Leda, exact sounds)

Status: tested (fe623a7, Test 14, Nov 29; follow-up S-22)
Goes with: Test 10 problem 1; Mr. Scott's listening check with word-sound-check.html, Nov 29

Why: Mr. Scott listened through every clip and Claude measured them all (Nov 29). Wrong words (zime says something else, so no button matches), 18 near-silent clips, 90 clips with up to 0.44 seconds of silence before the word (zap, pan, fan), and about 90 that end too soon (cap). Fixing one clip at a time would not end, so every clip is re-made the same way, from exact sounds Claude wrote for each one in docs/word-ipa.json. That is how the S-20 words were made, and they came out right.

PASTE INTO AI STUDIO:

```
Task S-21: rebuild public/assets/audio/words/sprite.mp3 so every word and sound clip is correct, clear, even and tight. Do only this task.

Source of truth: docs/word-ipa.json in jimmaoscott-lang/rift-runners (read it from GitHub). It has one entry for every key in our manifest's "en" section: the key and its exact sounds in IPA. Use those sounds. Never guess a sound from the spelling, especially for made-up words.

Files to change: public/assets/audio/words/sprite.mp3, public/assets/audio/words/manifest.json ("en" section only), new scripts/check-audio.mjs, package.json (one script line), BUILD.md, docs/SESSION-LOG.md.
Leave alone: everything in src/, the "es" Spanish clips, UI sounds, narration, word lists and levels.

1. Record every "en" key again in Leda's voice from its IPA. Word alone, no carrier phrase, normal speed, American English.
   For "snd:" keys record the pure sound with no added vowel (BUILD.md section 5). Stop sounds (b, c, d, g, k, p, t, ck) are one short clean burst. Long vowel keys (snd:a_e, snd:i_e, snd:o_e) are the vowel name only.

2. Clean each clip:
   - Start: cut silence so the sound begins within 0.03 seconds of the clip start.
   - End: keep the whole word, including final sounds like the p in cap and the t in get. Leave 0.12 seconds of quiet after the sound fades out. Never cut while the word is still sounding.
   - Loudness: word clips peak at -3 dB. "snd:" clips peak at -6 dB.

3. Put all clips into one new sprite.mp3 (mono, 64 kbps or better) and rewrite the "en" start and length numbers in manifest.json. Same keys as now, no extras, none missing. Clips must not overlap.

4. Add scripts/check-audio.mjs and the package.json script "check:audio". For every "en" key it measures and prints any clip that fails:
   - word peak below -6 dB, or "snd:" peak below -9 dB
   - more than 0.06 seconds of silence before the sound
   - the last 0.05 seconds not quiet (louder than 40 dB below that clip's peak), which means the word is cut off
   - a key in docs/word-ipa.json missing from the manifest
   It must end by printing "0 problem clips".

5. Must keep working: tapping any word, choice, sound tile or recent word plays the right clip; slow blend; the rule card; speech checking; Spanish clips; save data.

6. Run npm run check:audio (it must show 0 problem clips), npm run lint and npm run build. Add a docs/SESSION-LOG.md entry: "S-21: word sound file rebuilt from word-ipa.json" with the check:audio output. Add to the Mr. Scott's decisions list in BUILD.md: "Word clips are recorded in Leda's voice from the exact sounds in docs/word-ipa.json (jimmaoscott-lang/rift-runners). New words get their sounds from Claude first. Run npm run check:audio after any clip change; it must show 0 problem clips. (Nov 29)"
```

Done when (Mr. Scott checks):
1. Open https://jimmaoscott-lang.github.io/rift-runners/word-sound-check.html after the sync (it plays the live game's sounds).
2. Play the rows that were wrong before: zime, gate, tape, cap, zap, pan, and a few sound tiles (bl, cl, fr, m, r). Each says the right thing right away, is easy to hear, and is not cut off.
3. Spot-check 10 other rows. Copy any new problems to Claude.
4. Sync to GitHub.

CLAUDE TESTS AFTER:
- Manifest "en" keys match docs/word-ipa.json exactly; "es" unchanged.
- Re-run Claude's timing and loudness measure (start delay, end cut, peak) on every clip.
- Diff touches only the listed files.

---

## S-20: World 3 Level 2, Stonewatch Pass (silent e long o, o_e)

Status: built (synced 8335f7d, Nov 29; word list and new clips checked by Claude)
Goes with: CHECKLIST Step 8 (World 3 Level 2); DESIGN.md section 5, "World 3 Level 2 word list"

Why: next level in the skill sequence. Long o with silent e (o_e) is the new lock; a_e and i_e from Level 1 come back as review locks. Claude wrote and checked the word list (word_check.py: 0 flags). This prompt adds the words, the sound rule and the level shell. The level borrows the Dawnbreak Terrace map and waves for now; its own map and new creatures come in a later prompt, and the Balance Lab sets its numbers.

PASTE INTO AI STUDIO:

```
Task S-20: add World 3 Level 2, "Stonewatch Pass", with the silent e long o (o_e) words below. Do only this task.

Files to change: src/data/level1.ts, src/data/ellSpanish.ts, src/components/QuickVoiceCheckModal.tsx, src/game/sprites.ts (MAP_URLS only), public/assets/audio/words/ (new clips added to the sprite and manifest), BUILD.md, docs/DESIGN.md, docs/SESSION-LOG.md.
Leave alone: src/lib/speech.ts (it already has an o_e entry), src/data/placement.ts, src/balance/, the battle engine, every other level, defenders, creatures, costs, difficulty settings, save data and Builder Mode.

1. Sound rule. In PATTERN_RULES add o_e: label "Long o (o_e)", shortLabel "o_e", show "/ō/", word "home", ruleAudioId "rule.magice.v1", ruleLine "When a silent e sits at the end, it makes the vowel say its long name."

2. Spanish support. In ellSpanish.ts add o_e:
   labelEs: 'Vocal larga "o_e" (e muda)'
   tipEs: 'La "e" al final es muda y hace que la "o" diga su nombre en inglés: "ou".'
   bridgeEs: 'Compara "hop" (o corta) con "hope" (o larga /ou/). Practica con "home", "note" y "rope".'

3. Voice check profile. In QuickVoiceCheckModal.tsx add o_e: label "Long o (o_e)", soundTile "o_e", anchor "hope", contrast "hop", contrastPattern "o", tip "Let the silent e make the vowel say its long name, "oh", and round your lips as you say it.", swapHint "Round the vowel into its name ("oh") instead of the short "o" in hop."

4. Words. Add W3_L2_REAL_WORDS exactly as listed (word, pattern, tiles, targetTileIdx, options, es). Mark cognate: true on note, code, zone and vote.
   home  o_e  [h,o,m,e]   1  [hum, hike]   casa
   hope  o_e  [h,o,p,e]   1  [hop, hate]   esperanza
   note  o_e  [n,o,t,e]   1  [not, nine]   nota
   rope  o_e  [r,o,p,e]   1  [rap, ride]   cuerda
   robe  o_e  [r,o,b,e]   1  [rob, rib]    bata
   code  o_e  [c,o,d,e]   1  [cod, cake]   código
   zone  o_e  [z,o,n,e]   1  [zip, zap]    zona
   joke  o_e  [j,o,k,e]   1  [jug, jab]    chiste
   vote  o_e  [v,o,t,e]   1  [vat, vet]    votar
   pole  o_e  [p,o,l,e]   1  [pot, pine]   poste
   stone o_e  [st,o,n,e]  1  [stun, stem]  piedra
   spoke o_e  [sp,o,k,e]  1  [spun, spin]  habló
   froze o_e  [fr,o,z,e]  1  [frog, frill] se congeló
   chose o_e  [ch,o,s,e]  1  [chop, chip]  eligió
   gate  a_e  [g,a,t,e]   1  [got, get]    portón
   name  a_e  [n,a,m,e]   1  [nine, nap]   nombre
   tape  a_e  [t,a,p,e]   1  [tap, top]    cinta
   time  i_e  [t,i,m,e]   1  [tame, tin]   tiempo
   kite  i_e  [k,i,t,e]   1  [kit, cat]    cometa
   ride  i_e  [r,i,d,e]   1  [rid, red]    montar
   Add W3_L2_RUNES (kind rune, azureRef = the rune itself):
   zote o_e [z,o,t,e] 1 [zot, zite]
   vope o_e [v,o,p,e] 1 [vop, vipe]
   fobe o_e [f,o,b,e] 1 [fob, fibe]
   jome o_e [j,o,m,e] 1 [jom, jime]
   dobe o_e [d,o,b,e] 1 [dob, dabe]
   tobe o_e [t,o,b,e] 1 [tob, tibe]
   bape a_e [b,a,p,e] 1 [bipe, bap]
   zime i_e [z,i,m,e] 1 [zame, zim]
   Do not add, drop or swap any word or choice. If one breaks something, stop and tell Mr. Scott instead of changing it.

5. New clips in Leda's voice, added to the word sprite and manifest. Each is the word alone, no carrier phrase, clean start and end. Sounds (IPA):
   home hoʊm, hope hoʊp, note noʊt, rope roʊp, robe roʊb, code koʊd, zone zoʊn, joke dʒoʊk, vote voʊt, pole poʊl, stone stoʊn, spoke spoʊk, froze froʊz, chose tʃoʊz,
   hop hɑp, not nɑt, rob rɑb, cod kɑd,
   zote zoʊt, vope voʊp, fobe foʊb, jome dʒoʊm, dobe doʊb, tobe toʊb,
   vop vɑp, fob fɑb, jom dʒɑm, dob dɑb, tob tɑb, vipe vaɪp, fibe faɪb, jime dʒaɪm, dabe deɪb.
   Also add snd:o_e: a pure long o sound /oʊ/, no schwa, made the same way as snd:a_e and snd:i_e (BUILD.md section 5).
   Keep every existing clip exactly as it is.

6. Level. Add W3_LEVEL2 by copying W3_LEVEL1, then change only these:
   id 'w3-l2', num 2, name 'Stonewatch Pass'
   headline 'Hold Stonewatch Pass'
   description 'Wind-carved stone towers guard the high pass. Hold the road while you master silent-e long o (o_e) and keep your a_e and i_e skills sharp.'
   wordsSummary 'silent-e long o (o_e), with a_e and i_e review, plus runes'
   rewardSummary 'Long o (o_e) sealed'
   vowels ['o_e', 'a_e', 'i_e'] (o_e first)
   runeRate 0.28
   realWords W3_L2_REAL_WORDS, runes W3_L2_RUNES
   Keep the same map, backdrop, path, no-build areas, waves, defenders, startCrystals 520, minWaves 7 and balance numbers as W3-L1 for now.
   Cutscenes: reuse W3-L1's existing images. No new images, no narration audio. Text only, one beat each:
     opening: "Stonewatch Pass. Master silent-e long o (o_e) to seal the pass."
     victory: "Stonewatch Pass is sealed. Long o (o_e) mastered."
     defeat: "The rift creatures broke through the pass. Regroup and try again."
   Spanish for those three lines:
     "Paso de la Atalaya de Piedra. Domina la o larga con e muda ("o_e") para sellar el paso."
     "El Paso de la Atalaya de Piedra está sellado. Dominaste la o larga ("o_e")."
     "Las criaturas del rift cruzaron el paso. Reagrúpate e inténtalo de nuevo."
   Set W3_LEVEL1.nextLevelId = 'w3-l2'. Add 'w3-l2' to the LevelId type, LEVELS, LEVEL_ORDER and WORLDS.w3.levelIds. Change WORLDS.w3.subtitle to 'Silent-E Long Vowels (a_e, i_e, o_e) · Free Placement'. In MAP_URLS set 'w3-l2' to the W3-L1 map image.
   W3-L2 opens on the world map only after W3-L1 is won, like every other level.

7. Must keep working: speech checking in speak mode (Azure first, Chrome fallback), tap mode, every word can be tapped to hear it, Spanish supports, rift locks, saved progress, the Balance Lab, Teacher Mode and Builder Mode.

8. Run the multi-voice Azure speech benchmark (BUILD.md section 4) on the o_e words and the six o_e runes. Report any word or rune that fails when read correctly. Do not change speech.ts in this task; just list the failures in the session log.

9. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-20: World 3 Level 2, Stonewatch Pass (o_e)". Update docs/DESIGN.md section 7 with the new level row. Add to the Mr. Scott's decisions list in BUILD.md: "World 3 Level 2 (Stonewatch Pass) teaches silent-e long o (o_e) with a_e and i_e as review locks. Its word list is Claude's and must not change without Claude. (Nov 28)"
```

Done when (Mr. Scott checks):
1. Win W3-L1 (or use Unlock All Levels in Teacher Mode). Stonewatch Pass shows on the World 3 map.
2. In the level, the Forge shows three locks: o_e, a_e, i_e.
3. Tap the speaker on home, hope, stone and a rune like zote. Each sounds right in Leda's voice, long o clearly, not "hop".
4. Miss an o_e word on purpose. The rule card says long o and plays the silent e rule.
5. Spanish on: an o_e word shows its Spanish meaning.
6. Run the Balance Lab on W3-L2 and paste the results to Claude.
7. Sync to GitHub.

CLAUDE TESTS AFTER:
- Diff touches only the files listed, plus new audio.
- Dump the words and run word_check.py: 0 flags, and W3-L2 matches this list word for word.
- Every W3-L2 word and choice has a clip; snd:o_e exists.
- W3-L1 plays the same as before. Lint and build pass.
- Read the Azure benchmark results in the Studio session log.
- Next prompt: Stonewatch Pass map, plus new creatures and a defender (Mr. Scott's rule: at least two new creatures and one new defender per level), then balance from the Lab run.

---

## S-19: Kill box robot in the Balance Lab

Status: on hold (Mr. Scott, Nov 28). Do not run unless he asks.
Goes with: CHECKLIST Step 5b; Mr. Scott's report Nov 28

Why: Mr. Scott beat W1-L5 without losing any Anchor using one Golem in front of the bridge and about 4 Tesla Spires and 4 Ember Cannons (difficulty not stated). He expects this to work on nearly every level. The Lab robot clusters defenders in most random plans but does not follow this recipe, and it buys only between waves.

PASTE INTO AI STUDIO:

```
Task: add a "Kill box" robot to the Balance Lab. This is Mr. Scott's strategy. Do only this task.

Files: src/balance/ and the Balance Lab screen only. Do not change the game itself.

1. Add a Lab choice called "Robot style" with "Current" and "Kill box". Current must give the same results as before.
2. Kill box defenders: one Stone Golem blocking the trail, then Tesla Spires and Ember Cannons on legal tower spots that cover the trail closest to that Golem. Up to 4 Tesla Spires and 4 Ember Cannons, built in turns (Tesla, Ember, Tesla, Ember). No other defenders. If a level has only Tesla or only Ember, use the one it has. If it has no Golem, or neither tower, show "not unlocked".
3. Golem position: try every legal spot from 5 percent to 85 percent of the trail, in steps of 5 percent, measured from the Rift. Report the best one. Follow whatever placement limits the game has now.
4. Spend as fast as possible: the Golem comes first. Then buy the next item as soon as it is affordable, at any moment, including during a wave. In Kill box style the simulation must allow building and upgrading during waves, using the same costs and rules as the game. Try three orders and report the best: (a) build all towers, then upgrade; (b) fully upgrade each tower before building the next; (c) build two towers, upgrade both, then repeat. Include specializations, trying both Golem choices and using the Lab's existing smart choice for towers.
5. Hero powers work the same as in the Current robot.
6. Reading: first use the Lab's current reading model unchanged. Then, for each difficulty's target cell only (Easy 40, Normal 60, Hard 80, Expert 100), run the best kill box again with the robot reading fewer words between waves: 5, 3, 1 and 0 (skip any number that is not lower than the level's normal count). The robot starts the next wave right away after those words. Keep all Rift Lock and Final Wave rules. If the locks never fill, stop at the Lab's wave limit and call it "did not finish". Report the lowest number that still wins at least 80 percent of runs, and the total words read.
7. Results: use the same grid for the best kill box. Under each level list the Golem position (percent of trail), the build order, and the fewer-words results. The Copy results header must say "Robot: Kill box". Turn balance suggestions off for this style. Let Mr. Scott run one level or all levels.
8. Do not change levels, creatures, defenders, costs, balance numbers, waves, words, the game engine's rules, speech, voices, Spanish supports, difficulty settings or save data. If the game and the Lab need a shared rule, read it from the game without changing how the game behaves.
9. Run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-19: Kill box robot in the Balance Lab". Add to the Mr. Scott's decisions list in BUILD.md: "The Balance Lab must test Mr. Scott's kill box (one Golem plus Tesla Spires and Ember Cannons, built as fast as possible) before levels are retuned. (Nov 28)"
```

Done when (Mr. Scott checks):
1. Balance Lab, Robot style Kill box, run W1-L5. The copied results say "Robot: Kill box".
2. Run all levels and paste the results to Claude.
3. Sync to GitHub.

CLAUDE TESTS AFTER:
- Only src/balance/, the Lab screen, BUILD.md and the session log changed.
- Current robot results are unchanged.
- Kill box buys during waves; compare W1-L5 with Mr. Scott's play.

---

## S-18: Limit trail defenders

Status: parked (Mr. Scott, Nov 28). Do not run unless he asks.

Rules: at most 2 Stone Golems and 2 Spike Pits; no Golem, Spike Pit or Gravity Snare in the first 25 percent of the trail from the Rift; the Lab follows the same rules. Full prompt text was given in chat.

---

## S-17: Words read during a wave count toward the next wave

Status: synced (a6f92b9); code read, lint and build pass; play check from Mr. Scott
Goes with: CHECKLIST Step 5b; Mr. Scott's decision Nov 28

Why: words read during a wave pay full crystals but do not bring the next wave closer, so a fast reader earns far more per wave than the Balance Lab assumes (the Lab models only the words read between waves). Mr. Scott's son won Expert easily this way. With this change, every word still pays in full, crystals per wave stay what the Lab expects, and a fast reader simply gets the next wave sooner.

PASTE INTO AI STUDIO:

```
Task: let words read during a wave count toward the next wave. Do only this task.

Files: src/game/CanvasBattleEngine.ts, and src/components/BattleHUD.tsx only if the wave chip needs it. Leave everything else alone.

1. Add a private counter wordsBankedInWave (starts at 0). While phase is 'wave', every word that would count toward wordsUntilWave between waves (use the exact same rule as the existing code that does this.wordsForgedInWait += 1) adds 1 to wordsBankedInWave, up to a cap of getWordsPerWave(). Words past the cap still pay crystals and everything else as they do now; they just do not bank. Do not start a wave from inside a wave.
2. Every word keeps paying exactly what it pays now, during waves and between waves: crystals, Mega Forge, hero power charge, Rift Lock and mastery credit. Do not reduce any payout.
3. At both places where a cleared wave goes to phase 'between' (the normal wave clear and the bonus wave clear), replace the reset with:
   this.wordsForgedInWait = this.wordsBankedInWave;
   this.wordsUntilWave = Math.max(0, this.getWordsPerWave() - this.wordsBankedInWave);
   this.wordsBankedInWave = 0;
   Keep the wave bonus crystals and the toast as they are.
4. If wordsUntilWave is 0 after step 3, the next wave starts on its own after 3 seconds. Show this toast at the moment of the wave clear: "Next wave words already read! Wave {n} starts in 3 seconds." where {n} is the next wave number. The 3 seconds run on game time: they stop while the game is paused, while the miss instruction card is up, and during Time Freeze, and they follow 2x speed. Students can still build, upgrade and use the Send button during those 3 seconds. If the next wave is the Final Wave, use the same rule.
5. Reset wordsBankedInWave to 0 when a battle starts, when the final wave is cleared, and in startBonusSurge.
6. During a wave, the wave chip in BattleHUD shows the countdown for the next wave the same way it does between waves (for example "W4 · 5w"), going down as words are banked. Only change BattleHUD if it does not already show this.
7. Keep working exactly as now: the Wave 3s and Fluent playtest buttons (still in Teacher Mode only), speech checking, tap mode, voices, Spanish supports, save data, difficulty and dials, the Balance Lab (src/balance/ stays untouched), Expert grace and the miss instruction card.
8. Housekeeping: run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-17: words read during a wave count toward the next wave (3 second start when already read)". Add this line to the Mr. Scott's decisions list in BUILD.md: "Words read during a wave count toward the next wave; every word still pays in full. A fast reader gets the next wave sooner instead of extra crystals per wave. (Nov 28)"
```

Done when (Mr. Scott checks):
1. Play a World 1 level, keep reading during wave 1: the wave chip counts down during the wave, and after the wave clears, the toast says the next wave starts in 3 seconds and it does.
2. Read nothing during a wave: after it clears, you still need the usual words before the next wave.
3. Teacher Mode, Wave 3s button on an Expert level: it should no longer feel like an easy win.
4. Your son replays an Expert level reading as fast as he can: still winnable, but hard.
5. Sync to GitHub.

CLAUDE TESTS AFTER:
- git diff: only CanvasBattleEngine.ts (and BattleHUD.tsx if needed), BUILD.md and the session log.
- Read the banking code: cap at one wave of words, payouts unchanged, 3 second start uses game time.
- Headless play: read during a wave and check the next wave starts 3 seconds after the clear.

---

## S-14: World 2 creature health and start crystals

Status: tested (passed, Test 12, Studio commit 45a0582)
Goes with: CHECKLIST Step 5b; docs/BALANCE-RESULTS.md Run 3 (Claude's sim)

Why: World 2 still uses balance 1.0 (full creature health), while World 1 Levels 3 to 5 needed 0.40 to feel right. Claude ran the Studio's own Lab code (matches Run 2 exactly) with these numbers: every World 2 target cell comes out green or yellow, none red. W2-L4 and W2-L5 also need more start crystals (440, the same as W1-L5) so students can buy the armor and swarm counters their early waves need.

PASTE INTO AI STUDIO:

```
Task: change World 2 balance numbers. Data only. Do only this task.

1. In src/data/level1.ts, set these exact values:
   - w2-l1: balance: { easy: 0.25, normal: 0.25, hard: 0.25, expert: 0.25 },
   - w2-l2: balance: { easy: 0.25, normal: 0.25, hard: 0.25, expert: 0.25 },
   - w2-l3: balance: { easy: 0.25, normal: 0.25, hard: 0.25, expert: 0.25 },
   - w2-l4: balance: { easy: 0.25, normal: 0.25, hard: 0.25, expert: 0.25 }, and startCrystals: 440
   - w2-l5: balance: { easy: 0.15, normal: 0.25, hard: 0.25, expert: 0.25 }, and startCrystals: 440
   If a level has no balance line yet, add it next to startCrystals the same way World 1 levels have it.
2. Change nothing else: World 1 and World 3 levels, waves, creatures (including Cinder Imps), defenders, words, DIFFICULTIES, dials, src/balance/, speech checking, voices, Spanish supports and save data.
3. Housekeeping: run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-14: World 2 balance 0.25 (W2-L5 Easy 0.15), W2-L4 and W2-L5 start with 440 crystals". Do not add anything to the Mr. Scott's decisions list.
```

Done when (Mr. Scott checks):
1. Start W2-L4 on Hard: 440 crystals before reading any word.
2. Sync to GitHub.

CLAUDE TESTS AFTER:
- git diff: only the five World 2 balance lines, two startCrystals lines and the session log changed.

---

## S-15: Cinder Imps match what the game tells students

Status: tested (passed, Test 12, Studio commit 45a0582)
Goes with: CHECKLIST Step 5b

Why: the W2-L1 briefing tells students Cinder Imps "resist half of slows" and to "blast clusters with Ember Cannons." The data says 85% slow resist and 65% fire resist, so the game's own advice does not work. Claude's sim shows the change below does not change win rates (World 2 stays green either way), so this is about the advice being true. Changing the data keeps the voiced briefing as is (cutscenes are paused).

PASTE INTO AI STUDIO:

```
Task: make the Cinder Imp match its briefing. Data only. Do only this task.

1. In src/data/level1.ts, in CREATURES.cinderimp: change slowResist from 0.85 to 0.5, and delete the fireResist line. Leave hp, speed, anchor, shards, hit and size as they are.
2. If src/balance/sim.ts or src/game/CanvasBattleEngine.ts has its own copy of Cinder Imp resist numbers, make it match. If both read CREATURES, change nothing there.
3. Change nothing else: other creatures, waves, levels, balance numbers, briefing text, defenders, words, src/balance/ logic, speech checking, voices, Spanish supports and save data.
4. Housekeeping: run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-15: Cinder Imp slowResist 0.5, no fire resist (matches the W2-L1 briefing)". Do not add anything to the Mr. Scott's decisions list.
```

Done when (Mr. Scott checks):
1. Play W2-L1 a minute: Frost Totems visibly slow Cinder Imps, and Ember Cannon blasts take out imp packs.
2. Sync to GitHub.

CLAUDE TESTS AFTER:
- git diff: only the cinderimp lines and the session log changed.

---

## S-16: Balance Lab can suggest lower health

Status: tested (passed, Test 12 follow-up, Studio commit 6f95025)
Goes with: CHECKLIST Step 5b

Why: the Lab never suggests a balance below 0.40. World 2 needed 0.25, so the Lab said "Needs wave redesign" for W2-L4 and W2-L5 when numbers alone fixed them (Claude tested 0.15 and 0.25 with the Lab code). A lower floor makes its suggestions useful for future levels.

PASTE INTO AI STUDIO:

```
Task: lower one Balance Lab limit. Do only this task.

1. In src/balance/labTypes.ts, change SUGGEST_MIN_BALANCE from 0.4 to 0.1.
2. Change nothing else: SUGGEST_MAX_BALANCE, the bot, the sim, the targets, the results format (it already prints the new floor), levels, creatures and everything in the game itself.
3. Housekeeping: run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-16: Lab suggestion floor 0.10 (was 0.40)". Do not add anything to the Mr. Scott's decisions list.
```

Done when (Mr. Scott checks):
1. Builder Mode, open the Balance Lab, run all levels (or only World 2 if the Lab lets you pick levels). The results header says "balance 0.10 to 1.20".
2. Click Copy results and paste them into the next Claude chat.
3. Sync to GitHub.

CLAUDE TESTS AFTER:
- git diff: only the one constant and the session log changed.
- Compare the pasted World 2 run with Run 3 in docs/BALANCE-RESULTS.md: every target cell green or yellow.

---

## S-13: W1-L5 start crystals bug, W1-L2 Normal nudge

Status: tested (Nov 28: synced as e9698c7; diff shows only the w1-l2 balance line and the session log)
Goes with: CHECKLIST Step 5b; docs/BALANCE-RESULTS.md Run 2

Why: after S-12, Mr. Scott played W1-L5 and started with 520 crystals, but S-12 set W1-L5 startCrystals to 440 and the Lab ran it at 440 (Run 2 header). 520 is W3-L1's test value, so some code is likely giving W1-L5 (or every level) the wrong start. S-12 never reached GitHub (account was down), so Claude cannot see the code; AI Studio must find the cause. W1-L5 cannot be judged until real play matches the Lab. Also W1-L2 Normal @ 60% stays red (72% Anchor) in both runs, so it gets a small step down (0.80, not the Lab's 0.40).

PASTE INTO AI STUDIO:

```
Task: fix a start crystals bug and change one balance number. Do only this task.

1. Bug: World 1 Level 5 (w1-l5) has startCrystals 440 in src/data/level1.ts, but in real play the battle starts with 520 crystals (520 is W3-L1's startCrystals). Find the cause. Check: every place that sets crystals at battle start (App.tsx makeInitialSnapshot, CanvasBattleEngine constructor), whether the battle uses a stale or wrong level object, any leftover W3-L1 test value applied to other levels, and any bonus added at start. Fix it so every level starts every difficulty with exactly its own startCrystals, before any word is read. Do not change any startCrystals or balance number to hide the bug. If you find no bug and the 520 came from crystals earned by reading words before wave 1, change nothing for step 1 and say so.
2. In src/data/level1.ts, w1-l2 balance becomes exactly:
   balance: { easy: 1.0, normal: 0.80, hard: 0.70, expert: 1.0 },
3. Change nothing else: other levels' startCrystals and balance, waves, words, creatures, defenders, DIFFICULTIES, dials, src/balance/, speech, voices, Spanish supports and save data.
4. Housekeeping: run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-13: start crystals bug (cause: <one sentence>) and W1-L2 Normal 0.80". Do not add anything to the Mr. Scott's decisions list.
```

Done when (Mr. Scott checks):
1. Start a battle on Hard and look at crystals before reading any word: W1-L1 shows 105, W1-L5 shows 440, W3-L1 shows 520.
2. Sync to GitHub if the account is back.
3. Play W1-L5 on Hard with the Fluent button and say whether it still feels too easy.

CLAUDE TESTS AFTER:
- Read the session log cause and the fix (git diff, once synced): only the start crystals code and the w1-l2 balance line changed.
- If W1-L5 is still too easy at 440: raise W1-L5 hard balance in 0.10 steps (0.45 to 0.55) and rerun the Lab, keeping Hard @ 80% green or yellow.
- Lab rerun (W1-L2 only is enough): Normal @ 60% should move to yellow or green.

---

## S-12: World 1 balance from the Lab (health scale and start crystals)

Status: tested (Nov 28: Lab Run 2 shows W1-L3 and W1-L4 green or yellow; W1-L3 Hard playtest felt great; W1-L5 start crystals bug found, see S-13)
Goes with: CHECKLIST Step 5b (apply prompt, World 1 first); docs/BALANCE-RESULTS.md Run 1

Why: the Lab run with hero powers and the counter-aware robot shows World 1 getting much harder after Level 2. On W1-L3, W1-L4 and W1-L5 the robot loses every target cell, and on W1-L5 Hard and Expert it loses even at 100% reading. This matches Mr. Scott's W1-L3 Hard playtest (lost twice, then barely won using every hero power). World 1 has no Cinder Imps, so these levels can be fixed with numbers alone. World 2 waits for a creature fix.

Claude's choices: take the Lab's tested values for every cell that lost games. W1-L2 Normal keeps 1.0, because the robot already wins every game there and only loses some Anchor health, which is fair challenge. W1-L2 Expert keeps 1.0 for the same reason. W1-L1 is the target and does not change.

PASTE INTO AI STUDIO:

```
Task: set the balance numbers for World 1 Levels 2 to 5. Do only this task. Claude (the director) picked every number below from the Balance Lab; use them exactly.

File: src/data/level1.ts only. In each level object below, set startCrystals to the number given and add (or replace) the balance line exactly as written. balance scales creature health for that level and difficulty (1.0 = no change). Change nothing else in these levels: waves, words, runes, pads, names and story stay the same.

1. w1-l1: no change. Do not add a balance line.
2. w1-l2: startCrystals 140 (unchanged).
   balance: { easy: 1.0, normal: 1.0, hard: 0.70, expert: 1.0 },
3. w1-l3: startCrystals 155 (unchanged).
   balance: { easy: 0.40, normal: 0.40, hard: 0.40, expert: 0.40 },
4. w1-l4: startCrystals 205 (unchanged).
   balance: { easy: 0.40, normal: 0.40, hard: 0.44, expert: 0.40 },
5. w1-l5: startCrystals 440 (was 255).
   balance: { easy: 0.40, normal: 0.40, hard: 0.45, expert: 0.40 },

Leave alone: every World 2 and World 3 level (W3-L1 keeps its current test values), CREATURES, DIFFICULTIES, the difficulty dials, src/game/CanvasBattleEngine.ts, everything in src/balance/, speech checking, voices, Spanish supports and save data.

Housekeeping: run npm run lint and npm run build and fix anything they report. Add a docs/SESSION-LOG.md entry: "S-12: World 1 balance from the Lab (W1-L2 to W1-L5)". Do not add anything to the Mr. Scott's decisions list.
```

Done when (Mr. Scott checks):
1. The game builds and W1-L1 plays the same as before.
2. Builder Mode, Balance Lab, Run All, Copy results, paste into the next Claude chat.
3. Play W1-L3 on Hard with the Fluent button. It should feel close to W1-L1 Hard: a real fight you can win without needing every hero power.

CLAUDE TESTS AFTER:
- level1.ts has exactly these values and no other level changed (git diff).
- Lab rerun: every World 1 target cell is green or yellow, with no losses on the diagonal.
- If W1-L3 to W1-L5 now feel too easy in Mr. Scott's playtest, raise balance in steps of 0.10 and rerun the Lab.

---

## S-11: Word list fixes (choices, runes and a few words)

Status: tested (passed, Claude Test 10, Nov 27)
Goes with: CHECKLIST Step 4 (word list check); Test 9, problems 1 to 5

Why: Test 9 found tap choices that are slurs or crude words when the game says them aloud, short i and short e choice pairs before m or n that sound the same for many Gulf Coast speakers, one choice that sounds exactly like its word, three words that use patterns not taught yet, and one rune with a spelling English does not use. Every new word below already has a clip in the word sprite, so no audio is added.

PASTE INTO AI STUDIO:

```
Task: replace some words and tap choices in the level word lists. Do only this task. Claude (the director) picked every word below; use them exactly.

File: src/data/level1.ts only. Change only the entries listed. Keep each entry's other fields (es, sayAlso, azureRef, pattern, tiles) unless a new line is given in full.

1. LEVEL1_RUNES and LEVEL5_RUNES: replace the rune entry "fim" with
   { w: 'zim', kind: 'rune', options: ['zam', 'zum'] },
2. LEVEL2_REAL_WORDS and LEVEL4_REAL_WORDS: "fog" options become ['fig', 'dog'].
3. LEVEL2_RUNES: "fum" options become ['fam', 'fub'].
4. LEVEL3_REAL_WORDS: replace these five entries, in the same spots:
   hem -> { w: 'bed', kind: 'real', options: ['bad', 'bud'], es: 'cama' },
   pen -> { w: 'leg', kind: 'real', options: ['lag', 'log'], es: 'pierna' },
   men -> { w: 'set', kind: 'real', options: ['sit', 'sat'], es: 'poner' },
   den -> { w: 'beg', kind: 'real', options: ['big', 'bag'], es: 'rogar' },
   ten -> { w: 'let', kind: 'real', options: ['lot', 'lad'], es: 'dejar' },
5. LEVEL3_REAL_WORDS, new options:
   net ['nit', 'nap'], pin ['pan', 'pun'], fit ['fet', 'fot'], mix ['mux', 'max'], win ['wan', 'wun']
6. LEVEL3_RUNES: replace "tev" with { w: 'teb', kind: 'rune', options: ['tab', 'tib'] }, and "zem" options become ['zum', 'zam'].
7. LEVEL4_REAL_WORDS, new options:
   net ['nit', 'nap'], pen ['pun', 'pan'], pin ['pan', 'pun'], win ['wan', 'wun'], sun ['sin', 'san']
8. LEVEL5_REAL_WORDS, new options:
   hem ['hum', 'ham'], den ['dan', 'dug'], fit ['fet', 'fot'], pin ['pan', 'pun']
   LEVEL5_RUNES: "zem" options become ['zum', 'zam'].
9. W2_L3_REAL_WORDS: delete the "frost" and "frill" entries.
   W2_L3_RUNES: "frab" options become ['frib', 'frop'].
10. W2_L5_REAL_WORDS: replace "blink" with
   { w: 'blip', kind: 'real', pattern: 'bl', tiles: ['bl', 'i', 'p'], targetTileIdx: 0, options: ['lip', 'blob'], es: 'señal breve' },
   W2_L5_RUNES: "thab" options become ['tab', 'shab'].
11. W3_L1_REAL_WORDS: "cake" options become ['cap', 'bike'].
    W3_L1_RUNES: "dake" options become ['dak', 'dime'].
12. Do not change: placement probe words, any other entry, speech checking (src/lib/speech.ts), voice fits, the word audio sprite or manifest, Spanish supports, save data, difficulty, waves or defenders. Old saved progress must still load.
13. In BUILD.md "Mr. Scott's decisions", add: "Nov 27: word list rules (Claude): tap choices are heard, so a choice never sounds like its word, never sounds like a crude or hurtful word, and never pairs short i with short e before m or n (pin and pen sound alike for many Gulf Coast students). Words on screen use only patterns taught so far. Claude checks every word list before a level ships. Use only words that already have a clip in public/assets/audio/words, or record new ones in Leda's voice."
14. Housekeeping: npm run lint and npm run build; add a docs/SESSION-LOG.md entry; report how many files you changed and their total size.

Done when:
- In tap mode, World 1 Level 3 shows bed, leg, set, beg and let, and never hem, pen, men, den or ten.
- No word anywhere has a choice that swaps short i and short e before m or n.
- "sun" plays sin and san as its choices.
- World 2 Level 3 has no frost or frill; World 2 Level 5 shows blip in place of blink.
- Every choice button still plays a recorded voice (no computer voice).
- Lint and build pass.
```

CLAUDE TESTS AFTER:
- Re-run `dump_words.ts` and `word_check.py` on the new Studio commit: 0 flags.
- Every word and choice is in the word audio manifest.
- Only `src/data/level1.ts`, BUILD.md and the session log changed.
- Play W1 L3 in tap mode in headless Chrome at 1093 x 614: new words appear, choices play, no console errors.

---

## S-10: Expert grace, part 2: overtime waves stop growing on Expert

Status: cancelled (Mr. Scott, Nov 27: missing many words should be able to cost the level; that is motivation to read carefully). Do not run.
Goes with: CHECKLIST decision "Expert grace"; Test 7, problem 1.

Why: a level is won only after every Rift Lock fills, and a lock needs nearly all first-try reads (for example 10 of the last 11). Each miss delays the locks. After the level's listed waves run out, every extra wave gets 10 to 18% more creature health and about 14% more creatures. On Expert, a student who misses words falls into extra waves that keep growing until the anchor falls. That is a miss ending the level.

PASTE INTO AI STUDIO:

```
Task: Expert grace, part 2. On Expert only, extra waves (waves past the level's listed waves, while the Rift Locks are still open) stop getting stronger. Do only this task.

1. In startNextWave in src/game/CanvasBattleEngine.ts, in the regular (not bonus) branch: when this.difficulty is 'expert', treat extraWaves as 0 for strength. So on Expert, extraScale is 1 and waveCountMult is 1, and every extra wave plays at the strength of the level's last listed wave (still with the Expert preset and dials applied, as now).
2. Keep the Final Wave boost (finalBoost) working on Expert. When the locks fill, the Final Wave is still the last listed wave times finalBoost.
3. Easy, Normal and Hard keep growing extra waves exactly as now.
4. Bonus Surge waves (after the level is won) are unchanged on every difficulty.
5. Do not change: level data, endless hpStep and countStep values, creature stats, the S-07 difficulty presets, Builder Mode dials, lock rules, crystal payouts, speech checking, voice fits, Spanish supports or save data.
6. In BUILD.md "Mr. Scott's decisions", add: "Nov 27: Expert grace part 2: on Expert, extra waves while the Rift Locks are still open stay at the strength of the level's last listed wave. Misses can slow a win on Expert but cannot make the level unwinnable. Bonus Surge waves are unchanged."
7. Housekeeping: npm run lint and npm run build; add a docs/SESSION-LOG.md entry; report how many files you added or changed and their total size.

Done when:
- On Expert, wave 8 of a 6-wave level has the same creature counts and health as wave 6.
- On Hard, wave 8 of a 6-wave level is stronger than wave 6, as before.
- On Expert, the Final Wave still gets its boost.
- Bonus Surge waves play the same as before on every difficulty.
- Lint and build pass.
```

CLAUDE TESTS AFTER:
- Start waves in World 1 Level 3 (6 listed waves) on Expert and Hard with locks open, through wave 9. Expert waves 7 to 9 match wave 6 in counts and health; Hard waves grow as in commit 72b0305.
- Fill the locks on Expert in overtime: the Final Wave is wave 6 strength times finalBoost.
- Bonus Surge waves match commit 72b0305 on all four difficulties.
- Easy, Normal and Hard regular waves 1 to 6 match commit 72b0305.

---

## S-09: Expert grace, part 1: half crystals for a second-try read on Expert

Status: tested (passed, Claude Test 8, Nov 27)
Goes with: CHECKLIST decision "Expert grace"; Test 7, problem 2.

Today every difficulty pays 30% for a second-try read (real word 4, rune 8). The approved Expert grace pays half on Expert.

PASTE INTO AI STUDIO:

```
Task: Expert grace, part 1. On Expert only, a word read right on the second try earns half crystals. Do only this task.

1. In src/data/level1.ts add expertSecondShare: 0.5 to FORGE_CONFIG. Leave every other FORGE_CONFIG number as it is.
2. In currentPayout in src/components/RuneForgePanel.tsx: when settings.difficulty is 'expert', tries is exactly 1, usedHelp is false and the word is not revealed, pay Math.round(refBase * FORGE_CONFIG.expertSecondShare). That gives real word 6, rune 13, and a spoken second try 6 (spoken reads use the real word base after a miss, as now).
3. Everything else pays as now on every difficulty: first-try reads, heard-it-first (speaker used) at 30%, a second try after using the speaker at 30%, a shown word at 3, and Mega Forge.
4. A second-try read still does not count as a clean read: no Mega Forge pip, no Rift Lock credit, and the word still goes on the practice list.
5. In completeForge, when the Expert half payout is used, change the feedback line to exactly "Second try, and it landed. Half crystals." (with voice fit: "Second try, and it landed (matched your voice profile). Half crystals."). Other difficulties keep the current lines.
6. Do not change: the simulate buttons (computeSimRound), lock rules, wave timing, the difficulty presets, Builder Mode dials, speech checking, voice fits, Spanish supports, the miss instruction card, or save data.
7. In BUILD.md "Mr. Scott's decisions", add: "Nov 27: Expert grace part 1: on Expert, a word read right on the second try earns half crystals (real word 6, rune 13). Misses never cost crystals. One miss never ends a level; missing many words can, and that is intended."
8. Housekeeping: npm run lint and npm run build; add a docs/SESSION-LOG.md entry; report how many files you added or changed and their total size.

Done when:
- On Expert: miss a real word, then pick it right: +6 crystals and the new feedback line.
- On Expert: miss a rune, then pick it right: +13.
- On Expert: use the speaker, then read right: +4 (unchanged).
- On Normal: miss a real word, then pick it right: +4 and the old feedback line.
- Mega Forge streak and Rift Lock counts behave as before after a second-try read.
- Lint and build pass.
```

CLAUDE TESTS AFTER:
- Payout table on all four difficulties: first try, second try, heard first, heard first then second try, shown; real word, rune and spoken. Only the Expert second-try cells change (4 to 6, 8 to 13).
- Second try on Expert: streak resets, lock shows a miss, word on practice list.
- Diff touches only FORGE_CONFIG, currentPayout, the feedback line, BUILD.md and the session log.

---

## S-08: Correct the GitHub sync rule in BUILD.md

Status: tested
Goes with: CHECKLIST Step 3; Test 5 limits check

PASTE INTO AI STUDIO:

```
Task: correct the GitHub sync rule. This is a documentation task only. Do only this task.

1. In BUILD.md section 6, replace the whole "GitHub Sync File-Count and Size Lock" bullet with:
   - **GitHub Sync Rules**: Each sync (one task) changes fewer than 150 files and less than 15 MB, counting the full size of every added or changed file. These are cautious project numbers; the exact limit is not published. Split bigger work into more than one task and sync. The 150 file and 15 MB numbers do not apply to the whole repo. Keep the whole repo under 1,000 files (the reported AI Studio GitHub import limit), every file under 50 MB (GitHub blocks files over 100 MiB), and the published site under 1 GB. Project history: a 653 file commit failed; a 106 file, 9.0 MB commit worked.
2. In BUILD.md "Mr. Scott's decisions", add: "Nov 27: the 150 file and 15 MB numbers apply to each sync, not to the whole repo. See the GitHub Sync Rules in section 6."
3. Search BUILD.md, README.md and docs/DESIGN.md for any other line that applies 150 files or 15 MB to the whole repo, and change it to match. Leave old docs/SESSION-LOG.md entries as they are.
4. Keep the Audio Sprite Packing Rule and the Image and Voice Compression Rule as they are.
5. From now on, at the end of each task, report how many files the task added or changed and their total size.
6. Change no code, art or audio.
7. Housekeeping: add a docs/SESSION-LOG.md entry.

Done when:
- BUILD.md says the 150 file and 15 MB numbers are per sync.
- No current rule applies them to the whole repo.
- Only documentation files changed.
```

CLAUDE TESTS AFTER:
- Diff shows only documentation changes; rule and decision lines match.

---

## S-07: Make Mr. Scott's difficulty numbers the standard

Status: tested (passed, Claude Test 5, Nov 27)
Goes with: CHECKLIST Step 2; Mr. Scott's dial test, Nov 27

His dial settings: Easy health 50, speed 90. Normal health 60, speed 90. Hard 100, 100. Expert health 100, speed 110, creatures 110. Extra words 0 on all four.

PASTE INTO AI STUDIO:

```
Task: Mr. Scott tested the difficulty dials and chose new standard numbers for every level. Build them into the difficulty presets, so the game plays his way with all dials at their default of 100. Do only this task.

1. In src/data/level1.ts add a countMult number to DifficultyConfig, then set DIFFICULTIES to exactly:
   - easy: hpMult 0.38, speedMult 0.828, countMult 1.0
   - normal: hpMult 0.504, speedMult 0.855, countMult 1.0
   - hard: hpMult 0.92, speedMult 0.98, countMult 1.0
   - expert: hpMult 1.0, speedMult 1.1, countMult 1.1
2. In startNextWave in src/game/CanvasBattleEngine.ts, apply the preset countMult together with the count dial, rounding once: for creatures that are not bosses, count = Math.max(1, Math.round(baseCount * preset countMult * dial countPct / 100)). Boss counts never change. Keep the existing local wave countMult for bonus and endless waves working as it does now (rename it if the names are confusing). This applies to every level and every wave, including bonus and endless waves.
3. Change the four desc texts to exactly:
   - easy: "Weakest creatures, so students can focus on reading."
   - normal: "Balanced for steady runs."
   - hard: "Tough waves that reward smart upgrades."
   - expert: "The most, fastest and strongest creatures for veteran Rift Runners."
4. Keep the Builder Mode dials. All of them stay at default 100 (extra words 0), and Reset to default returns to 100.
5. Do not change anything else: no level data, creature stats, defenders, crystals, words between waves, speech checking or save data.
6. In BUILD.md "Mr. Scott's decisions", add: "Nov 27: standard difficulty for all levels is Easy health 0.38 and speed 0.828; Normal health 0.504 and speed 0.855; Hard health 0.92 and speed 0.98; Expert health 1.0, speed 1.1 and creature count 1.1. This replaces the earlier note to keep the Level 1 Hard and Expert numbers."
7. Housekeeping: npm run lint and npm run build; add a docs/SESSION-LOG.md entry.

Done when:
- With every dial at 100, Easy and Normal creatures are clearly weaker and a little slower than before.
- Hard plays exactly as before.
- Expert creatures are a little faster, and bigger groups have more creatures.
- Boss counts are unchanged.
```

CLAUDE TESTS AFTER:
- Run commit b4049ab with his dial settings and the new build with default dials: counts, health and speed match on all four difficulties in several levels, including bonus waves (health may differ by 1 from rounding).
- Boss counts unchanged; dials still default to 100.

---

## S-06: Level names and the silent e rule get recorded voices

Status: tested (passed, Claude Test 5, Nov 27; Mr. Scott's listening check pending)
Goes with: CHECKLIST Step 4; Test 3 voice problem 3

PASTE INTO AI STUDIO:

```
Task: record the missing level name lines and the silent e rule line in the Leda voice. Do only this task.

1. Generate these clips with Leda, calm and clear. Say exactly this text, nothing added.
   - rule.magice.v1: "When a silent e sits at the end, it makes the vowel say its long name."
   - level.w1-l1: "Thornwood Edge"
   - level.w1-l2: "Bramble Crossing"
   - level.w1-l3: "Hollow Bridge"
   - level.w1-l4: "Sunless Ruins"
   - level.w1-l5: "Thornking's Heart"
   - level.w2-l1: "Ashgate Outpost"
   - level.w2-l2: "Smelter Causeway"
   - level.w2-l3: "Ironrift Crossing"
   - level.w2-l4: "Crucible Bastion"
   - level.w2-l5: "The Furnace Core"
   - level.w3-l1: "Dawnbreak Terrace"
2. Batch the lines into as few TTS requests as you can. Add them to public/assets/audio/ui/sprite.mp3 (64 kbps mono) with entries under "en" in public/assets/audio/ui/manifest.json using those exact ids. Do not shift or change any existing clip.
3. Keep the repo under 150 files: add no loose audio files. Report the tracked file count and total size before and after.
4. This is not cutscene or story narration. Do not record the level story paragraph or touch any cutscene.
5. Do not change anything else.
6. Housekeeping: npm run lint and npm run build; add a docs/SESSION-LOG.md entry.

Done when:
- The speaker on every level card says the level name in Leda's voice.
- The silent e Sound Rule card reads its rule line in Leda's voice.
- Older clips (Wave 1, Final wave, Mega Forge) still sound right.
- If you could not generate a clip, say which one. Do not substitute the computer voice or another voice.
```

CLAUDE TESTS AFTER:
- All 12 ids in the manifest, clips inside the sprite length, old entries unchanged.
- `robot_voice_check.py`, plus level card speaker and silent e card: no computer voice.
- File count and size.

---

## S-05: Walkthrough steps get a recorded voice

Status: tested (passed, Claude Test 5, Nov 27; Mr. Scott's listening check pending)
Goes with: CHECKLIST Step 4; Test 3 voice problem 2

PASTE INTO AI STUDIO:

```
Task: record the 7 Level 1 walkthrough steps in the Leda voice. Do only this task.

1. For each step in WALKTHROUGH_STEPS (src/App.tsx), record one clip with Leda, calm and clear. Say the title, pause briefly, then the body, using the exact words in the code today. Say "Rift Locks and Hero Powers" for the "&" in step 6. Do not rewrite any text.
2. Batch the lines into as few TTS requests as you can. Add them to public/assets/audio/ui/sprite.mp3 (64 kbps mono) with ids walk.step1 through walk.step7 under "en" in public/assets/audio/ui/manifest.json. Do not shift or change any existing clip.
3. In src/components/BattleHUD.tsx, make the "Hear tutorial step" button call sound.speakUI with the id walk.step plus the step number, with the title and body as fallback text.
4. Keep the repo under 150 files: add no loose audio files. Report the tracked file count and total size before and after.
5. This is tutorial audio. It is not cutscene or story narration, so the cutscene pause does not block it. Touch no cutscene.
6. Do not change anything else: no walkthrough order, text, highlights or Spanish text.
7. Housekeeping: npm run lint and npm run build; add a docs/SESSION-LOG.md entry.

Done when:
- All 7 speaker buttons play Leda's voice, and each clip matches the words on screen.
- No clip is cut off or runs into the next one.
- If you could not generate a clip, say which one. Do not substitute another voice.
```

CLAUDE TESTS AFTER:
- walk.step1 to 7 in the manifest, old entries unchanged.
- `robot_voice_check.py`: walkthrough speaker shows no computer voice.
- File count and size.

---

## S-04: Hero powers use the recorded voice

Status: tested (passed, Claude Test 4, Nov 27)
Goes with: CHECKLIST Step 4; Test 3 voice problem 1

PASTE INTO AI STUDIO:

```
Task: make the three hero powers play their recorded voice clips instead of the computer voice. Do only this task.

Cause: castHeroPower in src/game/CanvasBattleEngine.ts sends the speech ids power.rally, power.meteor and power.freeze. public/assets/audio/ui/manifest.json has the recordings under hero.rally, hero.meteor and hero.freeze, so the game never finds them.

1. Change the three ids in castHeroPower to hero.rally, hero.meteor and hero.freeze.
2. Keep the on-screen messages exactly as they are.
3. Tell me what words each of the three existing clips says, if you know from how they were made. If a clip says something that does not fit its power, tell me and do not re-record it yet.
4. Do not change anything else: no audio files, numbers, gameplay, speech checking or save data.
5. Housekeeping: npm run lint and npm run build; add a docs/SESSION-LOG.md entry.

Done when:
- Rally, Meteor and Time Freeze each play a recorded clip. No computer voice.
- The messages on screen look the same as before.
```

CLAUDE TESTS AFTER:
- `robot_voice_check.py`: all three hero powers show no computer voice.
- Diff: only the three ids and the session log changed.

---

## S-03: Top bar fits small Chromebook screens

Status: tested (passed, Claude Test 3, Nov 27)
Goes with: CHECKLIST Step 5; Test 1 problem 8

PASTE INTO AI STUDIO:

```
Task: stop the battle top bar from overlapping on small screens. Do only this task.

Problem: at a 1093 x 614 window (a Chromebook at 125% zoom), the pause button covers the "Send now" part of the wave button in the top bar of src/components/BattleHUD.tsx.

1. Make the top bar fit with no overlap at every window size from 1024 x 576 up to 1920 x 1080.
2. When the window is narrower than 1200 pixels, the hero power buttons (Rally, Meteor, Freeze) show only their icon and charge count (for example "12/15" or "GO!"), and their name moves into the button's title tooltip and aria-label. Wider windows look exactly as they do now.
3. Every top bar button keeps a tap target of at least 32 by 32 pixels.
4. Do not change anything else: no gameplay, numbers, text, Teacher Mode, speech or save data.
5. Housekeeping: npm run lint and npm run build; add a docs/SESSION-LOG.md entry.

Done when:
- At 1093 x 614 and at 1024 x 576, every top bar button is fully visible and none overlap, including "Send now", pause, speed, help, settings, Stop and the Teacher Mode badge.
- At 1366 x 768 the top bar looks the same as before.
```

CLAUDE TESTS AFTER:
- Screenshots and button-overlap check at 1024 x 576, 1093 x 614, 1366 x 768 (student view and Teacher Mode).

---

## S-02: Builder-only difficulty dials (replaces the earlier Easy and Normal balance prompt)

Status: tested (passed, Claude Test 3, Nov 27)
Goes with: CHECKLIST Step 2

Why it changed: Mr. Scott played Easy and Normal and is happy with all four difficulties as they are (Nov 27). He wants dials only for himself while building future levels. Teachers and students never see or change them.

PASTE INTO AI STUDIO:

```
Task: add a Builder Mode with difficulty dials, for the game builder only. Do only this task. With every dial at its default, the game must play exactly as it does now on all four difficulties.

1. Builder Mode
   - In src/lib/metrics.ts add a constant BUILDER_CODE = "runner-build". It is not a setting and is not shown or changeable anywhere in the game.
   - In the Teacher Tools code box (src/components/SettingsModal.tsx), typing BUILDER_CODE turns on Teacher Mode AND Builder Mode. The teacher code still turns on Teacher Mode only.
   - Builder Mode lives in React state in src/App.tsx only, like Teacher Mode. It is never saved and turns off on every page load.
   - While Builder Mode is on, the amber badge reads "Builder Mode on" instead of "Teacher Mode on".

2. Difficulty dials (shown only in Builder Mode)
   - In Settings, add a "Difficulty dials" panel with one row each for Easy, Normal, Hard and Expert.
   - Each row has 4 number fields: Creature health %, Creature speed %, Number of creatures %, Extra words between waves.
   - Defaults: 100, 100, 100, 0 for every row. These multiply on top of the current DIFFICULTIES values in src/data/level1.ts, which do not change.
   - Allowed ranges: health 25 to 300, speed 50 to 200, number 25 to 300, extra words -5 to 10.
   - A "Reset to default" button sets every row back to 100, 100, 100, 0.
   - A "Copy dial values" button copies a short text table of all four rows to the clipboard.
   - Dial values are kept in React state only. They are never saved, and they reset on page load. Do not add any localStorage keys.

3. Apply the dials in one place each, so they work on every level, now and future:
   - Health and speed: where creatures are spawned in src/game/CanvasBattleEngine.ts, multiply on top of the existing hpMult and speedMult.
   - Number of creatures: where wave groups are queued in src/game/CanvasBattleEngine.ts, multiply each group's count and round to the nearest whole number, minimum 1. Bosses are never removed or reduced.
   - Extra words: write one helper function that returns words between waves (the level's waveEvery plus the dial, never below 3 and never above 15). Use it everywhere waveEvery is read: the top bar wave counter, the Rune Forge and the engine. Rift Lock targets do not change.
   - Never change difficulty during a battle based on how the student is doing.

4. Do not change anything else: word lists, crystal rewards, speech checking, voice fits, Spanish supports, Runner Basic Training, defender stats, wave definitions in the level data, Teacher Mode tools, save data keys, Copy Teacher Note.

5. Housekeeping: npm run lint and npm run build; add a docs/SESSION-LOG.md entry; add to "Mr. Scott's decisions" in BUILD.md: "Difficulty dials are a builder-only tool behind Builder Mode. Teachers and students never see them. Good dial values get written into the game as the real numbers, then dials go back to default. Builder Mode and the dials are removed before release."

Done when:
- A fresh page load shows no dials and no Builder Mode, and Teacher Mode with the teacher code shows no dials either.
- Code runner-build shows the "Builder Mode on" badge and the Difficulty dials panel.
- With all dials at default, Level 1 wave 1 on every difficulty has the same creatures as before (Hard: 10 Rift Wisps and 4 Thornbacks, 8 words to the first wave).
- Setting Normal "Number of creatures" to 50% gives half as many creatures in Level 1 on Normal and no change on the other three difficulties.
- Setting Normal "Extra words" to 2 makes the top bar count 2 more words to the first wave on Normal only.
- Reloading the page turns Builder Mode off and puts every dial back to default.
```

CLAUDE TESTS AFTER:
- Student view and Teacher Mode show no dials; builder code shows them.
- Wave counts and words-to-wave match the level data on all four difficulties at default, in Level 1 and one World 2 level.
- One dial change at a time affects only its own difficulty; reload clears everything; no new localStorage keys.

---

## S-01: Teacher lock for test and setup tools

Status: tested (passed, Claude Test 2, Nov 27)
Goes with: CHECKLIST Step 1; Test 1 problem 1

PASTE INTO AI STUDIO:

```
Task: put every test and setup tool behind a Teacher Mode, so students never see them. Do only this task.

Why: students can see the Playtest buttons (free crystals), the cutscene preview links, the lock Clear buttons, Unlock All Levels and Reset Placement. Students will find them in minutes, skip the reading, and the teacher data becomes meaningless.

1. Add Teacher Mode.
   - In src/lib/metrics.ts settings, add teacherCode (string, default "rift2026"). Do not add a saved "teacher mode on" flag.
   - Teacher Mode lives in React state in src/App.tsx only. It starts off every time the page loads, so a student never inherits it.
   - In src/components/SettingsModal.tsx, add a "Teacher Tools" button at the bottom. Tapping it asks for the teacher code. A right code turns Teacher Mode on. A wrong code shows "That code did not work." and nothing else.
   - While Teacher Mode is on, show a small amber badge "Teacher Mode on" in the top bar of the title screen and the battle screen, with a "Turn off" button.
   - In Teacher Mode, Settings shows a "Change teacher code" field (4 to 20 letters or numbers).

2. Hide these unless Teacher Mode is on (remove them from the page, do not just grey them out):
   - The Playtest panel (Fluent, Steady, Guided) in src/components/RuneForgePanel.tsx, about line 1223.
   - The Opening Scene, Victory Scene and Defeat Scene links in the title header, and the "Preview Opening / Victory / Defeat" links at the bottom of the title screen (src/components/TitleScreen.tsx, about lines 112 to 125 and 660), plus the "Preview" tags on level cards (about line 371).
   - Every lock Clear button: src/components/BattleHUD.tsx (about lines 659, 695 and 734) and src/components/TitleScreen.tsx (about line 571).
   - Unlock All Levels and Reset Placement in src/components/SettingsModal.tsx (about lines 311 to 346). The Unlock All Levels setting itself stays saved as it is now, so a teacher can open levels on a student's device and leave.
   - The "Load MP4" button in src/components/CutscenePlayer.tsx (about line 279).
   - Any other button whose only job is testing or previewing that you find while doing this. List each one in the session log.

3. Do not change anything else. These must keep working exactly as they do now: Rune Forge words and crystals, SAY IT and speech checking, Listen and Pick, Quick Voice Check and voice fits, Spanish and ELL supports, Sound Rule cards, the walkthrough, waves and balance numbers, difficulty choice, Runner Basic Training, save data (do not rename any localStorage keys), and Copy Teacher Note.

4. Housekeeping: run npm run lint and npm run build and fix any errors. Add a docs/SESSION-LOG.md entry. Add this rule to BUILD.md section 3: "Student screens show no test or setup tools. Every new test, preview or unlock tool goes behind Teacher Mode." Also add this rule to BUILD.md: "Cutscene pause: do not create or regenerate any cutscene images, narration or scripts until Mr. Scott says the rest of the build is finished. Cutscenes will be redone as static files as the last step." Keep the repo under 150 files; this task needs no new files.

Done when:
- A fresh page load shows no Playtest panel, no scene preview links, no Clear buttons, no Unlock All Levels, no Reset Placement and no Load MP4.
- Settings, Teacher Tools, code rift2026 shows all of them again plus the amber "Teacher Mode on" badge.
- Reloading the page turns Teacher Mode off.
- A wrong code shows "That code did not work."
- Level 1 still plays start to finish in both SAY IT and Listen and Pick.
```

CLAUDE TESTS AFTER:
- Fresh load at 1366 x 768 and 1093 x 614: none of the listed buttons in the page (search all visible buttons, including inside Settings and the cut scene player).
- Wrong code, right code, reload: Teacher Mode turns on and off as described.
- Scripted run of Level 1 still forges words, builds defenders and launches waves. No new console errors.
- Diff check: only the files named above changed, and no localStorage key was renamed.
- Repo still under 150 files and its size did not grow.
