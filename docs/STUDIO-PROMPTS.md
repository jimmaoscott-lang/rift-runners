# AI Studio Prompts

Claude writes each prompt. Mr. Scott copies everything inside the prompt box into Google AI Studio (the `rift-runners-studio` app), lets it build, plays the change, and syncs to GitHub after the last prompt of the batch (or right away when a prompt says "Sync now"). The next Claude chat tests it against the "Done when" list. Rules for writing prompts are in `CLAUDE.md` ("Writing AI Studio prompts").

Newest at the top.

**Ready:** S-577 to S-584 in order (Worlds 5 to 8), and S-574 any time. S-93, S-118, S-132, S-133, S-185, S-535 to S-537 and S-570 are cancelled; never run them.

S-478 to S-508, S-510, S-511, S-515 to S-529, S-531 to S-534, S-538 to S-541, S-550 to S-569, S-571 to S-573, S-575 and S-576 are built and tested (S-487, S-509, S-512 to S-514, S-530 and S-535 to S-537 are cancelled). Do not run them again.

S-447 to S-477 are built and tested. Do not run them again. Finished prompts are in the [archive](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md).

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

# Ready: eight prompts that paint the World 5 to 8 cutscene pictures again

Mr. Scott decided this on December 30, after trials C-1 and C-2 ([Test 270](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), [the trial sheet](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/cutscene-trials-C1-C2-looks.jpg)): all 50 pictures of Worlds 4 to 8 get the look of Worlds 1 to 3. The rules are on one page, [the cutscene look](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/CUTSCENE-LOOK.md), and every prompt sends AI Studio there first.

**World 4 is done and passes** ([Test 271](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), [the ten pictures](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W4-cutscenes-looks.jpg)); S-575 and S-576 are in the [archive](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md).

**Order:** S-577 and S-578 (World 5), S-579 and S-580 (World 6), S-581 and S-582 (World 7), S-583 and S-584 (World 8). Sync after every prompt. Only pictures and picture lines change, so S-574 can run before, between or after them.

**The trials (recorded here because they were written in another chat):** C-1 painted the Rift Edge opening and the World 8 defeat again (Studio 2d0b420). C-2 painted the Saltglass Shore opening as a bright beach (Studio 68c9eb9). Status of both: tested, Test 270. Do not run them again. S-575 replaces the C-2 picture, and S-583 and S-584 replace the two C-1 pictures.

## S-577: World 5 cutscene pictures in the World 1 to 3 look, part 1 (5 pictures). Sync now

Status: ready
Prewritten code: no (art and five picture lines)
Goes with: Mr. Scott's decision, December 30 ([the look](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/CUTSCENE-LOOK.md))

PASTE INTO AI STUDIO:

```
Task S-577: paint five World 5 cutscene pictures again in the World 1 to 3 look and put them in their scenes. Do only this task. S-576 must already be built. Files: five new pictures in src/assets/images/, the five "image" lines named below in src/data/level1.ts, docs/SESSION-LOG.md.

FIRST read docs/CUTSCENE-LOOK.md in the director's repo (jimmaoscott-lang/rift-runners, main) and follow every line of it for every picture: the three reference pictures to pass every time, the seven rules of the look, and the rules that stay.

THE SEVEN RULES IN SHORT (the page has the full text): 1. The Runner is as tall as the Warden, all black with long sleeves, seen only from behind. 2. The camera is at eye level just behind the two people, who are big and in front; never a view from above. 3. We see the Warden's face. 4. A defeat is an action picture. 5. The picture is dark with one bright color through it. 6. Every rift is a round purple swirl. 7. Threats are big and close.

WORLD 5 is the Ashfall Caldera, the inside of a volcano: black cracked rock, drifting gray ash and a dark smoky sky. The one bright color is orange: the glow of the lava. Mood picture, pass it as a fourth reference: src/assets/images/cutscene_w5_l1_opening_1798412845755.jpg (take only the place and its colors; not the people, their sizes, the camera or the shape of the rifts).

THE FIVE PICTURES. Creature and tower game pictures are in src/assets/images/; pass each one named as a reference too.
1. cutscene_w5_l1_opening_r1: Cinder Gate. A tall dark stone arch with an amber glow inside stands close ahead, and a stone bridge over a pool of lava leads to it. One round rift swirls in the rock at each side. Two Magma Slugs crawl over the bridge right at the two people, big and close (sprite_magma_slug_1797305456277.jpg), a flock of Ash Imps dives at them (sprite_ash_imp_1797305663455.jpg), and a Cryo Cannon with frost on its barrel stands beside them (sprite_cryo_cannon_1797305271622.jpg).
2. cutscene_w5_l1_victory_r1: the same arch, calm now, glowing cyan and amber. Both rifts are closed and gone. Frost covers part of the bridge, and a lump of cold gray rock lies where a slug was. The Warden and the Runner look up past the arch to a long stone stair beside a fall of lava.
3. cutscene_w5_l2_opening_r1: Lava Steps. The two people stand at the foot of a long stone stair that climbs the cliff beside a fall of lava. One round rift swirls at the top. A Lava Drake swoops low down the stair at them, big and close (sprite_lava_drake_1797364416877.jpg), a pack of Spark Mites pours down the steps (sprite_spark_mite_1797365397994.jpg), and a Rocket Launcher beside them aims up (sprite_rocket_launcher_1797364207663.jpg).
4. cutscene_w5_l2_victory_r1: the stairs are quiet, with a few thin trails of smoke in the sky, and the rift is closed and gone. The Warden and the Runner face a huge dark doorway in the volcano wall. Inside it, tall pillars of black glass shine in faint orange light.
5. cutscene_w5_l3_opening_r1: Obsidian Hall. A great dark hall of black glass pillars, with an empty dark throne at the far end and a tall amber crystal on it. Orange light comes through cracks in the floor. Two Obsidian Knights with shields march right at the two people (sprite_obsidian_knight_1797436005229.jpg), a Smoke Shade drifts between the pillars (sprite_smoke_shade_1797436651442.jpg), and a Prism Tower beside them splits one beam of light into three (sprite_prism_tower_1797435515243.jpg).

PUT THEM IN. In src/data/level1.ts change only the "image" value of these beats to the new file's path. Change nothing else in the file:
- w5-l01-open-v1-1 gets picture 1
- w5-l01-vic-v1-1 gets picture 2
- w5-l02-open-v1-1 gets picture 3
- w5-l02-vic-v1-1 gets picture 4
- w5-l03-open-v1-1 gets picture 5

Leave alone: every other picture, the battle maps, the videos, src/data/cutsceneScripts.ts, the voice clips, the battle and the numbers. Do not delete any old picture.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-577: World 5 cutscene pictures part 1 (l1 opening, l1 victory, l2 opening, l2 victory, l3 opening) painted again in the World 1 to 3 look."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. In every picture the Runner is as tall as the Warden, all black, seen from behind, and you can see the Warden's face.
3. The camera is at eye level, the creatures are big and close, and every rift is a round swirl.
4. Every picture is dark with orange lava light.
5. No letters and no extra people. If one picture is wrong, tell AI Studio which one to paint again and which rule it broke.

CLAUDE TESTS AFTER:
Only the five image lines changed in level1.ts; sizes; Claude looks at each picture against the seven rules and its scene words; `cutscenes_world.py` with W=5 at both sizes; `cutscene_crop.py`.

---

## S-578: World 5 cutscene pictures in the World 1 to 3 look, part 2 (5 pictures). Sync now

Status: ready
Prewritten code: no (art and nine picture lines)
Goes with: Mr. Scott's decision, December 30 ([the look](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/CUTSCENE-LOOK.md))

PASTE INTO AI STUDIO:

```
Task S-578: paint five World 5 cutscene pictures again in the World 1 to 3 look and put them in their scenes. Do only this task. S-577 must already be built. Files: five new pictures in src/assets/images/, the nine "image" lines named below in src/data/level1.ts, docs/SESSION-LOG.md.

