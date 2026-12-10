# For Google AI Studio: How This Repo Works

You are building Rift Runners in the `jimmaoscott-lang/rift-runners-studio` repo. This repo (`jimmaoscott-lang/rift-runners`) is the director's office. Claude writes the plans, prompts and test reports here. You have read access only. Never copy this repo's `game/` folder code into the Studio build; it is an older archived version.

## What to read here

| File | Why |
|---|---|
| `AI-STUDIO.md` | This guide |
| `docs/STATUS.md` | One page: where the project is now |
| `docs/STUDIO-PROMPTS.md` | Your build tasks, numbered S-01, S-02 and so on, newest at the top |
| `docs/STUDIO-TESTS.md` | Claude's test reports on your build, with ranked problems |
| `CHECKLIST.md` | The overall plan and Mr. Scott's decisions |
| `docs/DESIGN.md` | The reading skill sequence (which sounds come in which world) |
| `studio-code/` | Code Claude wrote and tested ahead of time, one folder per prompt. Copy it only when a prompt tells you to |

You can skip `CLAUDE.md`; it is Claude's own instructions.

## How a task runs

1. Mr. Scott says "Run S-##" (or pastes the prompt).
2. Open `docs/STUDIO-PROMPTS.md`, find that S number, and read the whole prompt box before changing anything.
3. Tell Mr. Scott in one or two sentences what you are about to change, then do only that task.
4. Finish the prompt's housekeeping (lint, build, your SESSION-LOG entry, BUILD.md updates).
5. Report back using the prompt's "Done when" list: what you checked and anything you could not do.

Rules:
- If the S number is not in `docs/STUDIO-PROMPTS.md`, it is in `docs/archive/STUDIO-PROMPTS-ARCHIVE.md`. Those are finished or cancelled. Do not run them.
- Only run a prompt when Mr. Scott names it. Never run ahead to other prompts in the file.
- If a prompt's Status line says "tested", it is finished. Do not redo it.
- If a prompt conflicts with something in your BUILD.md, stop and ask Mr. Scott instead of guessing.
- **Prewritten code (Mr. Scott, Dec 6):** some prompts say "copy it exactly from `studio-code/S-##/...`". Claude wrote and tested that code. Open the folder's `README.md` in this repo, copy the files exactly as written, and do not retype, reorder or change them. If a file is missing or does not fit your current code, stop and tell Mr. Scott. Everything a student sees (layout, look, art, audio) is still yours to build. Details: `studio-code/README.md`.
- Mr. Scott syncs to GitHub once per batch, or right away when a prompt says "Sync now". Keep each batch small enough to sync cleanly.

## Mr. Scott's decisions (copy these into your BUILD.md)

Settled. Do not change them unless Mr. Scott says so.

