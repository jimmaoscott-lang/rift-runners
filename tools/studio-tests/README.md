# Studio test scripts

Reusable scripts for testing the AI Studio build. Use these instead of writing new ones each session.

Setup (once per session):
1. Clone `jimmaoscott-lang/rift-runners-studio` read only, `npm install --legacy-peer-deps`, `npm run lint`.
2. `VITE_BASE_PATH=/rift-runners-studio/ npm run build`
3. Copy `dist` to `/home/claude/srv/rift-runners-studio` and serve `/home/claude/srv` on port 8765 (`python3 -m http.server 8765`).

Scripts (run with `python3 -I`, Playwright plus `/usr/bin/google-chrome`):
- `screen_check.py WIDTH HEIGHT TAG`: opens Level 1, screenshots the battle, lists visible buttons, measures frame rate. Use 1366 768 and 1093 614.
- `playtest_level.py DIFFICULTY ACCURACY TAG MINUTES`: plays Level 1 as a scripted student through Listen and Pick. ACCURACY is the share of words right on the first try (1.0 strong reader, 0.6 struggling reader). It waits 1.7 seconds before each Forge, places defenders near the trail, uses hero powers, and never upgrades, so it plays a little worse than a person.

- `builder_dials_check.py`: S-02. Dials hidden from students and teachers, default creatures match the earlier build (serve it on port 8766), one dial at a time, limits, reset, reload.
- `topbar_check.py`: S-03. Top bar overlap, clipping and button size at six window sizes.
- `robot_voice_check.py`: lists lines that fall back to the computer voice (walkthrough speaker and hero powers).
- `dump_words.ts` and `word_check.py`: Test 9 word list check. From the Studio folder run `node_modules/.bin/tsx <this folder>/dump_words.ts` (writes `/home/claude/tests/studio_words.json`), then `python3 tools/studio-tests/word_check.py`. Checks decodability per level, tiles, heard choices (sound-alike, pin/pen, blocked words), runes that are real words, and placement probes. Run it before any level with new words ships.