FIRST read docs/CUTSCENE-LOOK.md in the director's repo (jimmaoscott-lang/rift-runners, main) and follow every line of it for every picture: the three reference pictures to pass every time, the seven rules of the look, and the rules that stay.

THE SEVEN RULES IN SHORT (the page has the full text): 1. The Runner is as tall as the Warden, all black with long sleeves, seen only from behind. 2. The camera is at eye level just behind the two people, who are big and in front; never a view from above. 3. We see the Warden's face. 4. A defeat is an action picture. 5. The picture is dark with one bright color through it. 6. Every rift is a round purple swirl. 7. Threats are big and close.

WORLD 5 is the Ashfall Caldera, the inside of a volcano: black cracked rock, drifting gray ash and a dark smoky sky. The one bright color is orange: the glow of the lava. Mood picture, pass it as a fourth reference: src/assets/images/cutscene_w5_l1_opening_1798412845755.jpg (take only the place and its colors; not the people, their sizes, the camera or the shape of the rifts).

THE FIVE PICTURES. Creature and tower game pictures are in src/assets/images/; pass each one named as a reference too.
1. cutscene_w5_l3_victory_r1: Obsidian Hall is quiet. A cracked black shield lies on the floor and the amber crystal on the throne glows bright. Through a broken wall the Warden and the Runner see two dark ridges with a deep gorge between them, and one signal fire burning at the end.
2. cutscene_w5_l4_opening_r1: Charger Ridge. The two people stand by a signal fire in an iron basket on a pile of stones, where two ridge roads end. A deep smoking gorge lies between the ridges, and one round rift swirls at the top of each road. A Rock Charger with a big horn runs down one road right at them, big and close (sprite_rock_charger_1797476193174.jpg), three Ember Hounds run down the other (sprite_ember_hound_1797513833295.jpg), and a Shock Trap sparks on the road (sprite_shock_trap_1797476106988.jpg).
3. cutscene_w5_l4_victory_r1: the signal fire burns tall, the ridges are empty and both rifts are closed and gone. The Warden and the Runner look down to the floor of the caldera, where a giant forge glows orange and white and a huge dark shadow of stone and ash begins to rise in the smoke. Paint only the shadow.
4. cutscene_w5_l5_opening_r1: the Titan Forge. A giant anvil of black iron beside a pool of white-hot metal, with one round rift swirling behind it. The Ashfall Titan, huge, made of stone and ash with lava in its cracks, towers over the forge and over the two people (sprite_ash_titan_1797526822645.jpg). Two Fire Elementals burn on the road close to them (sprite_fire_elemental_1797526916910.jpg), and a Plasma Cannon stands ready beside them (sprite_plasma_cannon_1797526724037.jpg). Serious and tense, with no gore.
5. cutscene_w5_defeat_r1: an action picture (rule 4). A ridge of black rock. A Rock Charger, huge and close, smashes the iron basket of the signal fire with its horn, and sparks and stones fly (sprite_rock_charger_1797476193174.jpg). Two Ember Hounds run in behind it (sprite_ember_hound_1797513833295.jpg). The Warden stands with her feet apart and her staff raised, and a bright cyan arc of light shields her and the Runner.

PUT THEM IN. In src/data/level1.ts change only the "image" value of these beats to the new file's path. Change nothing else in the file:
- w5-l03-vic-v1-1 gets picture 1
- w5-l04-open-v1-1 gets picture 2
- w5-l04-vic-v1-1 gets picture 3
- w5-l05-open-v1-1 gets picture 4
- w5-l01-def-v1-1, w5-l02-def-v1-1, w5-l03-def-v1-1, w5-l04-def-v1-1, w5-l05-def-v1-1 get picture 5