- Claude directs and tests; AI Studio builds. Claude never edits the Studio repo. (Nov 27)
- Standard difficulty for all levels is set by prompt S-07, from Mr. Scott's dial test: Easy health 50% and speed 90% of the earlier preset, Normal health 60% and speed 90%, Hard unchanged, Expert speed 110% and creature count 110%. This replaces the earlier note to keep Hard and Expert as they were. (Nov 27)
- Students may skip the Level 1 walkthrough. (Nov 27)
- A few crystals per creature kill and a small wave-clear bonus are fine. Reading stays the main income. (Nov 27)
- A miss lowering a lock's count is fine. (Nov 27)
- Expert grace: a word read right on the second try earns half crystals, and misses never end the level. Built by prompt S-09. One miss never ends a level; missing many words can, and that is intended. S-10 is cancelled. (Nov 27)
- Sync to GitHub once per batch, after the batch's last prompt. Sync right away only when a prompt says "Sync now" (prompts that add art or audio, or change many files). Everything in one sync stays under 150 files and 15 MB. (Mr. Scott, Dec 2; replaces "sync after every build")
- The 150 file and 15 MB numbers apply to each sync, not to the whole repo. Details are in prompt S-08. Where an older prompt says to keep the whole repo under 150 files, this replaces it. (Nov 27)
- Cutscene pause: no new cutscene images, narration or story scripts until the rest of the build is finished. All story scripts and cutscenes will be redone as static files as the last step. (Nov 27)
- Student screens show no test or setup tools; those go behind Teacher Mode. (Nov 27)
- No student data in either repo, ever. Both repos are public. (Nov 27)
- Phone layout, cross-device progress and the Unreal Engine move are on hold. (Nov 27)
- Leda is the voice for new word readings and narration. (Studio decision, kept)
- Words read during a wave count toward the next wave; every word still pays in full. A fast reader gets the next wave sooner instead of extra crystals per wave. (Nov 28)
- Current balance is good enough, even if a strong gamer keeps winning. Next work is building more levels; difficulty ramps up over a long game. S-18 is parked and the kill box Lab test (S-19) is on hold. Do not run either unless Mr. Scott asks. This replaces the earlier note about testing the kill box before retuning. (Nov 28)
- World 3 Level 2 (Stonewatch Pass) teaches silent-e long o (o_e) with a_e and i_e as review locks. Its word list is Claude's and must not change without Claude (prompt S-20). (Nov 28)
- Word voices are accepted as they are. Do not re-record word or sound clips unless Mr. Scott asks. (Nov 29)
- The Golem stays. A fire foam tower will be added in a later level that is not built yet. Wait for Claude's prompt before building it. (Nov 29)
- Expert target: every level on Expert should be about as hard as W3-L2 Expert is now (the robot reading every word right wins with about 78% Anchor left). The Lab aims every Expert level at that: wins 90 to 100%, Anchor left 70 to 85%. Clarified by Mr. Scott Nov 29; replaces "do not make Expert harder than this."
- Voice Check and voice fits stay on. A student could train a voice fit to accept a wrong reading; Mr. Scott judges the benefit worth that risk. (Nov 29)
- Spoken Runes is on by default. Speech checking was balanced well enough to turn it back on. Runes Azure cannot judge are tap only. (Nov 29)
- Losing is part of the fun. Winning every time is boring; losing, then figuring out how to win, is the fun part. Students should lose some first tries on every difficulty, but never face a level so hard they lose dozens of times in a row. (Nov 29)
- How each difficulty should feel (Mr. Scott, Nov 29): Easy, just about any plan works if you play. Normal, you need a little strategy. Hard, you need a good strategy but it is a little forgiving. Expert, bring your A game. Lose enough to stay interested and get the satisfaction of winning. Tries until a first win: Easy 1 to 2, Normal 2 to 3, Hard 3 to 5, Expert 8 to 12.
- The Balance Lab grades every level on the difficulty ramp, not against W1-L1: a little harder each level, each new world a bit easier than the last world's final level. Every Expert level stays about as hard as W3-L2 Expert (Anchor 70 to 85%). It also reports the share of random plans that win, as a stand-in for a student's first try: Easy 90 to 75%, Normal 60 to 40%, Hard 30 to 15%, Expert 10 to 2%, from World 1 to World 8. (Nov 29; S-26)
- Expert hero powers (Mr. Scott, Nov 29): on Expert, a perfect win should need at least one hero power used at the right moment, tuned finely. Hard and below stay winnable without powers (a safety net). The Lab checks this by running the best Expert plan with powers off and on.
- Tries to win is the main balance target (Nov 30). Level balance is set from the Lab so each difficulty matches Mr. Scott's tries table (Easy 1 to 2, Normal 2 to 3, Hard 3 to 5, Expert 8 to 12) while a good plan still wins. Lab any-plan targets, measured from his games: Easy 95 to 80%, Normal 65 to 50%, Hard 50 to 36%, Expert 27 to 21%. W3-L2 Expert stays the Expert reference. (S-27, S-28)
- Multiple rift openings (more than one creature entrance) are fine, saved for World 4 (Mr. Scott, Dec 2). Worlds 1 to 3, including the new W3-L2 map, keep one rift opening.
- Expert hero power work is on hold (Mr. Scott, Dec 2). Make no hero power changes for it.
- Expert may need one key tower (Mr. Scott, Nov 30): W1-L2 Expert is easy with the Stone Golem; a mass Archer and Ember wall also wins, barely, with every hero power used. Both stay. No hint button or loss hints; students on Expert figure it out. Hard and below should not hinge on one tower.
- Rift Locks start empty every time a level is started or restarted, so the lock bonus can be earned again. (Nov 30, S-32)
- World 1 Hard stays an easier warm-up world: a fluent reader may win it with towers only and no upgrades. World 2 and later must need upgrades and the right towers (Dec 1, Test 25b). No price change on Hard or Expert for now.
- Intel button beside Loadout shows a card for every creature in the level (Dec 1, S-34). Card audio: Read all plus tap a word in Worlds 1 and 2, tap a word only in Worlds 3 and 4, none from World 5 on. Teacher setting Read intel cards aloud (off by default) keeps full audio in every world (S-35).
- Fewer, tougher creatures: when health alone cannot balance a level on one difficulty, Claude may set countScale for that difficulty. The game and the Balance Lab both read it (Dec 2, S-40). Dec 2 numbers (S-41): W1-L4 Hard 0.63 with countScale 0.77; W1-L5 Hard 0.48; W2-L4 Normal 0.49 (0.51 from S-43), W2-L5 Normal 0.56 and W3-L2 Normal 0.45, each with countScale 0.77; W3-L1 Normal 0.44.
- A level may give one difficulty its own wave list (wavesByDifficulty, S-46). It uses only creatures already in the level's main waves, so Intel cards stay right. Claude designs these lists from the Balance Lab. First one: W1-L4 Hard, balance 0.66, countScale removed (S-47). (Claude, Dec 2)
- Dec 2 retune (Claude, S-53): W1-L2 Normal 0.87; W1-L3 Normal 0.81 and Hard 0.59; W1-L5 Normal 0.74; W2-L1 Hard 0.45; W2-L2 Hard 0.39; W2-L3 Normal 0.57; W2-L5 Hard 0.33. Do not change them without Claude.
- The Balance Lab plays each random plan once on its own word roll and counts only that result for random plans win, so one lucky or unlucky roll cannot swing it. Ranking, the best plan, the good plan and Anchor stay on the shared roll. (Claude, Dec 2, S-52)
- World 1 Level 1 becomes the tutorial: dimmed screen, one spotlighted spot, voice reading the same words as the card. Runner Basic Training leaves the student path (its code stays, unused). Every student starts at World 1 Level 1; Teacher Mode can open levels up to a chosen level. Built by S-36, which is on hold until Mr. Scott runs it. Mr. Scott confirmed: students start at Level 1 so the easier levels build confidence and teach the game; the teacher starting level is there if he needs it. (Dec 1)
- Every level has its own map; no reused maps (Mr. Scott, Dec 2). Stonewatch Pass (W3-L2) gets a new switchback map (S-56). Leave EXPERT_CEILING in labTypes.ts alone: it keeps the old Stonewatch Pass Expert numbers (100% win, 78% Anchor) as the Expert reference.
- Stonewatch Pass (W3-L2) balance is easy 0.20, normal 0.44, hard 0.28, expert 0.30 with its own waves (Claude, Dec 2, S-59). Do not change them without Claude.
- The title page shows wins by difficulty (E N H EX badges) on each level card (Mr. Scott, Dec 3, S-67). Older wins count as Easy. A painted world map may come later and would use the same save data.
- Free Placement is in every level (Dec 3). No text may call it a World 3 unlock or reward (S-66).
- World 3 Level 3 (Skyreach Bridge) word list is Claude's (Dec 3, S-65): locks u_e (both /yoo/ and /oo/; /oo/ words set vowelSound 'u_e_oo') and e_e, with six review words that have no lock. Do not change it without Claude. Until its own map is built it borrows the Stonewatch Pass map.
- World 3 plan approved (Mr. Scott, Dec 2; docs/WORLD3-PLAN.md): Stonewatch Pass gets the Acid Sprayer, Crag Troll and Granite Shellback; Level 3 the Fire Foam Tower; Level 4 camo creatures and the Sentinel Lens; Level 5 the Flak Cannon; the World 3 boss level a Flamethrower. Run the prompts only when Mr. Scott names them.
- World 1 and 2 Expert stay where they play now; World 3 Expert gets harder (Mr. Scott, Dec 4, S-89: Stonewatch Pass Expert 0.31, Skyreach Bridge Expert 0.38).
- Rail Turrets are limited to 3 on the field, like Golems and Spike Pits at 2 (Mr. Scott, Dec 4, S-79). The S-76 Rail trial is cancelled.
- Economy (Mr. Scott, Dec 4; numbers are Claude's): reading and Rift Lock bonuses earn at least 60% of the crystals earned in every level on every difficulty; kill crystals stop at a fixed 40 per wave; word, rune, speak and lock pay rise by world (x1.0 in Worlds 1 to 3, then x1.15 a world from World 4), and the kill cap rises with it. Not built yet: wait for the prompt that names it (it comes with the Power Plan retune).
- Long-range towers hit softer by their extra time in reach (Mr. Scott, Dec 5, decision A, "fix D"): damage times time in reach matches a range 8.6 tower; prices unchanged. Rail Turret level 2 and 3 damage 29 and 35, Piercing Rail 40, Shatter Coil 58, Sharpshooter Tower 21, Inferno Mortar 36.5, Overcharge Beam 22.7. Not built yet: these numbers come in the Power Plan retune prompts.
- Power Plan robot work moves into the Balance Lab (Mr. Scott, Dec 5, to save Claude credits): AI Studio builds the Size Check and Power Plan tabs (S-94 to S-97); Mr. Scott runs them and pastes the Copy results text to Claude for a short review. Planned towers, creatures and stand-in levels live in src/balance/planned/ and never reach students.
- Power Plan Lab (Claude, Dec 5, S-100): Rail damage takes the physical resist under Power Plan rules; Hard rule 3 is judged against a control run without Archer, on 8 seeds.
- Power Plan rule 3 on Expert (Mr. Scott, Dec 5): a level passes when a well-planned defense wins without its newest tower (or without Rail Turrets), even if an average plan needs it. Hard keeps the strict rule: an average plan must still win.
- Fluency and comprehension checks (Mr. Scott, Dec 6): battle orders (from W3-L5), scout reports (from W5-L2) and Rift Seals (from the W3 boss level) never change the battle. Each pays crystals that the Balance Lab counts as a fixed number of word reads. Battle orders also give cosmetics (order patches and skins).
- Rift Seal (Mr. Scott, Dec 6): the boss level's final read; it opens when the locks are full and the minimum waves are done, the battle freezes while it is read, and finishing it makes the next wave the last one. No Mega blast. Length grows by world (about W3 40 words up to W8 150). Teacher setting: Seal length short, normal or long.
- Scout reports (Mr. Scott, Dec 6): list the creature types in the next wave, no tower hint, same on every difficulty. Length grows from 1 to 2 sentences (W5) to 3 to 4 (W7 and W8). One question; its type rotates by world (detail, sequence, cause and effect, inference).
- Word plan for every unbuilt level is Claude's (docs/WORD-PLAN.md, Dec 6). Words for a level come only from Claude's word-list prompt for that level.
- World 3 Level 4 (Mistveil Gorge) word list is Claude's (Dec 6, S-102): locks ng, nk, tch and floss (a doubled ff, ll or ss ending), with other end blends and six silent e words as review with no lock. A doubled ending sets vowelSound to ff, ll or ss. End blend keys sk_end and st_end mean the end blends; sk and st mean the start blends (S-101). length was dropped (Claude, Dec 6, S-105): Azure accepts lenth for it. Do not change the list without Claude.
- World 3 Level 5 (The Silver Crown) word list is Claude's (Dec 6, S-107): locks soft c, soft g, three-letter blends and long vowels with no silent e; the five start blend words have no lock. Its words must not change without Claude. Sound Rule cards for soft c, soft g and long vowels look up their rule by the word's pattern, and tile sounds come from tileSoundKey (Claude, Dec 6, S-115 and S-116).
- Prewritten code (Mr. Scott, Dec 6): for logic and data with no graphics, Claude writes and tests the code ahead of time and stores it in `studio-code/` in this repo. When a prompt says to copy from there, copy it exactly. AI Studio still builds everything a student sees.
- World 3 boss level is named Stormspire Keep, id w3-l6 (Mr. Scott, Dec 6).
- IT Stage 1 (Mr. Scott, Dec 6): "Tap only mode (no microphone)" is a teacher-locked setting, OFF by default: the mic stays on, in line with the tutorial, and a teacher turns the setting on if IT asks for no microphone. A forgotten teacher code has no reset inside the game (clear the site's data in Chrome, which also erases that device's progress). The Builder code works only while the starting teacher code is in place.
- World 3 Rift Seal passage is Candidate B, "The Rift Froze" (Mr. Scott, Dec 6; text in docs/W3-ORDERS-AND-SEAL.md).
- Reading cards between waves (battle orders and scout reports together) start at 3 a level in World 3 and ramp up through the worlds: World 4: 4, World 5: 5, Worlds 6 to 8: one before every wave from Wave 2 (Mr. Scott, Dec 6). They pay crystals as a small fixed number of word reads and never change the battle.
- Level Report: Slow and Stop rows stay ranked with Kills rows as built (Mr. Scott, Dec 6).
- Speak mode (Claude, Dec 6, from Mr. Scott's mic test, S-125): the first consonant of a word counts as a wrong sound only under 45, because the mic often clips the start; ch, sh and tch pass when Azure's own first guess is the right sound at 90 or more and the sound scored 40 or more; a word with x misses when its k scores under 70 and Azure did not guess k or g. The runes veng and freng are tap only, like theng (Azure hears ng after short e as n).
- Speech checker order stays as built (Mr. Scott, Dec 7): Azure judges every spoken word and Chrome only backs it up. No "Chrome first, Azure only when unsure" hybrid: Chrome passes wrong vowels and cannot check runes. For class use the Azure Speech resource moves to Standard (about $10 to $20 a month, paid by Mr. Scott or the district).
- Spanish supports (Mr. Scott, Dec 7): the student controls the Spanish supports. No teacher lock on them. Each switch stays separate. S-129 adds one short language question at first launch for every student (Yes turns on all five switches; No changes nothing) and the neutral name "Spanish help" (no "ELL" or "L1" on a student screen).
- Tap check (Claude, Dec 7, S-128): with the Spanish voice fit on, a swap on the sound the level teaches (sh, ch, tch, th locks) or a short a/o or short i/e vowel miss (never before m or n) gets two sound choices in place of a pass or a miss. Only Claude adds to TAP_CHECK_PARTNERS in src/lib/tapCheck.ts.
- Teacher note (Claude, Dec 7, S-130): the results support box and the Settings progress snapshot show only in Teacher Mode; a student sees only a Teacher note button that opens Settings. Teacher-facing names: Spanish voice fit, Slow Blend, Spanish word meanings, Spanish sound tips, Spanish captions, under "Spanish help on (emergent bilingual supports)". Notes count sound checks and Spanish voice fit words and end with a caution that speech checking can mishear accents.
- Forge score readout (Claude, Dec 7, S-131): the speech score line under the Forge feedback shows only in Teacher Mode.
- Forge miss wording (Claude, Dec 7, S-132): after a spoken miss the Forge says "The mic heard something different. Check the (sound), then read it again." With Spanish captions on, Forge coaching lines show a Spanish line under them (src/lib/forgeSpanish.ts); a new Forge coaching line needs a matching Spanish line there. Tap after two spoken misses does not pay full.
- Rail fix (Mr. Scott, Dec 7): the Rail Turret gets weaker (less damage), not a lower field limit or a higher price. Claude sets the amount in fix round 4. Evidence: Mistveil Gorge Expert won with three Rails and no Anchor lost; Rails made 267 kills against Tesla 69.
- Spanish text (Mr. Scott, Dec 7): a Spanish teacher is reviewing every Spanish line (sheet in docs/spanish-review/). Do not rewrite Spanish lines until the corrections come back in a prompt.
- Level workflow (Mr. Scott, Dec 7): each level is built in three sittings, Words, then World (map, tower, creatures), then Fixes and balance, each ending in a sync. Details: docs/LEVEL-WORKFLOW.md.
- Art bank (Mr. Scott, Dec 7): art for a world may be made ahead of time from that world's art list (docs/ART-LIST-W3.md for World 3). Banking art means saving the files only: no code changes, no wiring into levels and no replacing existing art until a prompt says so.
- World 3 boss (Mr. Scott, Dec 7): the boss of Stormspire Keep is The Frostfang Wyrm, a flying boss, with Frost Witch helpers that shield other creatures. Build nothing for it until a prompt says so.
- Kill crystal cap (Dec 8): kills pay at most 40 crystals a wave in Worlds 1 to 3, then 46, 53, 61, 70 and 80 in Worlds 4 to 8; the count starts over each wave. Built by S-139 (numbers) and S-140 (gauge and tip). A gauge shaped like a speedometer on the left side of the battle screen shows kill crystals this wave (for example 32/40); when full it says "Read to earn more!" A one-time tip explains it the first time it fills. The Rail Turret hits 15% less hard (x0.85), and Worlds 1 to 3 creature health is retuned once for both changes. (Dec 8)
- Golem killbox (Mr. Scott, Dec 9): a Stone Golem, Spike Pit and Rail Turret killbox wins World 3 Expert with 20 of 20 Anchor using only two Rails (Skyreach Bridge, after S-139 and S-140). Leave it alone for now: see whether students find it and use it on every level. Revisit after World 4 is built. If it turns out to be the key to winning every level, the Stone Golem gets weaker and may lose its regeneration. Do not change the Golem until a prompt says so.
- Power Plan locked (Dec 9). Mr. Scott: Piercing Rail stays open from W2-L2 (not a reward); reward upgrades as planned, so a new tower's first upgrade path (specialty A) opens at Level 1 of the next world and shows "Opens in World N" until then (Storm Flak and Firestorm open at W4-L1); no breather waves, waves in a level keep climbing. Claude: W4-L1's first two waves use one rift opening each, then both; the Power Plan retune (step 5) puts the long-range damage fix and Piercing Rail hitting 3 into the game and retunes World 1 to 3 health. Numbers for every new level come from the Balance Lab's planned data, copied by Claude's prompt for that level. Not built yet: wait for the prompt that names it.
- Long-range damage in the game (Claude, Dec 9, S-142): fix D (approved by Mr. Scott Dec 5) and Piercing Rail hitting 3 move from the Lab into the game's tower numbers, and World 1 to 3 health is retuned once so each level plays about as hard as before. Do not change tower damage or level health without Claude.
- Step 5 health stays (Mr. Scott, Dec 9 Expert play after S-142): W1-L5 about right, W2-L4 a little easy but acceptable, W3-L4 feels good. No change.
- The Silver Crown (W3-L5) map (Claude, Dec 9, S-143): a summit fortress; the road climbs three terraces in a switchback from a gate on the left to the Anchor at the bottom right, coverage 0.95. Stormspire Keep keeps Mistveil Gorge's road and shows its picture until its own map. Flak Cannon hits fliers only; Storm Flak shows "Opens in World 4" (docs/BRIEF-W3-L5.md).
- The Silver Crown waves and battle orders (Mr. Scott, Dec 9): Wave 7 ends with a flock of 10 Storm Hawks (keep the finale). Battle orders are built with The Silver Crown, using the 48 orders Claude wrote for this level (docs/W3-ORDERS-AND-SEAL.md section 1, prompt S-146).
- Flak Cannon and the reward lock (Claude, Dec 10, S-144): the Flak Cannon hits fliers only and its burst hurts fliers only; Seeker Flak hits one flier. A level's lockedSpecs shows a specialty as "Opens in World N" and it cannot be bought (Storm Flak opens at W4-L1). Numbers come from Claude's prewritten code.
- Battle orders (Claude, Dec 10, S-146): 3 a battle in World 3, between waves only (before Waves 3, 5, 7). The student reads the order, taps Ready, then taps the missing word. Pay and timing come from src/data/battleOrders.ts; no timer; crystals only.
