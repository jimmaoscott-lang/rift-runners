# Level brief: W5-L4 Charger Ridge (World 5, level 4)

Started December 17, 2026 (Claude, Opus). Stage 1 of `docs/LEVEL-WORKFLOW.md`. Studio checked at 409fc2f (Obsidian Hall closed). **This brief is half done:** the reading part, the tower, the creatures and the map sketch are written, and Mr. Scott approved them (section 7). Waves, health, smart plans, battle orders, scout reports and the art list come in the next Opus session (section 8). Tools: `tools/power-plan/step9w5l4/`.

## Where the level stands

| Part | State |
|---|---|
| World gate | Done at W5-L1 |
| Words, runes | Pool in `docs/WORD-PLAN.md` (W5-L4 Charger Ridge): 59 real words, 24 runes, 10 Spanish swap sets. Checked today (`tools/power-plan/step9w5l4/wordcheck_w5l4.py`): 0 flags. Locks air, are, ear (near), eer. One word leaves at stage 2 (rear, section 6) |
| Reading decisions | Written (section 6; DESIGN.md section 25) |
| Tower and creatures | Shock Trap, Rock Charger, Ember Hound at the locked Power Plan numbers; two new rules to build (section 3 and 4) |
| Map | Sketched and scored (section 1, `docs/W5-L4-map-sketch.png`). Mr. Scott approved the idea Dec 17 |
| Waves and health | **Next session** (draft on the sketch) |
| Smart plans | **Next session** (one best, one careless) |
| Battle orders, scout reports | **Next session** (48 orders, six reports, word check) |
| Art | **Next session** (map, Shock Trap, Rock Charger, Ember Hound in `docs/ART-LIST-W5.md`) |
| Prompts | Stage 2, after the map is painted and traced |

## 1. Map idea: two ridges and a gorge

A high volcanic ridge split down the middle by a deep gorge. Two rifts at the top, one on each ridge. Each road runs down its own ridge crest and only meets the other at the Rift Anchor, a beacon on the saddle at the bottom where the two ridges join.

- **The fourth road shape of World 5.** Cinder Gate's two roads crossed, Lava Steps had one road, Obsidian Hall's two roads merged early. Here the two roads stay apart until the very end, so a student defends two fronts.
- **Each road has one long straight run** down its ridge (the "charge run") and then tight switchbacks just above the Anchor. Rock Chargers sprint when hit (section 4), so towers that hit them on the long run only make them faster. The lesson: a Shock Trap on each road where the switchbacks start stops the sprint, and towers around the switchbacks finish the job.
- **The gorge** (no towers) runs between the ridges. Towers on the inner edge of each ridge reach only their own road; a few spots near the saddle reach both. The Shock Trap's field limit of 2 (Power Plan) means one trap a road, which the two separate roads make plain.
- **The sketch (Dec 17, `map.json`, picture `docs/W5-L4-map-sketch.png`):** each rift sits at the inner top of its ridge (0.22, 0.03) and (0.78, 0.03). Road A: (0.22, 0.10), (0.32, 0.10), the charge run straight down to (0.32, 0.54), out to (0.14, 0.54), the switchback down to (0.14, 0.76), across to (0.44, 0.76), the Anchor (0.50, 0.86). Road B is its mirror. The gorge (no towers) runs from the top down to (0.50, 0.74) between x 0.42 and 0.58. Roads 1,577 px each, no shared road.
- **Coverage 0.64, under the usual 0.9 to 1.1, and that is by design.** The score asks how much of all the creatures one good tower reaches. With two roads that never meet, a tower guards one road, so it reaches at most half. Round 1 (`m1.json`, 24 tries: run length, one or two switchbacks, gorge width, rift spot) scored 0.51 to 0.65; round 2 (`m2.json`, 32 tries with the roads pulled close beside a narrow gorge tail so spots near the Anchor see both) scored only 0.44 to 0.49, because the longer roads spread every tower thinner. Two separate fronts is the level's idea (Mr. Scott, Dec 17), so the student needs more towers, and the smart plans will set the health lower to match. Strong spots: inside each switchback, around (0.23, 0.65) and (0.77, 0.65).
- **Chosen: charge run to 0.54, one switchback, gorge half-width 0.08, inner rifts** (0.64, the best score with the longest charge run).

## 2. How the waves come in (plan for the next session)

Groups alternate between the two rifts (the Cinder Gate rule). Each wave leads with a different creature for the scout question. The first Rock Charger comes alone near the end of Wave 1; the first Ember Hound pack at the back of Wave 2, after the scout report names it. Older World 5 creatures fill the rest (Magma Slug, Ash Imp, Lava Drake, Spark Mite, Obsidian Knight, Smoke Shade), checked by rule 3 so no one tower carries the level.