Leave alone: every other picture, the battle maps, the videos, src/data/cutsceneScripts.ts, the voice clips, the battle and the numbers. Do not touch w5-l05-vic-v1-1 or public/assets/video/w5-boss-victory.mp4. Do not delete any old picture.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-578: World 5 cutscene pictures part 2 (l3 victory, l4 opening, l4 victory, l5 opening, defeat) painted again in the World 1 to 3 look."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. In every picture the Runner is as tall as the Warden, all black, seen from behind, and you can see the Warden's face.
3. The camera is at eye level, the creatures are big and close, and every rift is a round swirl.
4. Every picture is dark with orange lava light.
5. A loss on any World 5 level shows the new action picture, and a win on the boss level still plays its video.
6. No letters and no extra people. If one picture is wrong, tell AI Studio which one to paint again and which rule it broke.

CLAUDE TESTS AFTER:
Only the nine image lines changed in level1.ts; sizes; Claude looks at each picture against the seven rules and its scene words; `cutscenes_world.py` with W=5 and PICS=1 at both sizes; `cutscene_crop.py`.

---

## S-579: World 6 cutscene pictures in the World 1 to 3 look, part 1 (5 pictures). Sync now

Status: ready
Prewritten code: no (art and five picture lines)
Goes with: Mr. Scott's decision, December 30 ([the look](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/CUTSCENE-LOOK.md))

PASTE INTO AI STUDIO:

```
Task S-579: paint five World 6 cutscene pictures again in the World 1 to 3 look and put them in their scenes. Do only this task. S-578 must already be built. Files: five new pictures in src/assets/images/, the five "image" lines named below in src/data/level1.ts, docs/SESSION-LOG.md.

FIRST read docs/CUTSCENE-LOOK.md in the director's repo (jimmaoscott-lang/rift-runners, main) and follow every line of it for every picture: the three reference pictures to pass every time, the seven rules of the look, and the rules that stay.

THE SEVEN RULES IN SHORT (the page has the full text): 1. The Runner is as tall as the Warden, all black with long sleeves, seen only from behind. 2. The camera is at eye level just behind the two people, who are big and in front; never a view from above. 3. We see the Warden's face. 4. A defeat is an action picture. 5. The picture is dark with one bright color through it. 6. Every rift is a round purple swirl. 7. Threats are big and close.

WORLD 6 is Skyport Zero, a base that floats in the open sky: old wooden docks and blue-gray steel plates, ropes and crates, under a deep blue evening sky with huge dark clouds. The enemy machines are dark steel with brass bands and purple lights. The one bright color is gold: the brass lamps and the low sun on the edges of the clouds. Mood picture, pass it as a fourth reference: src/assets/images/cutscene_w6_l4_opening_1798597259239.jpg (take only the dark sky and the steel; not the people, their sizes or the camera).

THE FIVE PICTURES. Creature and tower game pictures are in src/assets/images/; pass each one named as a reference too.
1. cutscene_w6_l1_opening_r1: Skyport Docks. The two people stand in front at the left on a wooden dock high in the sky. A tall brass and stone lighthouse with a gold lamp stands on the dock close behind them. A rope bridge runs from the dock into the clouds, and one round rift swirls on a far dock at each side. Two Sky Gliders dive at them out of the clouds, big and close (sprite_sky_glider_1797556244181.jpg), one Hover Bot in its pale blue bubble shell walks up the bridge (sprite_hover_bot_1797556363695.jpg), and a Drone Bay stands beside them with two small drones in the air (sprite_drone_bay_1797556112105.jpg).
2. cutscene_w6_l1_victory_r1: the same dock, calm now, with gold light on the clouds. Both rifts are closed and gone and the lighthouse shines. The Warden and the Runner look across the clouds to a huge steel hangar with its wide doors open and holes in its wooden floor.
3. cutscene_w6_l2_opening_r1: Hangar Nine. Inside a huge dark hangar with a floor of planks and steel. Ragged holes in the floor show the evening sky below. One round rift swirls in each of the two big side doors. A small stone radar post with a dish and a gold lamp stands by the two people. One Riot Mech walks at them behind its tall shield, big and close (sprite_riot_mech_1797714983074.jpg), one Jet Trooper flies in over it (sprite_jet_trooper_1797714912478.jpg), and a Sonic Cannon beside them sends out pale rings (sprite_sonic_cannon_1797714828016.jpg).
4. cutscene_w6_l2_victory_r1: the hangar is quiet and both side doors are shut. Paint the two doors closed, with no rift. The dish on the radar post still turns. Through a broken wall the Warden and the Runner look up at a ring of wooden planks high in the clouds, with one small gold light on it.
5. cutscene_w6_l3_opening_r1: Cloud Deck. A deck of planks and steel high in thick mist, at the edge of one big ragged hole with open sky below. Two round rifts swirl at the far side. A brass beacon lamp glows gold by the two people. One Storm Mech with small sparks on its shoulders walks along the planks at them, big and close (sprite_storm_mech_1797726560912.jpg), one Cloud Ray, a pale metal ray, slides half hidden through the mist (sprite_cloud_ray_1797726443490.jpg), and a Radar Tower beside them turns its dish (sprite_radar_tower_1797726016668.jpg).

PUT THEM IN. In src/data/level1.ts change only the "image" value of these beats to the new file's path. Change nothing else in the file:
- w6-l01-open-v1-1 gets picture 1
- w6-l01-vic-v1-1 gets picture 2
- w6-l02-open-v1-1 gets picture 3
- w6-l02-vic-v1-1 gets picture 4
- w6-l03-open-v1-1 gets picture 5

Leave alone: every other picture, the battle maps, the videos, src/data/cutsceneScripts.ts, the voice clips, the battle and the numbers. Do not delete any old picture.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-579: World 6 cutscene pictures part 1 (l1 opening, l1 victory, l2 opening, l2 victory, l3 opening) painted again in the World 1 to 3 look."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. In every picture the Runner is as tall as the Warden, all black, seen from behind, and you can see the Warden's face.
3. The camera is at eye level, the creatures are big and close, and every rift is a round swirl.
4. Every picture is a dark evening sky with gold light.
5. No letters and no extra people. If one picture is wrong, tell AI Studio which one to paint again and which rule it broke.

CLAUDE TESTS AFTER:
Only the five image lines changed in level1.ts; sizes; Claude looks at each picture against the seven rules and its scene words; `cutscenes_world.py` with W=6 at both sizes; `cutscene_crop.py`.

---

## S-580: World 6 cutscene pictures in the World 1 to 3 look, part 2 (5 pictures). Sync now

Status: ready
Prewritten code: no (art and nine picture lines)
Goes with: Mr. Scott's decision, December 30 ([the look](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/CUTSCENE-LOOK.md))

PASTE INTO AI STUDIO:

```
Task S-580: paint five World 6 cutscene pictures again in the World 1 to 3 look and put them in their scenes. Do only this task. S-579 must already be built. Files: five new pictures in src/assets/images/, the nine "image" lines named below in src/data/level1.ts, docs/SESSION-LOG.md.

