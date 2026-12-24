# Level brief: W5-L4 Charger Ridge (World 5, level 4)

Started December 17, 2026 (Claude, Opus); finished the same night (second Opus session). Stage 1 of `docs/LEVEL-WORKFLOW.md`. Studio checked at 409fc2f (first half) and c44eb54 (second half; no game change between them). Sections 1 to 7 were approved by Mr. Scott (section 7). Sections 8 to 15 are the second half: the charge rule in the Lab, waves, draft health, smart plans, rule 3, orders, scout reports, art, and one question (section 14). Tools and raw results: `tools/power-plan/step9w5l4/` (README there). Orders and scout reports: `docs/W5-L4-ORDERS.md`. Art: `docs/ART-LIST-W5.md` (Level 4).

## Where the level stands

| Part | State |
|---|---|
| World gate | Done at W5-L1 |
| Words, runes | Pool in `docs/WORD-PLAN.md` (W5-L4 Charger Ridge): 59 real words, 24 runes, 10 Spanish swap sets. Checked today (`tools/power-plan/step9w5l4/wordcheck_w5l4.py`): 0 flags. Locks air, are, ear (near), eer. One word leaves at stage 2 (rear, section 6) |
| Reading decisions | Written (section 6; DESIGN.md section 25) |
| Tower and creatures | Shock Trap, Rock Charger, Ember Hound at the locked Power Plan numbers; two new rules to build (section 3 and 4) |
| Map | Painted by Mr. Scott (Studio 0ae08ce) and traced (section 1b, Dec 17). The roads are S-shaped instead of the sketch's one long run; checked in the Lab and kept |
| Charge rule | In the scratch Lab and checked (section 8) |
| Waves and health | Draft on the traced map (section 1b): Easy 0.06, Normal 0.09, Hard 0.12, Expert 0.13. Rule 3 passes. Sections 9 to 11 are the sketch drafts |
| Smart plans | On the traced map plan A wins Expert 8 of 8 with a 95% reader (Anchor 18; fresh seeds 19); careless plan B wins Easy, loses Normal and Hard (section 1b) |
| Battle orders, scout reports | 48 orders, six scout reports, intel and tower card text: 0 flags (`docs/W5-L4-ORDERS.md`) |
| Art | Map, Shock Trap and Rock Charger banked (Studio 0ae08ce) and checked (section 1b). Ember Hound not yet banked |
| Next | Stage 2 (Sonnet): prewrite and test the code. Ember Hound sprite any time before the World sitting |
| Prompts | Stage 2, after the map is painted and traced |

## 1. Map idea: two ridges and a gorge

A high volcanic ridge split down the middle by a deep gorge. Two rifts at the top, one on each ridge. Each road runs down its own ridge crest and only meets the other at the Rift Anchor, a beacon on the saddle at the bottom where the two ridges join.

- **The fourth road shape of World 5.** Cinder Gate's two roads crossed, Lava Steps had one road, Obsidian Hall's two roads merged early. Here the two roads stay apart until the very end, so a student defends two fronts.
- **Each road has one long straight run** down its ridge (the "charge run") and then tight switchbacks just above the Anchor. Rock Chargers sprint when hit (section 4), so towers that hit them on the long run only make them faster. The lesson: a Shock Trap on each road where the switchbacks start stops the sprint, and towers around the switchbacks finish the job.
- **The gorge** (no towers) runs between the ridges. Towers on the inner edge of each ridge reach only their own road; a few spots near the saddle reach both. The Shock Trap's field limit of 2 (Power Plan) means one trap a road, which the two separate roads make plain.
- **The sketch (Dec 17, `map.json`, picture `docs/W5-L4-map-sketch.png`):** each rift sits at the inner top of its ridge (0.22, 0.03) and (0.78, 0.03). Road A: (0.22, 0.10), (0.32, 0.10), the charge run straight down to (0.32, 0.54), out to (0.14, 0.54), the switchback down to (0.14, 0.76), across to (0.44, 0.76), the Anchor (0.50, 0.86). Road B is its mirror. The gorge (no towers) runs from the top down to (0.50, 0.74) between x 0.42 and 0.58. Roads 1,577 px each, no shared road.
- **Coverage 0.64, under the usual 0.9 to 1.1, and that is by design.** The score asks how much of all the creatures one good tower reaches. With two roads that never meet, a tower guards one road, so it reaches at most half. Round 1 (`m1.json`, 24 tries: run length, one or two switchbacks, gorge width, rift spot) scored 0.51 to 0.65; round 2 (`m2.json`, 32 tries with the roads pulled close beside a narrow gorge tail so spots near the Anchor see both) scored only 0.44 to 0.49, because the longer roads spread every tower thinner. Two separate fronts is the level's idea (Mr. Scott, Dec 17), so the student needs more towers, and the smart plans will set the health lower to match. Strong spots: inside each switchback, around (0.23, 0.65) and (0.77, 0.65).
- **Chosen: charge run to 0.54, one switchback, gorge half-width 0.08, inner rifts** (0.64, the best score with the longest charge run).

