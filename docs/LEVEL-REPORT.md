# Level Report (kills and "Got past")

Decided by Mr. Scott, December 5, 2026. Prompts S-90 to S-93 in `docs/STUDIO-PROMPTS.md`. Checklist: "Level report" under Features still to come.

Mockups (approved Dec 5): Design canvas "Rift Runners Wave Report Mockups", https://claude.ai/artifact/GrZuFRqnLC81yTqCQ2B6XM (four screens: Win, Loss, Report hidden, Weapons panel). The plain green field and tan path in the mockups stand in for the real painted battlefield.

## What it is
- A short report after every level ends, win or loss, before the cutscene. It never shows during a wave (Mr. Scott first said "end of wave" but meant end of level).
- Display only: no change to balance, damage, wave timing or crystals. Safe to build alongside the Power Plan.
- Why: students see which weapons carried the level and which creatures got past, so they can plan their defense on a replay. Matching defenders to creatures is the core of the game.

## Layout
- Real battlefield frozen as a still image (battle loop stopped, creature and effect objects freed), with all placed towers, under one dark see-through layer (about 70%). Report cards solid on top. (Mr. Scott picked dimming the battlefield; least work and easiest to read.)
- Title: "You win!" or "Try again!" plus world, level, difficulty.
- Left card "This level": one row per weapon used, icon first, small name, big number labeled "Kills". Support towers (Frost Totem, Golem, future slow or block towers) show "Slow" or "Stop" instead, since they rarely land the last hit. Sorted most to least.
- Right card "Got past" (only if something got through): creature icon, name, big number. Tap a row to open that creature's intel card. No hints or tower suggestions (same rule as Expert: students figure it out).
- Existing mastery summary stays on this screen.
- Buttons: win "Next" (to the cutscene). Loss "Map" (level select: title page level cards for now, the world map once built) and "Play again".
- No narrator audio.

## Low readers
- Short words only, no sentences. Labels: "Kills", "Slow", "Stop", "Got past", "Total", "Hide report", "Show level report", "Next", "Map", "Play again".
- Icons and big numbers carry the meaning.
- Font in the mockups is Lexend (made for easier reading); the game's own font is fine.
- Open idea, not decided: tap any label to hear it, like tap-a-word.

## Hide and show
- Default on. Big "Hide report" button at the top right. Hiding is saved with the student's progress, so later levels skip it.
- When hidden, the end screen shows a "Show level report" button at the bottom; tapping it opens the report and turns the setting back on.

## Lifetime totals
- Weapons side panel: each weapon shows "Total" (all levels, all time), saved with progress so it carries between devices.
- Tap a placed tower during a level: "Kills" plus that tower's count for this level.

## Memory and saving
- Kill counts are a few hundred bytes to a couple of KB per student. No browser memory or storage concern.
- Real save risk: school Chromebooks may clear browser data at sign-out (guest mode always does). S-93 asks AI Studio to report how saving works; then test with the student login (play, sign out, sign in, check progress and totals).

## Balance Lab bonus
- The same counts can show which weapons carry each level (the Rail question in the Power Plan).