FIRST read docs/CUTSCENE-LOOK.md in the director's repo (jimmaoscott-lang/rift-runners, main) and follow every line of it for every picture: the three reference pictures to pass every time, the seven rules of the look, and the rules that stay.

THE SEVEN RULES IN SHORT (the page has the full text): 1. The Runner is as tall as the Warden, all black with long sleeves, seen only from behind. 2. The camera is at eye level just behind the two people, who are big and in front; never a view from above. 3. We see the Warden's face. 4. A defeat is an action picture. 5. The picture is dark with one bright color through it. 6. Every rift is a round purple swirl. 7. Threats are big and close.

WORLD 6 is Skyport Zero, a base that floats in the open sky: old wooden docks and blue-gray steel plates, ropes and crates, under a deep blue evening sky with huge dark clouds. The enemy machines are dark steel with brass bands and purple lights. The one bright color is gold: the brass lamps and the low sun on the edges of the clouds. Mood picture, pass it as a fourth reference: src/assets/images/cutscene_w6_l4_opening_1798597259239.jpg (take only the dark sky and the steel; not the people, their sizes or the camera).

THE FIVE PICTURES. Creature and tower game pictures are in src/assets/images/; pass each one named as a reference too.
1. cutscene_w6_l3_victory_r1: the deck is quiet, the mist is thin, both rifts are closed and gone, and the beacon is bright. The Warden and the Runner look toward a tall steel frame inside a dark storm cloud. A soft glow lights the cloud from inside. Do not paint a bright lightning bolt.
2. cutscene_w6_l4_opening_r1: Storm Gantry. The top of a tall steel frame in a dark storm sky with rain. A tall copper storm rod with a glowing gold glass ball stands by the two people. Two round rifts swirl at the far end of the walkway. One giant Airship drifts in low and close over them (sprite_airship_1797795752833.jpg), two Hornet Drones fly at them beside it (sprite_gun_drone_1797795899870.jpg), and a Missile Silo stands open beside them (sprite_missile_silo_1797795611966.jpg). Do not paint a bright lightning bolt.
3. cutscene_w6_l4_victory_r1: the storm is moving off, both rifts are closed and gone, and the first gold sun comes through the clouds. The storm rod still stands. The Warden and the Runner look up at a dark stone and steel fortress on a floating rock, with a tall iron gate and a purple glow inside the gate.
4. cutscene_w6_l5_opening_r1: Overlord Spire. The two people stand by a brass beacon lamp at the foot of a dark fortress high in the sky. Wide steps climb to an open iron gate, and one round rift swirls inside the gate. The Skyport Overlord, a huge robot in black armor with a brass crown and a violet cape, stands on the steps and towers over them (sprite_skyport_overlord_1797947532384.jpg). Two Escort Gunships fly beside it (sprite_escort_gunship_1797947531530.jpg), and an Orbital Laser with a thin pale beam from the sky stands ready beside them (sprite_orbital_laser_1797947532316.jpg). Serious and tense, with no gore.
5. cutscene_w6_defeat_r1: an action picture (rule 4). A wooden dock in the evening sky. A Riot Mech, huge and close, smashes a brass lamp post with its shield, and glass and splinters fly (sprite_riot_mech_1797714983074.jpg). Two Sky Gliders dive in behind it (sprite_sky_glider_1797556244181.jpg). The Warden stands with her feet apart and her staff raised, and a bright cyan arc of light shields her and the Runner.

PUT THEM IN. In src/data/level1.ts change only the "image" value of these beats to the new file's path. Change nothing else in the file:
- w6-l03-vic-v1-1 gets picture 1
- w6-l04-open-v1-1 gets picture 2
- w6-l04-vic-v1-1 gets picture 3
- w6-l05-open-v1-1 gets picture 4
- w6-l01-def-v1-1, w6-l02-def-v1-1, w6-l03-def-v1-1, w6-l04-def-v1-1, w6-l05-def-v1-1 get picture 5

Leave alone: every other picture, the battle maps, the videos, src/data/cutsceneScripts.ts, the voice clips, the battle and the numbers. Do not touch w6-l05-vic-v1-1 or public/assets/video/w6-boss-victory.mp4. Do not delete any old picture.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-580: World 6 cutscene pictures part 2 (l3 victory, l4 opening, l4 victory, l5 opening, defeat) painted again in the World 1 to 3 look."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. In every picture the Runner is as tall as the Warden, all black, seen from behind, and you can see the Warden's face.
3. The camera is at eye level, the creatures are big and close, and every rift is a round swirl.
4. Every picture is a dark evening sky with gold light.
5. A loss on any World 6 level shows the new action picture, and a win on the boss level still plays its video.
6. No letters and no extra people. If one picture is wrong, tell AI Studio which one to paint again and which rule it broke.

CLAUDE TESTS AFTER:
Only the nine image lines changed in level1.ts; sizes; Claude looks at each picture against the seven rules and its scene words; `cutscenes_world.py` with W=6 and PICS=1 at both sizes; `cutscene_crop.py`.