## 1b. Stage 1b: the traced map (Dec 17, Claude, Opus)

**The painting keeps the level's idea but changes the road shape.** Mr. Scott synced it on Studio 0ae08ce with the Shock Trap and Rock Charger sprites. Two rifts at the top, two ridges, a gorge down the middle, two roads that meet only at the flare, nothing crosses the gorge, the bottom-left corner is clear: all as sketched. The difference: each road is an S with two bends instead of one long straight charge run. Road A leaves its rift at (0.25, 0.08), runs down to (0.25, 0.27), east to (0.39, 0.27), down to (0.39, 0.52), back west to (0.27, 0.52), down to (0.27, 0.70), then a long diagonal into the flare at (0.50, 0.90). Road B is its exact mirror. The rifts sit lower and further out than sketched, the gorge is narrower and ends at (0.50, 0.67), and the flare sits lower (0.90, sketch 0.86). The style lock was probably not pasted (Mr. Scott, Dec 17); the look still matches World 5 (inked basalt, orange seams, ash, dead trees, no cartoon shapes), so it is fine. The road drift is the more likely result of the missing lock's last line ("The road shapes must still follow the positions given exactly").

**Does the map need a redo? No.** The charge lesson still works on the S roads, and the health and plans are in their bands (below). The long diagonal into the flare is now the "long run" in the orders; the bends above it are where to stop the beast. Orders 11, 12, 35, 39 and 40 still read true.

**What was traced** (`tools/placement/w5l4/`, README there):
- **Roads:** 7 corners each, measured on 2x zoomed copies with a 20 px grid; the long diagonal measured from the road's pale stone column by column (slope 0.56). 14 points each, 1,360 world px each (sketch 1,577), no loop (worst turn 95 degrees in 20 px; limit 180).
- **Rifts** (0.2536, 0.0844) and (0.7464, 0.0844). **Anchor** (0.50, 0.90) at the flare. **Warden** (0.42, 0.86).
- **Gorge** (no towers): traced from its painted cliffs, from the top edge (x 0.42 to 0.58) narrowing to its tip at (0.50, 0.675).
- **Tower ground** (`tools/placement/areas.json` `w5-l4`, rows in `tools/placement/w5l4/buildGround_w5l4.ts`): the ridge rock minus the gorge, the west and east crags and dead trees, the two rift crags, the flare's outcrop and the painted road. 1,299 legal spots on a 20 px grid. Picture: `docs/W5-L4-map-traced.jpg`.
- **Sprites:** Shock Trap (round iron plate, four copper prongs, purple gem, blue-white sparks) and Rock Charger (four-legged rock beast, curved horns, orange cracks, purple eyes, head down, facing right) match their art list entries; 512 x 512, white background, 42 and 34 KB. Ember Hound not yet banked.

**The charge on the real roads** (careless plan B, Hard): with the charge, 3.1 Rock Chargers get through a game and it falls by Wave 3.8; with the charge off, 1.8 and Wave 5. The rule still punishes hitting chargers carelessly.

**Health on the traced map (new draft):**

| | Easy | Normal | Hard | Expert |
|---|---|---|---|---|
| **New draft** | **0.06** (same) | **0.09** (was 0.07) | **0.12** (was 0.10) | **0.13** (was 0.11) |
| Smart plan A (`smart/A_traced.json`) | 8 / 8, Anchor 20 | 8 / 8, Anchor 20 | 8 / 8, Anchor 20 | 8 / 8, Anchor 18.1; fresh seeds 8 / 8, Anchor 19.3; 0.14: 8 / 8, Anchor 15.5; 0.15: 6 / 8 |
| Careless plan B (`smart/B_draft.json`, placement fixed) | 8 / 8, Anchor 16 | 0 / 8 | 0 / 8 | |
| Robot: winning plans | 84% (random plans 70%) | 65% | 46% | 34% (0.14: 22%) |
| Test Plans' random plans | 34 / 40 | 11 / 40 | 2 / 40 | 0 / 40 |
| Target (winning plans) | 85 to 95 | 60 to 70 | 40 to 50 | 25 to 30 |