Screenshots go to `/home/claude/tests/shots/`. The scripts find the current word and sound choices by reading the game's React state; if a Studio update renames those, fix the script before trusting a result.
- `lab_variant.ts`: headless Balance Lab what-if runs (Nov 28). Runs the Studio's own sim and bot on a scratch copy with a changed Cinder Imp, Cinder Imp count, balance or startCrystals. Usage is in the file header. Its baseline output matched Mr. Scott's pasted Run 2 exactly, so it can test a balance idea before any prompt is written.
- `wavevar.ts` and `runvars.py` (Dec 2): wave what-ifs. `wavevar.ts` runs the Lab robot on one cell over several rolls with a JavaScript patch applied to the level (`L`), for example fewer creatures per group. `runvars.py LEVEL DIFF FILE` runs a list of `BAL|TAG|PATCH` lines two at a time (env `SEEDS=101,...,808`). Copy both to `/home/claude/tests/` and run from there.
- `tutorial_cancel_check.py W H TAG` (Dec 2): S-38. Plays the Level 1 tutorial to step 8, right-clicks inside the spotlight, checks step 7 comes back, then places the Archer.
- `tutorial_end_check.py W H TAG MODE` (Dec 2, S-54): plays the whole Level 1 tutorial and checks the ending. MODE read, early, during or skip.
- `intel_word_voice_check.py W H` (Dec 2): S-39. Opens Intel in Level 1 and taps every card word; reports any computer voice.
- `diag2.ts`, `diag3.ts`, `runv.py`, `mk.py` (Dec 2, wave redesign): `diag2.ts LEVEL DIFF BAL SEEDS` splits the Lab Anchor into best plan and 75th-percentile ("good") plan and lists the most-leaked creature (env `PATCH_FILE`, `ACC`, `V=1` per roll). `diag3.ts` shows the wave where random plans lose and income before Wave 1; it needs the scratch copy's `src/balance/bot.ts` return to include `allEvaluated` (one-line edit in the scratch copy only). `runv.py LEVEL DIFF FILE` runs variant blocks (`=== BAL TAG` then a JS patch on `L`) two at a time; `mk.py NAME BALS 'wavesjs'` writes such blocks. Copy to `/home/claude/tests/` and run from `/home/claude/tests/scratch`.
- `diag4.ts` and `diag5.ts` (Dec 2): per-wave Anchor loss and leaks for the best and good plans; diag5 shows every word roll (needs the scratch bot.ts to also return `bestMulti: bestOptMulti.results, goodMultiR: goodMulti.results`). `impfix.py COUNT DELAY BALS` writes variants whose Expert list is the main waves with Wave 1 Cinder Imps trimmed.
- `allcells.ts` (Dec 2, Test 30): runs every level and difficulty like the Lab at the target reader, one Lab seed (env `LABSEED`, default 101; `LEVELS` comma list). Prints level, difficulty, random plans win, its target, Lab W and A. Copy to `/home/claude/tests/` and run from `/home/claude/tests/scratch`.
- `victory_finish_check.py W H TAG MODE` (Dec 2, S-55): skips the intro and tutorial, finds the engine in React state and forces an ending. MODE milestone, surge, nobonus, loss or calm (reduced motion). Reports the hold timeline, panel buttons, lit stars, fade overlays, results and how many times the win was reported.
- `w3l2_open.py` (Dec 2): helper. `open_level(browser, W, H, world, level, diff, reduced)` unlocks all levels through save data, opens that level and finds the engine as `window.__eng`. Reuse it for any level test.
- `s56_58_engine.py W H TAG` (Dec 2, Test 37): W3-L2 placement grid and Spike Pit check drawn on the map (shots/s56_place_TAG.png), creature walk, armor and acid damage table, troll healing timeline, acid never hitting fliers. `s57_spec.py`: buys both Acid specialties. `s58_sparks.py`: healing sparks with and without Reduced Motion. `overlay.py`: draws a level's road and no-build boxes on its map image (edit the level name inside).
- `w3l2_waves_s59.js`: the S-59 Stonewatch Pass wave list as a `wavevar.ts` patch.
- `s59_61.py` (Dec 3, Test 38): screenshots of W3-L2, W3-L1 and W1-L1 at both sizes, Loadout pictures, Wave 1 and 2 scout timing.
- `bar_check.py` (Dec 3): measures the bottom bar at both sizes, Spanish captions off and on (its in-page FIX block is the S-62 trial).
- `w3l3_list.py` (Dec 3): the W3-L3 Skyreach Bridge list (S-65) with IPA and each word's vowel sound key. Adds it to the dump as w3-l3, runs word_check.py and lists clips missing from the manifest. `word_check.py` now allows review words whose pattern was taught in an earlier level (no lock).
- `s62_63.py` (Dec 3, Test 40): bottom bar buttons on or off screen at both sizes, Spanish captions off and on; screenshots of W2-L3 to W2-L5, W3-L1 and W3-L2 for the Rift Anchor and Rift labels.
- `s64_speech.mts OLD NEW` (Dec 3, Test 41): made-up Azure results for u_e, e_e, a_e, i_e, o_e and short vowel words through two copies of speech.ts. Make the old copy with `git archive <commit>^ src` into a scratch folder with a node_modules link.
- `s65_ju.mts SPEECH` (Dec 3): the same with Azure's combined "ju" sound (cube, cut for cute, hub for hube). Before S-68 every case passes; after S-68 only cube should.
- `s65_compare.py` (Dec 3): compares the dumped w3-l3 with `w3l3_list.py` field by field and lists missing clips. Run dump_words.ts first (it expects the Studio at /home/claude/jimmaoscott-lang/rift-runners-studio; a symlink works).
- `s65_soundkeys.py` (Dec 3): records which sprite clips play for Slow blend, Forge tiles and the rule card after a miss, by hooking AudioBufferSourceNode.start and matching offsets to both manifests. Swaps in a word through the Forge's React state.
- `s67_badges.py` (Dec 3): old save migration, forced wins and losses by difficulty (`finishBattle`), reload, badge and difficulty button layout at both sizes.
- `w3l2_open.py` now matches difficulty buttons by the start of their name (S-67 added "✓ won" and "not yet" to them).
- `s69_71.py W H TAG` (Dec 3, Test 42): W3-L3 placement grid, trail snap and walk drawn on the map (shots/s69_place_TAG.png), then Fire Foam (fliers, maxHits, foam timer, lingering slow, Wildfire vs troll regen, Mega Splatter), frostproof hound (Frost ring, Glacier, Blizzard, Time Freeze, spikes, foam) and wyvern damage by defender. `s70_bar.py W H [es]`: bottom bar cards fully on screen or overlapped. `s71_intel.py W H`: taps every word on the Rime Hound and Spire Wyvern Intel cards (needs them in a wave).
- `rund.py LEVEL FILE` (Dec 3): runs `diag2.ts` jobs two at a time; FILE lines `DIFF|BAL|TAG|PATCHFILE`; env SEEDS, V=1 for per-roll lines. Run from /home/claude/tests with diag2.ts and a `scratch` link there. `w3l3_waves_s73.js`: the S-73 wave list as a patch.
- `rail_knobs.py`, `rail_stack.ts`, `allcells_rail.ts`, `diag2_rail.ts` (Dec 3, Test 44): run `rail_knobs.py` on the scratch sim.ts, then use env RAIL_FALLOFF, RAIL_STEP (STEP_DIFFS), IGNITE, BURNMULT. `rail_stack.ts` plays hand-made W3-L3 plans (wall6, wall8, his, one) with the robot's settings (env DIFF, BAL, SEEDS, PLANS). `diag2_rail.ts` is diag2 with the knobs (MIX=1 prints best and good plan towers). Copy to /home/claude/tests.
- `roster.ts` (Dec 3): dumps every defender and creature from the scratch copy's level1.ts as JSON (used to write docs/ROSTER.md).