---

## S-581: World 7 cutscene pictures in the World 1 to 3 look, part 1 (5 pictures). Sync now

Status: ready
Prewritten code: no (art and five picture lines)
Goes with: Mr. Scott's decision, December 30 ([the look](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/CUTSCENE-LOOK.md))

PASTE INTO AI STUDIO:

```
Task S-581: paint five World 7 cutscene pictures again in the World 1 to 3 look and put them in their scenes. Do only this task. S-580 must already be built. Files: five new pictures in src/assets/images/, the five "image" lines named below in src/data/level1.ts, docs/SESSION-LOG.md.

FIRST read docs/CUTSCENE-LOOK.md in the director's repo (jimmaoscott-lang/rift-runners, main) and follow every line of it for every picture: the three reference pictures to pass every time, the seven rules of the look, and the rules that stay.

THE SEVEN RULES IN SHORT (the page has the full text): 1. The Runner is as tall as the Warden, all black with long sleeves, seen only from behind. 2. The camera is at eye level just behind the two people, who are big and in front; never a view from above. 3. We see the Warden's face. 4. A defeat is an action picture. 5. The picture is dark with one bright color through it. 6. Every rift is a round purple swirl. 7. Threats are big and close.

WORLD 7 is the Sunken Vault, an ancient place under the ground: huge gray stone blocks in deep shadow, moss in the cracks, dark teal flood water, old doors with worn gold trim. The camp is one stone lamp post with a warm lantern. The one bright color is orange gold: the fire in the iron fire baskets and the shine of the old gold. Mood picture, pass it as a fourth reference: src/assets/images/cutscene_w7_l5_opening_1798600308604.jpg (take only the stone, the fire baskets and the colors; not the people, their sizes or the camera).

THE FIVE PICTURES. Creature and tower game pictures are in src/assets/images/; pass each one named as a reference too.
1. cutscene_w7_l1_opening_r1: Vault Gate. A big underground hall with a huge old stone gate, and one round rift swirls inside the gate. Dark teal water with broken pillars lies at one side. One Vault Guardian, a stone giant with moss on its shoulders, walks out right at the two people, big and close (sprite_vault_guardian_1797956975732.jpg), a crowd of small dark beetles runs at its feet (sprite_tomb_swarm_1797956969337.jpg), and a Chrono Tower with a clock and an hourglass stands beside them (sprite_chrono_tower_1797956967631.jpg). The two people stand in front at the left by the lamp post.
2. cutscene_w7_l1_victory_r1: the gate is shut and dark and the rift is closed and gone. One stone giant stands still beside the gate, gray like an old statue (Mr. Scott: the statue stays). The Warden and the Runner look down a stone hall where carved blocks glow with soft cyan shapes. Keep the shapes simple, and paint no real letters or numbers.
3. cutscene_w7_l2_opening_r1: Rune Hall. A wide dark stone hall with low square blocks that glow with simple cyan shapes. One round rift swirls in each of two old doors. One Rune Golem in a glowing cyan shell marches right at the two people, big and close (sprite_rune_golem_1798032839329.jpg), two small pale green Glyph Wisps rush past it (sprite_glyph_wisp_1798033017423.jpg), and an Arc Lance beside them points down the hall (sprite_arc_lance_1798032594380.jpg). Paint no real letters or numbers.
4. cutscene_w7_l2_victory_r1: the hall is quiet, both doors are shut with no rift, and the glow on the blocks is gone. The Warden and the Runner look through an arch into a room full of gold light, where tall gold statues in hoods stand in rows.
5. cutscene_w7_l3_opening_r1: Gilded Crypt. A hall of tall gold statues in hoods with folded hands, shining in the firelight. Three doors stand open with one round rift swirling in each. One Gilded Beetle, big and gold, walks right at the two people, close (sprite_gilded_beetle_1798048031098.jpg), one Crystal Spider made of clear crystal runs beside it (sprite_crystal_spider_1798048180983.jpg), and a Gamma Ray with a yellow-green glass tube stands beside them (sprite_gamma_ray_1798047890041.jpg).

PUT THEM IN. In src/data/level1.ts change only the "image" value of these beats to the new file's path. Change nothing else in the file:
- w7-l01-open-v1-1 gets picture 1
- w7-l01-vic-v1-1 gets picture 2
- w7-l02-open-v1-1 gets picture 3
- w7-l02-vic-v1-1 gets picture 4
- w7-l03-open-v1-1 gets picture 5

Leave alone: every other picture, the battle maps, the videos, src/data/cutsceneScripts.ts, the voice clips, the battle and the numbers. Do not delete any old picture.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-581: World 7 cutscene pictures part 1 (l1 opening, l1 victory, l2 opening, l2 victory, l3 opening) painted again in the World 1 to 3 look."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. In every picture the Runner is as tall as the Warden, all black, seen from behind, and you can see the Warden's face.
3. The camera is at eye level, the creatures are big and close, and every rift is a round swirl.
4. Every picture is dark stone with orange gold firelight.
5. No letters and no extra people. If one picture is wrong, tell AI Studio which one to paint again and which rule it broke.

CLAUDE TESTS AFTER:
Only the five image lines changed in level1.ts; sizes; Claude looks at each picture against the seven rules and its scene words; `cutscenes_world.py` with W=7 at both sizes; `cutscene_crop.py`.

---

## S-582: World 7 cutscene pictures in the World 1 to 3 look, part 2 (5 pictures). Sync now

Status: ready
Prewritten code: no (art and nine picture lines)
Goes with: Mr. Scott's decision, December 30 ([the look](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/CUTSCENE-LOOK.md))

PASTE INTO AI STUDIO:

```
Task S-582: paint five World 7 cutscene pictures again in the World 1 to 3 look and put them in their scenes. Do only this task. S-581 must already be built. Files: five new pictures in src/assets/images/, the nine "image" lines named below in src/data/level1.ts, docs/SESSION-LOG.md.

