# Power Plan: one difficulty curve for all 8 worlds

Approved by Mr. Scott, December 4, 2026. Written by Claude (director, Opus).

## Why

Each level has been tuned on its own, and every time a new tower shows up something breaks (Golem kill box, then the Rail wall, now Piercing Rail carrying every Rail-era Expert level). Mr. Scott: the game has to feel the same all the way through, never too easy then too hard, or kids quit. So the whole curve gets planned on paper first, the robot tests the plan, and then levels are built from it.

## Rules the plan must meet

1. **Steady ramp.** Each difficulty has one target, the same in every level: Expert about 8 to 12 tries for a strong player, Hard 3 to 5, Normal 2 to 3, Easy 1 to 2. Robot best plan Anchor follows the ramp in `docs/BALANCE-RESULTS.md`.
2. **Every world adds a new problem, and gives the tool to solve it.** Fliers, armor, healers, camo, splitters, swarms, bosses. Creatures get stronger, and so do towers.
3. **No tower carries a world.** The robot's must-have alarm (leave-one-out) must pass: every level on Hard and Expert has at least two different winning plans, and at least one without the newest tower.
4. **Big upgrades are rewards.** Top specialties (Piercing Rail first) unlock at a planned point, not on day one. Each unlock is placed where the next world's creatures need it.
5. **Maps are part of the power budget.** Where the trail bends back on itself, one tower covers it in two or three places and its damage counts two or three times (Mr. Scott, Dec 4). Each map gets a coverage score (step 1b) and the plan sets how much coverage each world allows, so a generous map never turns a level easy and a stingy one never turns it into a wall. Proof it matters: the new Stonewatch Pass map alone moved W3-L2 Expert from on target to 0% random plans win (Dec 2).
6. **Reading stays the main income.** The plan counts crystals from reading at 40, 60, 80 and 100% accuracy, then sizes waves to that income.
7. **Expert is hard for Mr. Scott,** the strongest player we have. Where the robot and his play disagree, his play wins, and the robot gets fixed.

## Steps

1. **Power sheet (Opus, one session).** A spreadsheet (Sheets artifact) with one row per level for all 8 worlds:
   - towers and upgrades available (new this level, unlocked as a reward),
   - creatures and their traits (health, armor, speed, flying, camo, healing),
   - the problem this level teaches and the counter that answers it,
   - crystals earned per reader, the total creature health per wave, and the damage a fair plan can buy (power budget),
   - difficulty targets per level.
   Sources: `docs/ARSENAL.md` (schedule for Worlds 1 to 8), `docs/ROSTER.md` (built numbers), `docs/WORLD3-PLAN.md`, today's game data.
1b. **Map coverage score (Opus, same session as step 1).** For every built map, measure from its trail and buildable ground: for each tower range (short, medium, long), how much trail the best spot covers, how many spots cover two or more stretches of trail, how far the trail runs before the first good kill zone, and the total trail length (Mr. Scott, Dec 4: a shorter trail is harder, less time to fight). Length and coverage are turned into seconds for each creature speed: seconds on the trail, and seconds inside each tower's reach. Seconds in reach times tower damage is what the plan budgets. Put the scores in the sheet. Plan Worlds 4 to 8 maps as simple trail sketches with a target score before any art is made; AI Studio paints a map only after its sketch passes.
2. **Robot test on paper (Opus, one or two sessions).** Put the planned towers and creatures into a scratch copy of the Studio code, run each planned world on today's maps as stand-ins, all four difficulties. Check: ramp, must-have alarm, dead towers, and that each unlock lands where it is needed. Fix the sheet until every world passes.
3. **Mr. Scott decides game feel.** Which upgrades are rewards and when, which towers feel too early, anything the sheet leaves to taste. Claude sets the numbers.
4. **Lock the plan.** The sheet becomes the source of truth. AI Studio gets the numbers with each level's prompt.
5. **Retune Worlds 1 to 3 once, to the plan.** This replaces the rest of robot fix plan step 7 and step 8 (Piercing Rail timing, Rail limits).
6. **Build World 3 Levels 4 and 5, the boss level, then Worlds 4 to 8** from the locked plan. Each level arrives with its numbers set; tuning is one health number per difficulty plus Mr. Scott's playtest.