- **Why higher than on the sketch:** the S roads put more road near each good spot (the bends), so towers reach more of each road. At the sketch health the robot won Hard 52% and Expert 42%, above their bands.
- **Plan A is the robot's best Expert plan at 0.13** (it already wins 8 of 8 with a 95% reader, so no hand fix was needed). Shape: a Rail Turret on each side, Prisms by the west bends, Gravity, Mortar, Rocket, Cryo and Acid by the bends, a Shock Trap (Overload by Wave 7) on the west road where it starts the long diagonal. Damage: Rail 35%, Prism 26%, Gravity 11%, Mortar 10%, Shock Trap 7%. The plan from the sketch (`A_fix.json`) no longer fits: its trail towers sat on roads that moved.
- **Expert 0.13:** robot 34%, a little over its band; 0.14 gives 22%, under it. 0.13 keeps the student's margin (plan A 8 of 8 to 0.14).
- **Easy 0.06 stays:** robot 84% (one under the band; 0.07 gives 83%, so lower health does not help: losing plans leave one road thin, as on the sketch). Random plans 34 of 40, the floor check.

**Rule 3 on Hard 0.12** (4 Lab seeds, control 46): without the Shock Trap 44, Rail 41, Prism 41, Tesla 41, Harpoon 43, Gravity 41, Lens 44, Rocket 41. Every tower passes; none more than 5 under (limit 15). The Test Plans' "Rocket required on Hard" alarm comes from fixed plans that lose Hard anyway.