FIRST read docs/CUTSCENE-LOOK.md in the director's repo (jimmaoscott-lang/rift-runners, main) and follow every line of it for every picture: the three reference pictures to pass every time, the seven rules of the look, and the rules that stay.

THE SEVEN RULES IN SHORT (the page has the full text): 1. The Runner is as tall as the Warden, all black with long sleeves, seen only from behind. 2. The camera is at eye level just behind the two people, who are big and in front; never a view from above. 3. We see the Warden's face. 4. A defeat is an action picture. 5. The picture is dark with one bright color through it. 6. Every rift is a round purple swirl. 7. Threats are big and close.

WORLD 7 is the Sunken Vault, an ancient place under the ground: huge gray stone blocks in deep shadow, moss in the cracks, dark teal flood water, old doors with worn gold trim. The camp is one stone lamp post with a warm lantern. The one bright color is orange gold: the fire in the iron fire baskets and the shine of the old gold. Mood picture, pass it as a fourth reference: src/assets/images/cutscene_w7_l5_opening_1798600308604.jpg (take only the stone, the fire baskets and the colors; not the people, their sizes or the camera).

THE FIVE PICTURES. Creature and tower game pictures are in src/assets/images/; pass each one named as a reference too.
1. cutscene_w7_l3_victory_r1: the hall of gold is quiet and all three doors are shut, with no rift. The Warden and the Runner look into the next room, where sand pours down from a crack in the roof and spreads over the stone floor.
2. cutscene_w7_l4_opening_r1: Shifting Sands. A stone hall that fills with pale sand. One round rift swirls in a door, and the sand turns in a slow swirl in a round pit in the floor. One Sand Wraith, a hooded shape of blowing sand, rushes right at the two people, big and close (sprite_sand_wraith_1798130108097.jpg), two dark twin shadows run side by side behind it (sprite_shadow_twin_1798130221897.jpg), and an Ion Beam with three round lenses stands beside them (sprite_ion_beam_1798129726230.jpg).
3. cutscene_w7_l4_victory_r1: the sand is still and the rift is closed and gone. The Warden and the Runner stand in front of the last door, a huge one with worn gold trim. It is open just a crack (Mr. Scott: this door stays open), and through it they see wide steps and a dark throne that looks empty, in purple light.
4. cutscene_w7_l5_opening_r1: Keeper Throne. The throne room at the heart of the vault, with wide steps, fire baskets and iron chains on the walls, and one round rift swirling behind an old stone throne. The Vault Keeper, a giant of stone and gold with a tall gold helm and a ring of keys, stands up from the throne and towers over the two people (sprite_vault_keeper_1798206912226.jpg). Two Vault Drakes made of sand fly beside it (sprite_vault_drake_1798206722286.jpg), and a Phase Sniper stands ready beside them (sprite_phase_sniper_1798206562168.jpg). Serious and tense, with no gore.
5. cutscene_w7_defeat_r1: an action picture (rule 4). An old stone hall. A Vault Guardian, a stone giant, huge and close, smashes the stone lamp post with its fist, and the lantern and chips of stone fly (sprite_vault_guardian_1797956975732.jpg). A crowd of small dark beetles runs in at its feet (sprite_tomb_swarm_1797956969337.jpg). The Warden stands with her feet apart and her staff raised, and a bright cyan arc of light shields her and the Runner.

PUT THEM IN. In src/data/level1.ts change only the "image" value of these beats to the new file's path. Change nothing else in the file:
- w7-l03-vic-v1-1 gets picture 1
- w7-l04-open-v1-1 gets picture 2
- w7-l04-vic-v1-1 gets picture 3
- w7-l05-open-v1-1 gets picture 4
- w7-l01-def-v1-1, w7-l02-def-v1-1, w7-l03-def-v1-1, w7-l04-def-v1-1, w7-l05-def-v1-1 get picture 5

Leave alone: every other picture, the battle maps, the videos, src/data/cutsceneScripts.ts, the voice clips, the battle and the numbers. Do not touch w7-l05-vic-v1-1 or public/assets/video/w7-boss-victory.mp4. Do not delete any old picture.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-582: World 7 cutscene pictures part 2 (l3 victory, l4 opening, l4 victory, l5 opening, defeat) painted again in the World 1 to 3 look."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. In every picture the Runner is as tall as the Warden, all black, seen from behind, and you can see the Warden's face.
3. The camera is at eye level, the creatures are big and close, and every rift is a round swirl.
4. Every picture is dark stone with orange gold firelight.
5. A loss on any World 7 level shows the new action picture, and a win on the boss level still plays its video.
6. No letters and no extra people. If one picture is wrong, tell AI Studio which one to paint again and which rule it broke.

CLAUDE TESTS AFTER:
Only the nine image lines changed in level1.ts; sizes; Claude looks at each picture against the seven rules and its scene words; `cutscenes_world.py` with W=7 and PICS=1 at both sizes; `cutscene_crop.py`.

---

## S-583: World 8 cutscene pictures in the World 1 to 3 look, part 1 (5 pictures). Sync now

Status: ready
Prewritten code: no (art and five picture lines)
Goes with: Mr. Scott's decision, December 30 ([the look](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/CUTSCENE-LOOK.md))

PASTE INTO AI STUDIO:

```
Task S-583: paint five World 8 cutscene pictures again in the World 1 to 3 look and put them in their scenes. Do only this task. S-582 must already be built. Files: five new pictures in src/assets/images/, the five "image" lines named below in src/data/level1.ts, docs/SESSION-LOG.md.

FIRST read docs/CUTSCENE-LOOK.md in the director's repo (jimmaoscott-lang/rift-runners, main) and follow every line of it for every picture: the three reference pictures to pass every time, the seven rules of the look, and the rules that stay.

THE SEVEN RULES IN SHORT (the page has the full text): 1. The Runner is as tall as the Warden, all black with long sleeves, seen only from behind. 2. The camera is at eye level just behind the two people, who are big and in front; never a view from above. 3. We see the Warden's face. 4. A defeat is an action picture. 5. The picture is dark with one bright color through it. 6. Every rift is a round purple swirl. 7. Threats are big and close.

WORLD 8 is the Rift Core, where the rifts begin: a bare plain of cracked gray-brown rock that ends at a cliff, under a dark violet and deep red sky with no sun. The camp is one stone lamp post with a warm lantern. The one bright color is violet: the clusters of pale violet crystal and the light of the rifts. Mood picture, pass it as a fourth reference: src/assets/images/cutscene_w8_l1_opening_c1_1798649915689.jpg (trial C-1: take the place, the colors and the two people; do not copy its rifts, which are flames).

THE FIVE PICTURES. Creature and tower game pictures are in src/assets/images/; pass each one named as a reference too. Picture 1 replaces the trial picture C-1.
1. cutscene_w8_l1_opening_r1: Rift Edge. The cracked plain at the edge of a cliff, with a thin glowing violet crack in the ground. Two round rifts swirl side by side ahead. One Void Hulk, a huge beast of black rock plates, walks right at the two people, big and close (sprite_void_hulk_1798226902733.jpg), one Rift Wraith, a torn dark cloak with a hood, flies in fast beside it (sprite_rift_wraith_1798226765276.jpg), and a Photon Cannon with a warm white light in its barrel stands beside them (sprite_photon_cannon_1798226651233.jpg). The Warden and the Runner stand in front by the lamp post.
2. cutscene_w8_l1_victory_r1: both rifts are closed and gone, and the crack in the ground is dark. The Warden and the Runner look across the plain to a big sharp sheet of black glass that stands in the ground, with one pale road leading to it.
3. cutscene_w8_l2_opening_r1: Null Field. A bare rock plain with a big sharp sheet of black glass in the ground ahead, and one round rift swirling beyond it. One Mirror Knight in silver plates with a tall mirror shield walks right at the two people, big and close (sprite_mirror_knight_1798314786137.jpg), a tight cloud of black shards flies at them (sprite_null_swarm_1798314681570.jpg), and a Photon Spire with a small bright star at its tip stands beside them (sprite_photon_spire_1798314556808.jpg).
4. cutscene_w8_l2_victory_r1: the plain is quiet and the rift is closed and gone. The Warden and the Runner look at a long pool of still, dark teal water in the cracked rock. Nothing glows in the water.
5. cutscene_w8_l3_opening_r1: Hydra Pools. The two people stand on a pale road at the edge of a long, dark teal pool. The road runs around the pool, never through it. One round rift swirls at the far side. One Rift Hydra with three heads comes along the road right at them, big and close (sprite_rift_hydra_1798350593989.jpg), a Shade Lord in dark armor stands half hidden in the shadow (sprite_shade_lord_1798350759774.jpg), and a Starfall Array, shaped like a crown, sends pale streaks of light down from the sky (sprite_starfall_array_1798351321044.jpg). Nothing glows in the water.

PUT THEM IN. In src/data/level1.ts change only the "image" value of these beats to the new file's path. Change nothing else in the file:
- w8-l01-open-v1-1 gets picture 1
- w8-l01-vic-v1-1 gets picture 2
- w8-l02-open-v1-1 gets picture 3
- w8-l02-vic-v1-1 gets picture 4
- w8-l03-open-v1-1 gets picture 5

Leave alone: every other picture, the battle maps, the videos, src/data/cutsceneScripts.ts, the voice clips, the battle and the numbers. Do not delete any old picture.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-583: World 8 cutscene pictures part 1 (l1 opening, l1 victory, l2 opening, l2 victory, l3 opening) painted again in the World 1 to 3 look."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. In every picture the Runner is as tall as the Warden, all black, seen from behind, and you can see the Warden's face.
3. The camera is at eye level, the creatures are big and close, and every rift is a round swirl.
4. Every picture is dark with violet light.
5. No letters and no extra people. If one picture is wrong, tell AI Studio which one to paint again and which rule it broke.

CLAUDE TESTS AFTER:
Only the five image lines changed in level1.ts; sizes; Claude looks at each picture against the seven rules and its scene words; `cutscenes_world.py` with W=8 at both sizes; `cutscene_crop.py`.

---

## S-584: World 8 cutscene pictures in the World 1 to 3 look, part 2 (5 pictures). Sync now

Status: ready
Prewritten code: no (art and nine picture lines)
Goes with: Mr. Scott's decision, December 30 ([the look](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/CUTSCENE-LOOK.md))

PASTE INTO AI STUDIO:

```
Task S-584: paint five World 8 cutscene pictures again in the World 1 to 3 look and put them in their scenes. Do only this task. S-583 must already be built. Files: five new pictures in src/assets/images/, the nine "image" lines named below in src/data/level1.ts, docs/SESSION-LOG.md.

FIRST read docs/CUTSCENE-LOOK.md in the director's repo (jimmaoscott-lang/rift-runners, main) and follow every line of it for every picture: the three reference pictures to pass every time, the seven rules of the look, and the rules that stay.

THE SEVEN RULES IN SHORT (the page has the full text): 1. The Runner is as tall as the Warden, all black with long sleeves, seen only from behind. 2. The camera is at eye level just behind the two people, who are big and in front; never a view from above. 3. We see the Warden's face. 4. A defeat is an action picture. 5. The picture is dark with one bright color through it. 6. Every rift is a round purple swirl. 7. Threats are big and close.

WORLD 8 is the Rift Core, where the rifts begin: a bare plain of cracked gray-brown rock that ends at a cliff, under a dark violet and deep red sky with no sun. The camp is one stone lamp post with a warm lantern. The one bright color is violet: the clusters of pale violet crystal and the light of the rifts. Mood picture, pass it as a fourth reference: src/assets/images/cutscene_w8_l1_opening_c1_1798649915689.jpg (trial C-1: take the place, the colors and the two people; do not copy its rifts, which are flames).