## Locked plan (December 9, 2026)

Steps 3 and 4 are done. Mr. Scott made the game-feel calls (Dec 9); Claude set the rest. From here the plan does not change without a new decision from Mr. Scott or a failed test.

**Game feel (Mr. Scott, Dec 9):**
1. **Piercing Rail stays open from W2-L2**, where it is now. It is not held back as a World 4 reward. The Rail already hits 15% softer, kills are capped, and no level needs it to win.
2. **Reward upgrades as planned.** A new tower's first upgrade path (specialty A) opens at Level 1 of the next world. The second path (B) opens with the tower. Rewards by world start:
   - W4-L1: Storm Flak, Firestorm
   - W5-L1: Chain Harpoon, Twin Laser, Cluster Mortar
   - W6-L1: Deep Freeze, Swarm Rockets, Rainbow Prism, Plasma Storm
   - W7-L1: Drone Swarm, Cluster Missiles, Sweeping Orbit
   - W8-L1: Arc Spear, Gamma Burst (Nanite Cloud's place), Ion Storm, Ghost Round
   Towers with no reward path: Sentinel Lens, Poison Fog, Net Launcher, Shock Trap, Sonic Cannon, Radar Tower, Chrono Tower and every World 8 tower (both paths open with the tower).
   This touches World 3: when The Silver Crown and Stormspire Keep get their own towers, Storm Flak and Firestorm show as locked with "Opens in World 4".
3. **No breather waves.** Waves inside a level keep climbing as built. Wave labels for the robot (Gemini gap 3) are intro, normal, test, spike and boss.

**Claude's calls (Dec 9):**
4. **World 4's second rift opening:** its first two waves at W4-L1 come from one opening at a time (first the old one, then the new one), then both. A new problem appears alone first, the same rule as scout-first for new creatures. The Lab has not modeled two openings yet; the W4-L1 brief tests this and adds the 20 to 30% power cut only if the robot says it is needed.
5. **Fix D reaches the real game at step 5.** The Lab's Worlds 4 to 8 numbers were tested with D on the built long-range towers (Rail Turret, Piercing Rail, Shatter Coil, Sharpshooter, Inferno Mortar, Overcharge Beam) and Piercing Rail hitting 3 in a line. The real game still has the old damage and pierce 4. If World 4 were built first, those towers would change strength between worlds and the World 4 numbers would not hold. So step 5 puts D and pierce 3 into the game (on top of the Rail x0.85) and retunes World 1 to 3 health so each level plays about as hard as now, the same way fix round 4 did. Mr. Scott's Expert feel from Dec 7 to 9 is the target.
6. **Unchanged and decided before:** economy (reading 60%+, kill cap by world, reading pay x1.15 a world from World 4); rule 3 (strict on Hard, best plan on Expert); Rail x0.85; Golem killbox left alone until World 4 is built (then check).

**Source of truth:**
- Numbers: the Balance Lab's planned data in the Studio repo at b21e770 (`src/balance/planned/plannedDefs.ts`, `plannedLevels.ts`), which hold every tested tower, creature, wave list and starting health for W3-L4 to W8-L5. A level's prompt copies its numbers from there.
- Plan and notes: `docs/power-plan.xlsx` (Locked tab added Dec 9). The claude.ai sheet is the Dec 5 view; where it disagrees, the xlsx and the Lab win.
- Tests: `docs/balance-sweeps/2026-12-09-power-plan-after-round4.md` (every Hard cell passes rule 3, every Expert cell 100).

**Still open, not blocking the lock** (done when each world is built):
- Closest-call number and wave labels in the robot (Gemini gaps 2 and 3).
- The Harpoon's job (it overlaps the Rail; check at the W4-L1 brief).
- Watch W5-L1 Hard (Rail 70% of damage) and W8-L3 Hard Flamethrower (gap 13.8).
- Each world's maps still need a sketch with a coverage score of 0.9 to 1.1 before art (step 1b).

## Everything the sheet measures (Mr. Scott and Claude, Dec 4)

Map:
- Trail length, turned into seconds on the trail for each creature speed.
- Switchbacks: spots where one tower reaches two or more stretches of trail, turned into seconds in reach.
- Long straight runs: line towers (Piercing Rail) hit everything in a row, so straight trail feeds them the way switchbacks feed round towers. Likely part of why the Rail is so strong.
- Chokepoints (bridges, narrow passes) where a Golem or trap holds a whole group.
- Number of good build spots near the trail, and room left after the field limits.
- Distance from the rift to the first good kill zone (early waves) and from the last kill zone to the Anchor (no backup).
- Fliers follow the trail (Mr. Scott, Dec 4), so trail length and switchbacks count for them too. What changes is which towers can hit them.
- Later: more than one rift opening (World 4).

Creatures and waves:
- Health, armor, speed, flying, camo, healing, splitting, per world.
- Bunching: tight groups feed splash towers, spread-out groups starve them.
- Speed mix: fast creatures that pass slow ones arrive together at the Anchor.
- Anchor cost per creature that gets through.
- Time between waves, and crystals before Wave 1.

Player side:
- Crystals per minute from reading at 40, 60, 80 and 100% accuracy, including Mega Forge streaks and second-try pay.
- Tower damage, range, price, upgrade price, field limits, and which counters each creature.
- Hero powers (Rally, Meteor, Freeze): how much a well-timed one is worth, so Expert can ask for one.
- Kill crystals and wave-clear bonus (kept small, reading stays the main income).

Student side:
- First meeting with a new creature: scout alone first, intel card, then the real wave.
- Chromebook screen (1093 x 614): every good spot must be easy to see and tap.

## Gaps found in the Gemini balance report (Dec 5)

Mr. Scott had Claude check a Gemini report on tower defense wave balancing against this plan. Most of it was already covered (time in reach, power budget, spawn groups with gap and delay, reading-first economy, map coverage, armor cap, the Balance Lab). Four items were missing; Mr. Scott approved adding them (Dec 5).

1. **Breather waves (Step 3, Mr. Scott decides).** Inside every level, wave health only climbs (W1 waves run 1.0, 1.18, 1.4, 1.65, 1.95, 2.25). There is no easier wave after a hard one. Option: a sawtooth, where a lighter wave (or a swarm that pays well) follows each spike, so students get a win, rebuild and feel strong. Ties to rule 1 (kids quit when difficulty feels uneven). Decide whether to use it, and where (inside levels, between levels, or both).
2. **Closest-call number (Step 2, add to the robot).** The Lab records Anchor lost per wave, but not how far the lead creature got. A wave won with no Anchor lost might have been close or a walkover, and the Lab cannot tell. Add the furthest point any creature reached (0 to 1 along the trail) to each wave's results. Starting targets: 0.35 to 0.60 on normal waves, 0.65 to 0.85 on spike and boss waves. This may explain why the robot reads a little easy next to Mr. Scott's play.
3. **A job for every wave (Step 2, add to the sheet and the robot).** Label each wave: intro, normal, test (mixes known creatures), breather, spike or boss. The Lab grades each wave against the target for its label (item 2) instead of one target for the whole level. Labels go in the power sheet first, then in the level data when levels are retuned (Step 5).
4. **World 4 rift openings (Step 6, World 4 plan).** When a second rift opening first appears, its early waves either come from one opening at a time or carry 20 to 30% less creature power, since covering two paths costs more crystals early.

Not adopted from the report: its damage-margin rule (1.15x to 1.35x), its budget formula and its +8 to 12% health per wave. The Lab tests real plans, which is a better measure than those rules of thumb.

## Progress

- **Step 1 done (Dec 4-5):** sheet "Rift Runners Power Plan" (Sheets artifact, https://claude.ai/artifact/4nC1j7Xto4nPVeztX3Jn6R; copy in docs/power-plan.xlsx). 41 levels, 39 defenders, 73 creatures, targets and notes. Tools: tools/power-plan/.
- **Economy decided (Mr. Scott, Dec 4):** reading and lock bonuses earn at least 60% of crystals earned on every level and difficulty; kill crystals capped at 40 per wave; reading pay x1.0 in Worlds 1 to 3, then x1.15 a world (cap rises with it). With these, reading earns 78 to 85% on Expert and at least 61% everywhere.
- **Step 1b done (Dec 5):** Maps tab. Every trail takes the same time to walk in this game (pathUnitFactor 0.055), so a longer trail means less time inside each tower's reach; switchbacks add reach. Coverage score 0.74 (Stonewatch Pass) to 1.21 (Bramble Crossing). Planned maps get a target of 0.9 to 1.1. Tower power in the sheet now includes time in reach.
- **Biggest finding:** range is unpriced. Long-range towers get about 1.35x the time in reach of medium ones at no extra cost. That explains Inferno Mortar in World 1, Shatter Coil in Worlds 2 and 3, and Piercing Rail everywhere.
- **Step 2 started (Dec 5): World 4** on stand-in maps (docs/balance-sweeps/2026-12-05-power-plan-w4.md). Ramp reachable on all 20 cells, but rule 3 fails: Rails carry W4-L1, W4-L2 Expert and W4-L4; Poison Fog is a must-have on W4-L4; Net Launcher is unused.
- **Range fixes tested (Dec 5, docs/balance-sweeps/2026-12-05-step2-range-fixes.md):** long-range damage matched to time in reach (fix D) clears rule 3 on 9 of 10 World 4 cells and 4 of 5 World 2 to 3 Expert levels; Poison Fog stops being a must-have. Price (P) and locking Piercing Rail (L) do not. Half-strength D is not enough. Cost: World 2 and 3 Expert health drops about 40 to 55% at step 5. Leftovers W2-L5 and W4-L1 need a second armor plus flier answer (content). Planned Harpoon, Flak and Mortar get resized under D.
- **Decision A: approved (Mr. Scott, Dec 5).** Fix D is the rule.
- **D applied to the sheet (Dec 5, Opus):** built long-range towers carry their D numbers (Defenders tab, last column). Carry ratio over 1.35 now on only W1-L2, W1-L3 (Ember Cannon on generous maps, step 5) and W7-L5 (planned Void Round). No must-have alarm on Expert anywhere.
- **Found: the range-fix robot run counted D twice on planned towers.** Planned towers were already sized with time in reach, then `fix.ts` cut Harpoon, Flak and Mortar again. That is why they looked unused. Fixed: D skips planned stand-ins, and the planned yardstick moves from 17 to 15.5 (the best built towers dropped 9% under D, so planned towers stay level with them). Net effect in the robot: Harpoon about 1.3x, Mortar about 1.5x, Flak about 1.15x stronger than in that run; Flamethrower 9% weaker.
- **Second answers (Claude's call, Dec 5):** Overcharge Beam (Tesla specialty B) pierces armor: a second tower that answers armor and fliers together for W2-L5 and W4-L1 (and Shieldbearers, Shriekers). Anchor Harpoon pierces armor. Barnacle Brutes now have four answers (Rail, Acid Sprayer, Poison Fog, Overcharge Beam). Net Launcher's job: specialty A becomes Grounding Nets, pulling a netted flier to the ground for 2.5 seconds every 5, so ground towers (Flamethrower, Mortar, Poison Fog, traps) can hit it.
- **World 4 rerun (Dec 5, Opus, docs/balance-sweeps/2026-12-05-step2-w4-rerun.md):** Overcharge pierce and Grounding Nets modeled; the robot taught to pick them. Ramp reachable on all 20 cells. Flamethrower popular (33 of 40 plans) and not a must-have. The robot's best plan wins every cell without Rails, but the average plan fails without them on W4-L1 and W4-L4 (strict rule 3 fails there); planned towers sized once raised World 4 health, so the Rail's margin shows again. Fog a must-have on W4-L4 Expert (Barnacle Brute armor 0.4 fixes it). Dead towers: Mortar 0, Flak 0, Harpoon 1, Net 1 of 40.
- **Size check done (Dec 5, Opus, docs/balance-sweeps/2026-12-05-step2-size-check.md):** one tower alone vs creature streams in the sim. Slow lobbed shells land far less splash than the paper model credits: Flak and Mortar did about half the damage per crystal of built towers in their role. Resized: Flak damage x2.1, Mortar x1.8, Net Launcher price x0.88 (help per crystal now matches Frost). Harpoon, Laser, Flamethrower, Fog already level. Rail limit 2 and Harpoon pierce from Level 1 tested and dropped (no change); Barnacle Brute 0.4 not trustworthy (robot heavy-armor line is 0.5), kept at 0.5.
- **World 4 rerun on 4 seeds (Dec 5):** ramp reachable on all 10 Hard and Expert cells. Mortar 16, Flak 9, Net 5 of 40 best plans (were 0, 0, 1). No-Rail rule passes 8 of 10 (all Hard). Fails W4-L1 and W4-L4 Expert, where the best plan wins without Rails but a so-so plan needs them; Fog on W4-L4 Expert the same (83 / 62 without it). Harpoon still unused (1 of 40): it does the Rail's job.
- **Rule 3 on Expert decided (Mr. Scott, Dec 5):** Expert passes when a well-planned defense wins without the tower (the robot's best plan); Hard keeps the strict rule (75th-percentile plan wins). With this, World 4 passes rule 3 on all 10 cells. The Lab (S-96) matched Claude's W4-L1 Expert numbers exactly.
- **Hard alarm control (Claude, Dec 5, fix round 2):** the strict Hard rule stays. Because 4 seeds made the 75th plan jump about as much when Archer was removed as when Rail was, each Hard cell now also gets a control run without Archer, and all alarm runs use 8 seeds. A tower counts as required on Hard when the 75th plan without it is 15 or more points under the control. A cell where even the control falls short is a ramp problem (health too high), fixed by tuning.
- **Next (Opus):** fix the paper splash credit for slow shells in power_model.py (Siege Mortar now reads as the top tower in World 8 on paper); size check the Worlds 5 to 8 shell towers (Cryo, Rocket, Plasma, Photon, Starfall, Nova, Fortress); give the Harpoon its own job or cut it; then Worlds 5 to 8 on the robot.
- **Worlds 5 to 8 Lab run reviewed (Dec 5, Sonnet, docs/balance-sweeps/2026-12-05-lab-w5-8.md):** ramp 26 pass, 6 near, 8 fail of 40; rule 3 Hard 11 of 20, Expert 17 of 20. W7-L4 cannot be won (phase plus camo plus laser-proof creatures). Photon Cannon (W8-L1) and Photon Spire (W8-L2) are must-haves. Dead: Arc Lance, Starfall, Fortress, Drone, Plasma, Cryo, Ion, Orbital on their levels. Proposed (not yet run in full): tower resizes, wave fixes for W7-L4, W8-L1, W8-L2, new starting health (S-98); Size Check rules and 6 Tune tries (S-99).
- **Next:** Mr. Scott runs S-98 and S-99, reruns Worlds 5 to 8, then a Sonnet session reviews. After it passes: sheet update, Harpoon job.

## Known so far (Dec 4)

- Piercing Rail carries Rail-era Expert (W2-L2 to W3-L3); without it the robot cannot win W2-L4, W2-L5 or W3-L1 Expert at today's health (`docs/balance-sweeps/2026-12-04-step8-rail.md`).
- Mr. Scott wins all World 3 Expert levels first try with 3 Rails; World 1 and 2 Expert feel right (about 3 tries).
- Mr. Scott: map layout matters; a tower beside a trail switchback hits creatures twice, and a shorter trail gives less time to fight. Added as rule 5 and step 1b.
- Mr. Scott's idea: a tower may come too early; it could start weaker and get its power back later as a reward, and the same could apply to other weapons.
- Paused until the plan is locked: new level prompts, level retunes, the Rail prompt.
- Worlds 5 to 8 rerun after S-98 (Dec 5): docs/balance-sweeps/2026-12-05-lab-w5-8-rerun.md. Next: second fix round.
- S-100 run reviewed (Dec 6, Sonnet, docs/balance-sweeps/2026-12-06-lab-w5-8-s100-review.md): Hard rule 3 fails on W8-L1, W8-L4, W7-L1 and W8-L2 (on the line); Expert passes; four tuned healths too easy from 4-seed noise. Next: fix round 3 (Opus).
- Fix round 3 done (Dec 7, docs/balance-sweeps/2026-12-07-fix-round-3.md, prompt S-127): Tune to ramp fixed (49 of 50 cells green); Ion Beam Phase Break and Jet Trooper speed 2.0; Hard rule 3 now fails only on W8-L3, W5-L2 and W4-L4 (W8-L4 on the line); Expert passes 25 of 25; every starting health moved up because of S-124.
- Fix round 4 done (Dec 8 and 9, docs/balance-sweeps/2026-12-08-fix-round-4.md and 2026-12-09-power-plan-after-round4.md, prompts S-139 and S-141): Rail x0.85; Worlds 4 to 8 health retuned; Sentinel Lens added to World 4's planned levels; wave fixes W5-L2, W7-L1, W8-L4. Hard rule 3 passes on all 25 cells, Expert on all 25. Watch W5-L1 (Rail 70% of damage) and W8-L3 Flamethrower (13.8).
- **Steps 3 and 4 done (Dec 9, Opus):** game-feel decisions made and the plan locked. See "Locked plan" above. Next: step 5.
- **Step 5 written (Dec 9, Opus, prompt S-142, docs/balance-sweeps/2026-12-09-step5-retune.md):** fix D and pierce 3 in the game's DEFENDERS (10 numbers on Archer, Ember, Tesla and Rail); the Power Plan stops cutting built towers, so its numbers hold (largest change 0.17% from rounding, no rule 3 call flips). 64 World 1 to 3 cells retuned on 4 seeds: Worlds 2 and 3 Expert health down 7 to 27%, W1-L2 and W1-L3 unchanged. Next: Mr. Scott runs S-142, Sonnet tests, Mr. Scott plays one Expert level per world; then step 6.
- **Step 5 closed (Dec 9):** Mr. Scott played one Expert level per world after S-142: W1-L5 about right, W2-L4 a little easy but acceptable, W3-L4 feels good. Health stays.
- **Step 6 started (Dec 9, Opus):** W3-L5 brief (docs/BRIEF-W3-L5.md, tools/power-plan/step6/). Map sketched to coverage 0.95 before art; Flak, Storm Hawk and Ice Gargoyle from the locked planned data; waves with 49% fliers so the Flak has a job; rule 3 passes on 16 seeds. S-143 (map) ready; S-144 (code) and S-145 (waves and health on the traced road) next.
- **World 7 gate (Dec 22, Opus):** the World 7 numbers are locked as planned (kill cap 70, reading pay x1.15 on World 6, cards 6, Seal 9, W7-L1 start 760, planned Chrono, Vault Guardian and Tomb Swarm). New at W7-L1: the stone rule (a Rail slug does nothing to a Vault Guardian) and a fork map. Health per level by the workflow. Brief: docs/BRIEF-W7-L1.md. **Stage 1b (Dec 22) changed the Chrono Tower:** at most 2 on the field, slow 50% (Time Lock 55%, Decay Field 45%; the plan had 55, 60, 50).
- **World 8 gate (Dec 25, Opus):** the World 8 numbers are locked as planned (kill cap 80, reading pay x1.15 on World 7, W8-L1 start 820, planned Photon Cannon, Rift Wraith and Void Hulk). New at W8-L1: two roads side by side. Health per level by the workflow. Brief: [docs/BRIEF-W8-L1.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W8-L1.md).