## 3. New tower: the Shock Trap

| | Cost | Damage a second | Field | Stun |
|---|---|---|---|---|
| Level 1 | 120 | 17 | radius 2.8 | 0.8 s every 4 s |
| Level 2 | +80 | 24.5 | | |
| Level 3 | +125 | 34 | | |
| Specialty A **Storm Trap** | 185 | 40 | radius 3.4 | 0.8 s every 4 s |
| Specialty B **Overload Trap** | 185 | 55 | radius 2.8 | 0.6 s every 6 s |

- **A trail tower.** It is placed on the road, like the Spike Pit (the game already has trail towers). It hurts ground creatures in its field with zap damage, and every 4 seconds it stuns every ground creature in the field for 0.8 seconds. It never hits fliers.
- **At most 2 on the field** (Power Plan `fieldLimit`). The build bar shows "2 of 2" when both are placed.
- **The stun stops a charge** (section 4) and slow resist does not halve it (a stun is no slow). Bosses resist stuns as the Frost rules already say.
- **Both specialties open with the tower** (the Power Plan's list of towers with no reward path).
- Card text (draft): "Shock Trap. Set it on the road. It zaps anything that walks over it and stops it cold for a moment. Two at most." Storm Trap: "A bigger field." Overload Trap: "Hits harder, stops less often."

## 4. Creatures

| Creature | Health | Speed | Traits | Anchor / shards | Size |
|---|---|---|---|---|---|
| **Rock Charger** | 340 | 2.0 | ground, armor 0.45, charges when hit, slow resist 0.5 | 3 / 8 | 1.2 (draft) |
| **Ember Hound** | 110 | 2.4 | ground, fire resist 0.6, comes in packs | 1 / 3 | 0.9 (draft) |

- **The charge (new rule, Claude's call, numbers checked in the Lab next session):** the first time a Rock Charger takes a hit, it lowers its horns and sprints at double speed for 2 seconds, then walks again. Each later hit while it walks starts a new sprint after a 3 second rest. A stun ends the sprint at once. This is "sprints when hit" from the Power Plan, written so it can be tested: fast creatures already exist, so the charge has to be something the student can see and answer. The Lab has the `charges` flag in its data but no code for it; stage 2 adds the rule to the game and the Lab together.
- **Slow resist 0.5:** Frost, Cryo and Net slows work at half strength on a Rock Charger (the game already has slow resist).
- **Ember Hound packs:** 6 to 12 at a time, fast, fire resist 0.6 (fire does a little). Not fireproof, so the Flamethrower still helps a bit. Easy gets half packs (the Cinder Gate rule).
- **The problem this level teaches:** fast ground creatures that get faster when hit. Stopping them answers it; plain damage up the road only speeds them up. The Shock Trap (stun on the trail), towers placed at the switchbacks and the existing slows at half strength are the answers.
- Intel cards (World 5: no audio; drafts, checked next session with the cards): Rock Charger: "A beast of rock with horns. When something hits it, it charges and runs twice as fast. A shock or a stun stops the charge." Ember Hound: "A hound of hot ash. Hounds run in packs and run fast. Fire does not hurt them much."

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
- **Cards.** Names in the singular, decodable to World 5: "the rock beast" (Rock Charger; "charger" has an ending, not taught until World 7), "the hound" (Ember Hound), "the shock trap", "the beacon" for the Anchor if the map draws one. New verbs: scare, share, steer, clear, cheer, spare, stare, glare, flare, fear, snare.

## 7. Mr. Scott's answers (Dec 17)

1. **The map:** two roads that meet only at the Anchor is good; the map idea is fine, "let's try it".
2. **The charge and the new tower:** good as written (sprint at double speed for 2 seconds when hit; the Shock Trap stops it).
3. **Names:** the new tower and creatures are good: Rock Charger, Ember Hound, Shock Trap.

## 8. Next session (Opus)

1. Add the charge rule to the scratch Lab (`src/balance/sim.ts`), as section 4 says, and check a Rock Charger sprints and a stun stops it.
2. Draft waves from the Power Plan's W5-L4 (`dump_waves.mts` as in step9w5l3), each wave leading with a different creature; Easy halves the hound packs.
3. Draft health with the robot, two smart plans (best and careless), rule 3 on Hard, the Test Plans.
4. 48 battle orders, six scout reports, intel cards; word check.
5. Art list entries in `docs/ART-LIST-W5.md` (map, Shock Trap, Rock Charger, Ember Hound). Then Mr. Scott paints the map (stage 1b).