THE FIVE PICTURES. Creature and tower game pictures are in src/assets/images/; pass each one named as a reference too. Picture 5 replaces the trial defeat picture C-1.
1. cutscene_w8_l3_victory_r1: the water is flat and still and the rift is closed and gone. The Warden and the Runner stand at the top of a steep slope and look down into a deep, dark hollow. One small lantern shines on its floor.
2. cutscene_w8_l4_opening_r1: Blackout Hollow. The floor of a deep hollow with steep brown rock walls. Most lights are out, and the staff and the lantern light the two people. Three big dark Gloom Moths crawl along the road right at them, close (sprite_gloom_moth_1798404982204.jpg), one Prism Drake with pale scales flies low over them (sprite_prism_drake_1798405163249.jpg), and a Nova Bomb, a huge dark metal ball in a frame, stands beside them (sprite_nova_bomb_1798404861982.jpg).
3. cutscene_w8_l4_victory_r1: the hollow is bright again with many small warm lanterns. The Warden and the Runner stand on the rim and look at the last place, far away: two small round rifts and a deep round pit with pale violet light coming up out of it.
4. cutscene_w8_l5_opening_r1: the Heart of the Rift. A deep round pit with violet light inside, and one round rift swirling at each side of the plain. The Heart, a giant black beast with horns, a mane of black crystal shards and one bright violet crack down its chest, climbs out of the pit and towers over the two people (sprite_rift_behemoth_1798512013508.jpg). One Rift Champion in dark violet plates with a round shield stands at each side of it (sprite_rift_champion_1798502549541.jpg), and a Photon Fortress, a small round castle with a lamp on top, shines warm white beside them (sprite_photon_fortress_1798502295624.jpg). Serious and tense, with no gore.
5. cutscene_w8_defeat_r1: an action picture (rule 4). The cracked plain by the cliff. A Void Hulk, huge and close, smashes the stone lamp post with one arm, and the lantern and chips of stone fly (sprite_void_hulk_1798226902733.jpg). A Rift Wraith flies in behind it (sprite_rift_wraith_1798226765276.jpg), and one round rift swirls far behind. The Warden stands with her feet apart and her staff raised, and a bright cyan arc of light shields her and the Runner.

PUT THEM IN. In src/data/level1.ts change only the "image" value of these beats to the new file's path. Change nothing else in the file:
- w8-l03-vic-v1-1 gets picture 1
- w8-l04-open-v1-1 gets picture 2
- w8-l04-vic-v1-1 gets picture 3
- w8-l05-open-v1-1 gets picture 4
- w8-l01-def-v1-1, w8-l02-def-v1-1, w8-l03-def-v1-1, w8-l04-def-v1-1, w8-l05-def-v1-1 get picture 5

Leave alone: every other picture, the battle maps, the videos, src/data/cutsceneScripts.ts, the voice clips, the battle and the numbers. Do not touch w8-l05-vic-v1-1 or public/assets/video/w8-boss-victory.mp4. Do not delete any old picture.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-584: World 8 cutscene pictures part 2 (l3 victory, l4 opening, l4 victory, l5 opening, defeat) painted again in the World 1 to 3 look."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync now.
2. In every picture the Runner is as tall as the Warden, all black, seen from behind, and you can see the Warden's face.
3. The camera is at eye level, the creatures are big and close, and every rift is a round swirl.
4. Every picture is dark with violet light.
5. A loss on any World 8 level shows the new action picture, and a win on the boss level still plays its video.
6. No letters and no extra people. If one picture is wrong, tell AI Studio which one to paint again and which rule it broke.

CLAUDE TESTS AFTER:
Only the nine image lines changed in level1.ts; sizes; Claude looks at each picture against the seven rules and its scene words; `cutscenes_world.py` with W=8 and PICS=1 at both sizes; `cutscene_crop.py`.

---

# Ready: one prompt for the teacher page

The cutscenes are finished in all eight worlds ([Test 269](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)). S-574 makes the game save the four things the teacher page still needs. Run it before the first student plays, because the game cannot fill them in later.

## S-574: Four more things in the teacher record

Status: ready
Prewritten code: yes ([studio-code/S-574](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-574); tested on Studio 1edd2d5)
Goes with: Mr. Scott's yes, December 29; the [teacher page plan](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/TEACHER-REPORT.md)

PASTE INTO AI STUDIO:

```
Task S-574: the teacher record also saves unfinished battles, what got past and the towers standing, missed words now read right, and Battle Order answers. Students see no change. Do only this task. Files: src/lib/teacherReport.ts, src/game/CanvasBattleEngine.ts, src/components/ResultsScreen.tsx, src/App.tsx, src/components/BattleOrderCard.tsx, BUILD.md, docs/SESSION-LOG.md.

This is prewritten code in the director's repo (jimmaoscott-lang/rift-runners, main): studio-code/S-574/. Read its README.md first.
1. Apply every edit in these five files exactly, in order: teacherReport.ts.edits.txt (15), CanvasBattleEngine.ts.edits.txt (3), ResultsScreen.tsx.edits.txt (1), App.tsx.edits.txt (1), BattleOrderCard.tsx.edits.txt (3).
2. In BUILD.md, next to the teacher record rules, add: "The teacher record also holds unfinished battles, the creatures that reached the Anchor, the towers standing at the end, missed words now read right, and Battle Orders right on the first pick (Mr. Scott, Dec 29, S-574). Never add names, recordings, seconds per word, or what the mic heard."

Leave alone: every rule and number of the battle, the Sheet address, speech checking, voice fits, Spanish supports, the shop, words, pictures, sounds and videos.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-574: four more things in the teacher record (studio-code/S-574)."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Nothing looks different in the game.
2. Sync.

CLAUDE TESTS AFTER:
`apply_edits_check.py`; `s574.test.mts` 19 of 19; `s574_record.py` 9 of 9 at both sizes.