**Test Plans** (`results/traced/tp.out`): the same shape as on the sketch. Easy: Kill box, Golem trap and Gravity cluster lose (one spot, one road open; Mr. Scott's call, no tip), most others win, random 34 of 40. Normal: Intel cards and One of each win; random 11 of 40. Hard: only Intel cards wins (8 of 8, Anchor 70%). The two Intel warnings go away when stage 2 adds the new creatures' Intel entries.

**For stage 2:** use `tools/power-plan/step9w5l4/map_traced.json` and `waves_traced.json` (the draft waves with the new health). The scratch patch `patch_charge.py` is still Lab only. Results: `results/traced/` (README there).

## 2. How the waves come in

Every group splits across the two rifts (the Cinder Gate rule), so both ridges always see creatures. Each wave leads with a different creature for the scout question. The first Rock Charger comes alone at the end of Wave 1; the first Ember Hound pack at the back of Wave 2, after the scout report says a new beast is at the back. The older creatures are the Power Plan's own for this level: Lava Drake, Spark Mite, Obsidian Knight, Smoke Shade (no Magma Slugs or Ash Imps; the plan has none). The full list is section 9.

## 3. New tower: the Shock Trap

| | Cost | Damage a second | Field | Stun |
|---|---|---|---|---|
| Level 1 | 120 | 44.5 | radius 2.8 | 0.8 s every 4 s |
| Level 2 | +80 | 64.0 | | |
| Level 3 | +125 | 88.9 | | |
| Specialty A **Storm Trap** | 185 | 104.6 | radius 3.4 | 0.8 s every 4 s |
| Specialty B **Overload Trap** | 185 | 143.9 | radius 2.8 | 0.6 s every 6 s |

**Numbers corrected Dec 17 (second half):** the first half copied the Power Plan's sheet numbers before sizing (17, 24.5, 34, 40, 55). The locked numbers in the Lab (`plannedDefs.ts`) are 2.6 times those, because the Power Plan sizes a trap by the short time a creature spends on it. The table now shows the locked numbers. The Spike Pit's Level 3 is 17 for comparison; rule 3 (section 11) shows the Shock Trap does not carry the level alone.

- **A trail tower.** It is placed on the road, like the Spike Pit (the game already has trail towers). It hurts ground creatures in its field with zap damage, and every 4 seconds it stuns every ground creature in the field for 0.8 seconds. It never hits fliers.
- **At most 2 on the field** (Power Plan `fieldLimit`). The build bar shows "2 of 2" when both are placed.
- **The stun stops a charge** (section 4) and slow resist does not halve it (a stun is no slow). Bosses resist stuns as the Frost rules already say.
- **Both specialties open with the tower** (the Power Plan's list of towers with no reward path).
- Card text (checked, `docs/W5-L4-ORDERS.md`): "Set it on the road. It will zap a beast on it and stop it cold for a bit. Two at most." Storm Trap: "A wide trap." Overload Trap: "It can zap hard, but it will stun less."

## 4. Creatures

| Creature | Health | Speed | Traits | Anchor / shards | Size |
|---|---|---|---|---|---|
| **Rock Charger** | 340 | 2.0 | ground, armor 0.45, charges when hit, slow resist 0.5 | 3 / 8 | 1.2 (draft) |
| **Ember Hound** | 110 | 2.4 | ground, fire resist 0.6, comes in packs | 1 / 3 | 0.9 (draft) |

- **The charge (new rule, Claude's call; in the scratch Lab and checked, section 8):** the first time a Rock Charger takes a hit, it lowers its horns and sprints at double speed for 2 seconds, then walks again. Each later hit while it walks starts a new sprint after a 3 second rest. A stun ends the sprint at once. This is "sprints when hit" from the Power Plan, written so it can be tested: fast creatures already exist, so the charge has to be something the student can see and answer. The Lab has the `charges` flag in its data but no code for it; stage 2 adds the rule to the game and the Lab together.
- **Slow resist 0.5:** Frost, Cryo and Net slows work at half strength on a Rock Charger (the game already has slow resist).
- **Ember Hound packs:** 6 to 12 at a time, fast, fire resist 0.6 (fire does a little). Not fireproof, so the Flamethrower still helps a bit. Easy gets half packs (the Cinder Gate rule).
- **The problem this level teaches:** fast ground creatures that get faster when hit. Stopping them answers it; plain damage up the road only speeds them up. The Shock Trap (stun on the trail), towers placed at the switchbacks and the existing slows at half strength are the answers.
- Intel cards (World 5: no audio; checked, section 13): Rock Charger: "A beast of rock. It has a big horn. If you hit it, it will charge and run fast. A shock or a stun will stop the charge." Ember Hound: "A hound of hot ash. The hound pack is fast. A flame will not harm it much."

## 5. What is already in the game, and what is new

In the game: trail towers (Spike Pit), zap damage, slow resist, fire resist, the World 5 pay rule and kill cap, the Easy wave list, intel cards without audio, scout reports and battle orders, every older World 5 creature.

New at stage 2: the Shock Trap (trail tower with a stun and a field limit of 2), the charge rule (game and Lab), the Rock Charger and Ember Hound in the game, the level, two new sound clips and four rule lines (section 6).

## 6. Reading (Claude's call; also DESIGN.md section 25)

- **Locks air, are, ear (near), eer.** Two sounds, two spellings each: air and are say /ɛr/ (chair, care); ear and eer say /ɪr/ (near, deer). Pool 59 real words (8 air, 15 are, 12 ear, 7 eer, 17 review), 24 runes (8 air, 8 are, 8 eer), rune share 0.32. 0 flags.
- **rear leaves the pool** at stage 2 (teen classroom: it invites jokes). The ear lock keeps 11 words; the pool keeps 58, above the 47 needed.
- **No ear runes.** The word plan already has none: a made-up ear word could be read /ɛr/ (bear) or /ɝ/ (earth), so it would test guessing. The ear lock fills from real words only (11).
- **Speech:** each pair wants one sound, so speech checks the sound only; the spelling is taught by the locks, the runes and the tap choices (the er, ir, ur rule). The pool has homophones (stair and stare, flair and flare, hair and hare, fair and fare, dear and deer, shear and sheer): the mic accepts either spelling's sound. Saying /ɪr/ for an air or are word (cheer for chair), or /ɛr/ for an ear or eer word (dare for dear), is a miss and shows the card (the S-233 checked-vowel rule).
- **Tap choices are heard, so a choice never sounds like its word.** Never the other spelling of the same sound (chair: chare; deer: dear) and never a homophone (the six pairs above, plus bare and bear, pair and pear, peer and pier). The near choice swaps one sound for the other in the same frame: chair and cheer, stair and steer, spare and spear, fair and fear, dare and dear, share and sheer. Where the swap is no real word, a made-up one in the same frame is fine (care: keer). The far choice uses another known pattern (ar, or, er). Classroom-safe check on every choice.
- **Tile sounds:** two new sound clips, snd:air (/ɛr/) and snd:ear (/ɪr/). The air and are tiles play snd:air; the ear and eer tiles play snd:ear. The are tile is one tile, and its e is silent.
- **Rule cards (four).** air: "When a, i and r come together, they make one sound: air, like in chair." are: "When a, r and e come together, they make one sound: are, like in care. The e is silent." Both end: "air and are say the same sound." ear: "When e, a and r come together, they often say ear, like in near." eer: "When e, e and r come together, they make one sound: eer, like in deer." Both end: "ear and eer say the same sound." Key words chair, care, near, deer.
- **Heart words** (World 5): bear, pear and wear (ear says /ɛr/), earth, learn, heard, early and search (ear says /ɝ/). They stay heart words; the ear card says "often" for this reason.
- **Spanish.** Spanish has both vowels (/e/ and /i/), so the chair and cheer contrast is reachable; the hard part is the American r. With the voice fit on, a clear vowel before a tapped r gets the S-128 two-sound tap check, never a plain miss (the er, ir, ur rule). Voice fit pair: chair and cheer. Swap sets sh/ch (chair, share, shear, cheer, sheer) and b/v (bare, beard, bird, burn, board), from the word plan. Cognates: air (aire), pair (par), rare (raro).
- **Cards.** Names in the singular, decodable to World 5: "the rock beast" (Rock Charger; "charger" has two syllables), "the hound" (Ember Hound), "the shock trap". The Anchor is a beacon fire, called **"the flare"** on cards (beacon has two syllables; flare is a pool word). "Guard" fails the check (gu), so no card says guard. New verbs: scare, share, steer, clear, cheer, spare, stare, glare, flare, fear, snare.

## 7. Mr. Scott's answers (Dec 17)

1. **The map:** two roads that meet only at the Anchor is good; the map idea is fine, "let's try it".
2. **The charge and the new tower:** good as written (sprint at double speed for 2 seconds when hit; the Shock Trap stops it).
3. **Names:** the new tower and creatures are good: Rock Charger, Ember Hound, Shock Trap.

## 8. The charge and the stun in the Lab (Dec 17, second half)

Added to the scratch Lab only (`tools/power-plan/step9w5l4/patch_charge.py` on `src/balance/sim.ts`; stage 2 puts both rules in the game and the Lab together, in studio-code):

- **The charge.** A shot that hurts a Rock Charger starts a sprint: double speed for 2 seconds, then a 3 second rest in which no hit starts a new one. **A stun ends the sprint at once, and so does a Stone Golem's hold** (both stop it). Damage over time (the Shock Trap's zap field, Poison Fog, a Spike Pit, a burn) does not start a sprint: only shots do. Claude's call: otherwise a charger standing in a trap's field would sprint between stuns, and the answer would stop working.
- **The Shock Trap's stun.** Every 4 seconds (Overload Trap: 6), every ground creature in the field is stunned for 0.8 seconds (Overload: 0.6). Slow resist does not shorten it; bosses get 45% of it (the Frost rule). The trap's zap is zap damage (the Lab gave trail towers physical damage before).
- **Check** (`chargecheck.mts`, one charger on the west road): with no towers it reaches the flare in 11.6 s; one Archer on the charge run starts a sprint and it arrives in 9.6 s; a Shock Trap below the run stuns it and ends the sprint (1 sprint started, 1 stopped). With the charge turned off (`NO_CHARGE=1`) the Archer changes nothing.
- **What it does to plans:** the careless plan (Archers on both charge runs) lets 4.1 chargers through a game on Hard; with the charge off, 1.1. Smart plan A, which stops chargers at the switchbacks, is the same with or without it. So the rule punishes exactly the mistake the level teaches.

## 9. Waves (draft, `tools/power-plan/step9w5l4/waves_draft.json`)

Seven waves, wave health 1.0 to 2.6 (the planned numbers), start 640 crystals, Anchor 20. Every group splits across both roads.

| Wave | Creatures (in order) |
|---|---|
| 1 | 3 Lava Drakes, 19 Spark Mites, then 1 Rock Charger alone |
| 2 | 13 Mites, 2 Obsidian Knights, 5 Smoke Shades, 4 Chargers, then 4 Ember Hounds at the back |
| 3 | 3 Chargers, 10 Hounds, 2 Drakes, 11 Mites, 2 Knights, 4 Shades |
| 4 | 13 Hounds, 4 Chargers, 5 Shades, 3 Drakes, 15 Mites, 2 Knights |
| 5 | 6 Shades, 5 Chargers, 15 Hounds, 3 Knights, 18 Mites, 3 Drakes |
| 6 | 3 Knights, 18 Hounds, 6 Chargers, 4 Drakes, 7 Shades, 21 Mites |
| 7 | 7 Chargers, 11 Hounds, 9 Shades, 4 Knights, 10 Hounds, 5 Drakes, 24 Mites |

**Easy:** the same types in the same order, but one drake a wave, Spark Mite flocks and hound packs at a third, and chargers at half (Wave 1: 1 drake, 6 mites, 1 charger). The shades are plainly visible on Easy (the W5-L3 rule).

**Changed from the planned waves:**
- **Order shuffled** so each wave leads with something different, and the new creatures come alone first. The plan had one hound in Wave 2; it is now a pack of 4, so the scout's "new beast at the back" is worth the warning.
- **Easy much lighter** than the Cinder Gate rule (halves). On two roads that never meet, every tower guards one road, and each road needs its own anti-air. With halves, plans that built on both ridges won only about half their Easy games, even at very low health, mostly to drakes and mite flocks on the road with less cover. With one drake a wave and thirds, the Test Plans' random plans win Easy 34 of 40 (section 11).

## 10. Health (draft, on the sketched roads)

Set by the smart plans (section 12) and the robot's winning plans; Expert judged with a 95% reader. The robot is told the two roads never meet (the W4-L5 setting `separateRoads`, which makes it split towers between them).

| | Easy | Normal | Hard | Expert |
|---|---|---|---|---|
| **Draft health** | **0.06** | **0.07** | **0.10** | **0.11** |
| Smart plan A (best style) | 8 / 8, Anchor 20 | 8 / 8, Anchor 20 | 8 / 8, Anchor 20 | 8 / 8, Anchor 19.3 (8 / 8 up to 0.14; fresh rolls 8 / 8, Anchor 19.3 at 0.12) |
| Careless plan B | 8 / 8, Anchor 11.3 | 0 / 8 | 0 / 8 | |
| Robot: winning plans | 78% (random plans 62%) | 63% | 40% to 41% | about 26% (2 seeds; 13% at 0.12) |
| Test Plans' random plans | 34 / 40 (85%) | 17 / 40 | 2 / 40 | 0 / 40 |
| Target (winning plans) | 85 to 95 | 60 to 70 | 40 to 50 | 25 to 30 |

- **Why so low** (Obsidian Hall was 0.12, 0.22, 0.25, 0.27): each tower helps one road, not two, so the same fight on two separate ridges needs weaker creatures. This is what Mr. Scott expected on Dec 17 ("the student needs more towers, and the smart plans set the health lower to match"), and what happened at The Leviathan Deep (the other level with roads that never meet).
- **Easy 0.06:** the Test Plans' random plans (the floor check) win 85%. The robot's own winning plans read 78%, a little under its band, and lower health barely moves it (0.03: 77%): its losing plans leave one road thin. Fixed plans that build everything in one spot (Kill box, Golem trap, Gravity cluster) lose Easy, because they guard one road only. That is question 1.
- **Normal 0.07:** robot 63%. The careless plan loses every game: its one Lens sits by the west road, so the shades on the east road walk past unseen (camo on Normal, Mr. Scott's Dec 16 call for Obsidian Hall).
- **Hard 0.10:** robot 40% (band 40 to 50). The careless plan loses by Wave 2 or 3, mostly to Rock Chargers its Archers made sprint.
- **Expert 0.11:** robot about 26% (37% and 15% on two seeds), in its band. Plan A wins every game with 19 Anchor left; it holds 8 of 8 to 0.14 (Anchor 12.3), so the student has room. 0.12 drops the robot to 13%.
- Stage 1b reran all of this on the traced map (section 1b): Easy 0.06, Normal 0.09, Hard 0.12, Expert 0.13.

## 11. Rule 3 and the Test Plans

**Rule 3 on Hard 0.10** (a tower is required when plans without it fall 15 or more points under the control; 4 Lab seeds, `results/r3/`):

| Control | No Shock Trap | Tesla | Harpoon | Gravity | Lens | Rocket | Prism | Fog |
|---|---|---|---|---|---|---|---|---|
| 41 | 38 (3 under) | 38 | 37 | 37 | 42 | 38 | 37 | 41 |

Every tower passes; none is more than 4 under. The Shock Trap does 30% of plan A's damage but is not required.

**Test Plans** at the draft health (`results/draft/tp.out`, 8 rolls each):
- **Easy:** random plans 34 of 40. Frost ambush, Rail sniper, Counter plan, Intel cards, One of each and the others win; **Kill box, Golem trap and Gravity cluster lose 0 of 8** (all towers round one spot, one road open). Build only wins 5 of 8.
- **Normal:** most fixed plans lose (camo and one road); Intel cards wins 8 of 8, Ground heavy 6 of 8, One of each 4 of 8; random 17 of 40.
- **Hard and Expert:** every fixed plan loses except Intel cards (Hard 8 of 8, Anchor 88%; Expert 8 of 8, Anchor 68%). The Intel cards plan reads the counters off the cards, so it is the student who reads them.
- **Alarms:** no Intel entry for the two new creatures (expected; stage 2 adds them); Archer and Flak unused (Archers make chargers sprint and do nothing to knights; Flak is beaten by the Harpoon and Tesla here). Information only.

## 12. Smart plans (`tools/power-plan/step9w5l4/smart/`)

- **Plan A (best style, `A_fix.json`):** the robot's best Expert plan at 0.11 (`robot_x011_101.json`), with one change: a second Harpoon on the east ridge at Wave 2, mirroring the west one, and both Harpoons to Level 3 by Wave 5. The robot's plan had anti-air on the west only and lost drakes on the east (7 of 8 at 0.10, 6 of 8 at 0.11). Shape: on each ridge, a Harpoon and a Lens beside the switchback, a Golem on the road where it turns in, Gravity and Tesla on the east bend, the Shock Trap (Overload Trap by Wave 7) where the west road turns in at (0.18, 0.77), Flame and Frost by the west switchback, Poison Fog by the east one, and three late towers at Wave 7 (Tesla, Mortar, Ember Cannon). Damage: Shock Trap 30%, Harpoon 28%, Tesla 23%, Gravity 10%.
- **Plan B (careless, `B_draft.json`):** Archers and Ember Cannons up both charge runs, Flamethrowers, a Rail Turret, one Lens in the middle by the west road, a late Tesla and Rocket, no Shock Trap, two upgrades. It wins Easy with 11 Anchor left and loses Normal and Hard.

## 13. Battle orders, scout reports, cards, art

- **Battle orders:** 48 (`docs/W5-L4-ORDERS.md`), 0 flags; keys and tap choices 0 flags (`tools/battle-orders/w5l4_orders.py`, 110 words). Names: "the rock beast" or "the beast", "the hound" or "the hound pack", "the trap", "the flare" (the Anchor), "the west ridge" and "the east ridge". Several orders teach the level's answer: "Do not hit the beast on the long run. It will charge." "Stop the beast at the bend. Then strike hard." "Set one trap on each road."
- **Scout reports:** six (Waves 2 to 7; the card shows before 3, 5 and 7), 0 flags. Example, before Wave 3: "The scout saw the rock beast first. Then come the hound pack, the drake, the mite herd, the knight and the shade." Easy has no drake in some waves' reports; stage 2 writes the Easy lines from the Easy waves.
- **Intel and tower cards** (no audio in World 5), 0 flags. Rock Charger: "A beast of rock. It has a big horn. If you hit it, it will charge and run fast. A shock or a stun will stop the charge." Ember Hound: "A hound of hot ash. The hound pack is fast. A flame will not harm it much." Shock Trap: "Set it on the road. It will zap a beast on it and stop it cold for a bit. Two at most."
- **New clips:** 17 words in the orders and cards have no clip yet (act, air, bear, care, cheer, clear, deer, fear, flare, glare, have, near, share, snare, spare, stare, veer); all but act, bear and have come with the pool.
- **Art** (`docs/ART-LIST-W5.md`, Level 4): W5-L4-A map (painted first, stage 1b), W5-L4-B Shock Trap, W5-L4-C Rock Charger, W5-L4-D Ember Hound, and three code effects (the trap's crackle and stun sparks, the charge's dust trail).

## 14. Question for Mr. Scott

1. **Two roads that never meet: a plan that builds on one ridge loses, even on Easy.** In the Lab, a plan that puts all its towers round one spot leaves the other road open, and loses Wave 1 or 2 on every difficulty at any health. Plans that build on both ridges are fine (random plans win Easy 85%). Students see two rifts, so most will build on both, but a student who builds only on one side will lose quickly on Easy too. **My pick:** keep it (it is the level's lesson), with lighter Easy waves (done) and a one-time tip at the start of the first battle on this level, on every difficulty: "Two roads! Build on both ridges." (also in Spanish). **The other way:** no tip; the opening scene and the first battle orders ("Watch the west ridge." "Watch the east ridge too.") are the only warning.

**Answer (Mr. Scott, Dec 17): no tip.** The opening scene and the first battle orders ("Watch the west ridge." "Watch the east ridge too.") are the only warning. A plan that builds on one ridge loses, on every difficulty.

Decided without asking (reading and balance are Claude's call): only shots start a charge, a Golem hold ends it; the corrected Shock Trap numbers; the wave order, the Wave 2 hound pack of 4 and the light Easy waves; draft health; plan A's second Harpoon; "the flare" for the Anchor; no "guard" on cards.

## 15. Next

1. Question 1 answered Dec 17: no tip.
2. Stage 1b: done Dec 17 (section 1b). The Ember Hound sprite any time before the World sitting.
3. Stage 2 (Sonnet): prewrite and test the code (charge rule and Shock Trap stun in the game and the Lab, the level, words, orders, scout reports, cards) and write the three batches.

## 16. Stage 2 results (Dec 17, 2026, Sonnet)

Prewritten on a scratch copy of Studio 0ae08ce, one commit per prompt (`/home/claude/tests/scratch`, tags s266 to s271). Each `studio-code/S-###` edit set applies to the pristine copy of the step before it and gives exactly the tested file (`tools/studio-tests/apply_edits_check.py`).

| Prompt | What | Code |
|---|---|---|
| S-266 | air, are, ear, eer words, rule cards, speech rules, Spanish | studio-code/S-266 |
| S-267 | 143 word clips, snd:air, snd:ear, 4 rule lines | audio only (docs/drafts/w5l4-word-ipa.json) |
| S-268 | Rock Charger, Ember Hound, the charge (game and Lab) | studio-code/S-268 |
| S-269 | Shock Trap, Storm Trap, Overload Trap (game and Lab) | studio-code/S-269 |
| S-270 | traced map, waves, health, 1,299 tower spots | studio-code/S-270 |
| S-271 | 48 battle orders, six scout reports | studio-code/S-271 |

**Decisions made while prewriting** (also in DESIGN.md section 25):
- air and are accept the vowels e, eɪ, ɛ and æ; ear and eer accept ɪ and i. Azure merges r-colored vowels, so ɛɹ and ɪɹ now map to the bare vowel. A rune guard stops a reading of the wrong family (an ear word read as air) from passing.
- The tap check partner for the Spanish voice fit is the other sound (chair with cheer, bare with bier).
- A Shock Trap with nobody in it stays ready, so the first creature in is zapped at once; after a zap it waits 4 s (6 s for the Overload Trap). Slow resist does not cut the stun; bosses get 45%.
- Rock Charger: the first SHOT starts the sprint; damage over time never does. A stun or a golem hold ends the sprint and starts the 3 s rest. With the stun starting the rest early, a charger stunned partway can sprint again sooner than one left alone: the Lab and the game agree.

**Checks on the real traced map** (`tools/power-plan/step9w5l4`, results in `results/s270`):
- Smart plan A (8 report seeds): Expert 0.13 with a 95% reader 8 of 8, Anchor 18; Hard 0.12, Normal 0.09 and Easy 0.06 8 of 8, Anchor 20.
- Careless plan B (reader 40%): Easy 8 of 8, Normal 0 of 8, Hard 0 of 8.
- Rule 3 on Hard 0.12: control 42 wins; no tower left out costs more than 5 (rocket 37, rail 38, tesla 38); limit 15.
- Test Plans: random Easy 32 of 40, Normal 10 of 40, Hard 2 of 40, Expert 0 of 40.
- Browser (`tools/studio-tests/w5l4/w5l4_play.py`): 24 of 24 at 1366 x 768 and at 1093 x 614.
- Scout reports match the final waves on every difficulty (Easy keeps every creature type).

**Not tested:** audio, the real mic, the speech worker, the robot voice test. **For Mr. Scott by hand:** after S-267, listen to chair and cheer (they must sound different) and to the four rule lines on the listening page.

**Still open:** the Ember Hound sprite (W5-L4-D); it uses the Rime Hound picture until banked.

## Trap retune (Dec 18, Test 132)

Road traps were retuned after this brief: Ember Hounds leap road traps and the Golem, Shock Trap damage is 18% of the numbers above, and Spike Pit and Poison Fog run at trap power 0.5 on Charger Ridge and Titan Forge. Charger Ridge Expert health is 0.14 and the smart plan is tools/power-plan/step9w5l4/smart/A_s284.json. Details: [Test 132](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-TESTS-ARCHIVE.md) and [docs/BALANCE-RESULTS.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BALANCE-RESULTS.md).
