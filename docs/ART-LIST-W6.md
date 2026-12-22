# World 6 Art List (the art bank)

Written December 17, 2026 (Claude, Opus), with the W6-L1 brief ([docs/BRIEF-W6-L1.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W6-L1.md)). Checked against Studio b6c337d (`src/assets/images/`). This list starts with Level 1 (Skyport Docks). Later World 6 levels are added here at their own brief.

The how-to and the banking rules are the same as World 5: read the first sections of [docs/ART-LIST-W5.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-W5.md) once. The short version is below.

## How to use this list (Mr. Scott)

1. Open AI Studio. Paste the **Banking rules** below once at the start of the sitting.
2. Paste one piece's **Art request**. Check the result against **Check it**. Shrink it to a thumbnail: if you cannot tell what it is at about 64 pixels high, ask for a redo and say what to fix.
3. Make sure the file is saved under `src/assets/images/` with the name pattern shown. AI Studio adds its own number; that is fine.
4. Sync after the sitting. All four W6-L1 pieces together are under 0.7 MB and 4 files.
5. Tick the box here (or tell Claude which are done). Banked art changes nothing for students until the World prompts wire it in.

**Order for W6-L2 (map first):** the map (W6-L2-A) comes first, in its own short sitting, and is synced so Claude can trace it (stage 1b). The three sprites (W6-L2-B to D) can be banked any time before the World sitting.

**Order for W6-L1 (map first):** the map (W6-L1-A) comes first, in its own short sitting, and is synced so Claude can trace it (stage 1b). The three sprites can be banked any time before the World sitting.

## Banking rules (paste this once at the start of each art sitting)

```
Art bank task. Do only this: make the picture I ask for and save it into src/assets/images/ with the file name pattern I give.
Do NOT change any code. Do not touch any .ts or .tsx file, sprites.ts, level1.ts, App.tsx, BattleHUD.tsx, intel.ts or the Balance Lab. Do not add the picture to any level, defender list, creature list, loadout or wave. Do not replace, rename or delete any existing image. Do not make cutscene images.
Keep every picture under the size I give. Compress it. Save as JPG.
When you finish a piece, tell me the file name, the pixel size and the file size in KB.
Add one line to docs/SESSION-LOG.md: "Art bank: added <file names> (not wired in)." Run npm run build to confirm it still builds. Then remind me to sync.
```

## The World 6 look (Skyport Zero)

A sky city above the clouds. Docks and platforms float in open air, joined by long narrow bridges. Below them, far down, a sea of clouds. It must look like nothing before it: no lava, no beach, no snow.

- **Map:** the same 2.5D top-down hand-inked style as every world. Dock platforms of weathered wooden planks on iron frames, with brass rivets, rope coils, crates, mooring posts and small signal lamps. The open sky between platforms shows clouds far below, pale blue and white, with soft shadows; it must read at once as "a drop, nothing to stand on". Bridges are long, narrow plank walkways with rope or iron rails. The road is the plank walkway itself, a little lighter than the dock, the same width as World 5's roads. Each rift is the usual purple swirl (purple against sky blue and warm wood is the World 6 contrast).
- **Creatures:** machines and sky beasts of the rift: dark outline, steel, brass and storm-gray colors, one purple rift glow in the eyes or core, as in every world.
- **Towers:** the usual barrel base with iron bands and one purple rift gem, with a main part on top in its own color. The Drone Bay is the first tower that launches something that flies on its own.
- **Effects are drawn by code** (written with the World prompt): small drones that fly from the bay to their target and back, a zap spark where a drone hits, a faint blue shell around a Hover Bot that flickers when a hit is halved.

## World 6 style lock for maps

Claude writes this block into every World 6 map request, so there is nothing to paste:

```
Style lock: match the drawing quality of src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg, with floating sky docks instead of a beach. A detailed hand-inked illustration with real texture everywhere: weathered wood planks with grain and nail heads, iron frames with rivets, rope coils, crates and mooring posts on the docks, and soft layered clouds far below in the open sky. Natural, slightly muted colors. Every dock edge is irregular (broken plank ends, jutting beams), never a neat geometric shape (no diamonds, circles, octagons or stickers). Thin dark ink lines, not thick bubbly outlines. No large flat areas of one color. Not cartoon, not cute, not a board game, no candy colors, no glossy toy look. No buildings except the ones named. The road shapes must still follow the positions given exactly.
```

When Claude writes a map layout, it names shapes by what they are (a dock, a plank bridge, open sky) and never as a geometric figure.

---

## Level 1: Skyport Docks

Reading lesson: compound words and VC/CV (the first two-syllable words). The map: three floating docks and a hub in open sky. Two roads leave their rifts on the west and east docks, cross open sky on long plank bridges, meet at the hub, and one road crosses a third bridge to the south dock, where it zigzags to the Rift Anchor. No tower can stand in the open sky, so the middle of each long bridge is out of reach of short-range towers. New tower: Drone Bay. New creatures: Sky Glider and Hover Bot. Brief: [docs/BRIEF-W6-L1.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W6-L1.md) (sections 1, 3, 4 and 10).

### [x] W6-L1-A. Map: Skyport Docks

- **Where used:** the battlefield of W6-L1. Claude traces the two roads, the open sky and the tower ground on it (stage 1b), so the road and dock shapes must follow the layout below and the sketch [docs/W6-L1-map-sketch.png](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W6-L1-map-sketch.png) (grey = docks, blue = open sky).
- **Layout (fractions of width and height, 0,0 is the top left):**
  - **West dock:** from the west edge to 0.21 wide, from the top to 0.42 high. **Rift A** on it at (0.03, 0.10).
  - **East dock:** from 0.79 wide to the east edge, from 0.14 to 0.52 high. **Rift B** on it at (0.97, 0.20).
  - **The hub:** a smaller dock in the middle, from 0.37 to 0.63 wide and 0.40 to 0.60 high.
  - **South dock:** from 0.37 to 0.63 wide, from 0.74 high to the bottom edge. The **Rift Anchor** on it at (0.50, 0.92).
  - **Open sky** everywhere else: clouds far below, nothing to stand on.
  - **Road A:** from rift A east along the dock to (0.15, 0.10), south to (0.15, 0.36), then a long plank bridge across open sky to the hub at (0.41, 0.50), and on to the middle of the hub (0.50, 0.50).
  - **Road B:** from rift B west to (0.85, 0.20), south to (0.85, 0.46), then a long plank bridge across open sky to the hub at (0.59, 0.50), and on to (0.50, 0.50).
  - **The one road:** from the middle of the hub straight south over a short plank bridge to the south dock at (0.50, 0.79), east to (0.64, 0.79), south to (0.64, 0.87), west to (0.36, 0.87), south to (0.36, 0.92), and east to the Anchor at (0.50, 0.92). The zigzag runs along the dock's edges.
  - **The Rift Anchor** at (0.50, 0.92): the skyport's signal tower, a short round brass tower with a glass lamp room at the top that glows amber, on a stone base, with mooring ropes.
- **Must show:** plank docks with crates, rope coils, mooring posts and small signal lamps; long rope-railed plank bridges; clouds far below in the open sky. Keep the docks open for towers (no painted pads, no large crates in the middle of a dock).
- **Keep clear of:** road, rift or Anchor in the bottom-left corner (28% wide by 18% high; the Rift Locks bar sits there). That corner is open sky in this layout.
- **Spec:** `src/assets/images/map_w6_l1_skyport_docks_<number>.jpg`. 1400 x 782 JPG, under 300 KB.
- **Check it:** two rifts, two long bridges over open sky meeting at the hub, one short bridge south, the zigzag on the south dock, the brass signal tower at the end; the sky clearly reads as a drop; no text.
- **Art request:**

```
Make a battle map painting for a level called Skyport Docks in a teen fantasy tower defense game. Same 2.5D top-down hand-inked illustrated style as the Saltglass Shore map (src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg), but the land is a sky city: floating docks of weathered wooden planks on iron frames, high above a sea of clouds. Positions are fractions of the picture's width and height, from the top left. Four floating docks with rough, broken plank edges: a west dock from the left edge to 0.21 of the width and from the top to 0.42 of the height; an east dock from 0.79 of the width to the right edge and from 0.14 to 0.52 of the height; a smaller hub dock in the middle from 0.37 to 0.63 of the width and 0.40 to 0.60 of the height; a south dock from 0.37 to 0.63 of the width and from 0.74 of the height to the bottom edge. Everything else is open sky with soft layered clouds far below, clearly a drop. A purple swirling rift on the west dock at (0.03, 0.10) and a second purple swirling rift on the east dock at (0.97, 0.20). The road is a plank walkway a little lighter than the docks, the same width as Saltglass Shore's road. Road A starts in the west rift, runs east to (0.15, 0.10), south to (0.15, 0.36), then becomes a long narrow rope-railed plank bridge across open sky to the hub at (0.41, 0.50) and on to (0.50, 0.50). Road B starts in the east rift, runs west to (0.85, 0.20), south to (0.85, 0.46), then a long rope-railed plank bridge across open sky to the hub at (0.59, 0.50) and on to (0.50, 0.50). From (0.50, 0.50) one road runs south over a short plank bridge to the south dock at (0.50, 0.79), east to (0.64, 0.79), south to (0.64, 0.87), west to (0.36, 0.87), south to (0.36, 0.92), and east to (0.50, 0.92). At (0.50, 0.92) stands the skyport signal tower: a short round brass tower with a glass lamp room on top that glows amber, on a stone base, with mooring ropes. On the docks: crates, rope coils, mooring posts and small signal lamps near the edges, with open plank floor in the middle and no tower pads. Keep the bottom-left corner (28% of the width, 18% of the height) free of road, rift and tower. No text, no creatures, no towers, no airships.
Style lock: match the drawing quality of src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg, with floating sky docks instead of a beach. A detailed hand-inked illustration with real texture everywhere: weathered wood planks with grain and nail heads, iron frames with rivets, rope coils, crates and mooring posts on the docks, and soft layered clouds far below in the open sky. Natural, slightly muted colors. Every dock edge is irregular (broken plank ends, jutting beams), never a neat geometric shape (no diamonds, circles, octagons or stickers). Thin dark ink lines, not thick bubbly outlines. No large flat areas of one color. Not cartoon, not cute, not a board game, no candy colors, no glossy toy look. No buildings except the ones named. The road shapes must still follow the positions given exactly.
Save as src/assets/images/map_w6_l1_skyport_docks_<number>.jpg, 1400 x 782 JPG, under 300 KB.
```

### [x] W6-L1-B. Drone Bay (tower sprite)

- **Where used:** the new tower (code id `drone`, cost 170). Tower bar, Loadout, Level Report, Intel and the map. The World prompt draws small drones leaving from a point near the top of the sprite.
- **Must show:** the usual barrel base with iron bands and one purple rift gem; on top, a round brass launch deck with an open hatch, and two small four-rotor drones hovering just above it (one lifting off, one landing), each with a tiny blue spark at its nose. Brass, steel and blue.
- **Different from:** the Tesla Spire (a coil with lightning), the Rocket Launcher (tubes), the Harpoon Gun (a barrel): this one has no barrel; its weapon is the little drones.
- **Spec:** `src/assets/images/sprite_drone_bay_<number>.jpg`. 512 x 512, white `#FFFFFF` background, 30 to 90 KB (limit 120 KB). Front view. Fills about 85% of the square.
- **Check it:** at 64 pixels you see a tower with little drones above it; not a Tesla coil; closed dark outline; pure white background.
- **Art request:**

```
Make a game sprite of a Drone Bay defender tower for a teen fantasy tower defense game, in the same style as the Harpoon Gun sprite (src/assets/images/sprite_harpoon_gun_1796921119202.jpg). A wooden barrel base with iron bands and one small purple gem. On top, a round brass launch deck with an open hatch, and two small four-rotor drones hovering just above it, one lifting off and one landing, each with a tiny blue electric spark at its nose. Brass, steel and blue. No gun barrel, no coil. Front view. Hand-inked dark outline, rich painterly color, serious fantasy style, not cute. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_drone_bay_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [x] W6-L1-C. Sky Glider (creature sprite)

- **Where used:** the new flier (code id `skyglider`, health 160, fast). Called "the wing" in the battle orders.
- **Must show:** a lean rift creature that glides on wide stiff wings like a manta ray or a hang glider: storm-gray leathery wings with thin bone struts, a narrow body, a long thin tail, two purple glowing eyes. Wings spread flat, seen from above and a little to the side, facing right.
- **Different from:** the Storm Hawk (a bird with feathers), the Ash Imp (a small imp with arms), the Rift Bat (bat wings, small): this one is a wide flat glider with no arms and no feathers.
- **Spec:** `src/assets/images/sprite_sky_glider_<number>.jpg`. 512 x 512, white background, under 120 KB, fills about 85% of the square. Drawn at normal creature size.
- **Check it:** at 64 pixels you see a flat gray glider shape with purple eyes; clearly not a bird or the Ash Imp; not cute.
- **Art request:**

```
Make a game sprite of a Sky Glider creature for a teen fantasy tower defense game, in the same style as the other creature sprites in src/assets/images/. A lean rift creature that glides on wide, stiff wings like a manta ray or a hang glider: storm-gray leathery wings stretched over thin bone struts, a narrow body, a long thin tail, two purple glowing eyes. Wings spread flat, seen from above and a little to the side, facing right. No feathers, no arms. Menacing, not cute. Hand-inked dark outline, rich painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_sky_glider_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [x] W6-L1-D. Hover Bot (creature sprite)

- **Where used:** the new ground creature (code id `hoverbot`, health 300, steady, drawn 1.2 times a normal creature). It hovers just above the road (it walks the road; towers that hit ground creatures hit it). Its shell halves every hit except zaps, beams of light and big blasts.
- **Must show:** a squat round machine the size of a barrel, dented steel plates with brass rivets, one purple glowing eye-lens on the front, three short stubby legs folded under it and a faint blue glow beneath (it floats a hand's width above the ground). A pale blue shimmer around it like a shell of force.
- **Different from:** the Obsidian Knight (a knight with a shield), the Rock Charger (a beast): this one is a machine with no face except the eye-lens.
- **Spec:** `src/assets/images/sprite_hover_bot_<number>.jpg`. 512 x 512, white background, under 120 KB, fills about 85% of the square.
- **Check it:** at 64 pixels you see a round steel robot with one purple eye and a blue glow under it; not cute (no smile, no big round cartoon eyes).
- **Art request:**

```
Make a game sprite of a Hover Bot creature for a teen fantasy tower defense game, in the same style as the other creature sprites in src/assets/images/. A squat round machine the size of a barrel: dented steel plates with brass rivets, one purple glowing eye-lens on the front, three short legs folded under it, and a faint blue glow beneath it because it floats a little above the ground. A pale blue shimmer around the whole body like a shell of force. Seen from the side and a little above, facing right. Menacing and heavy, not cute: no smile, no cartoon eyes. Hand-inked dark outline, rich painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_hover_bot_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### Effects drawn by code (written with the World prompt)

- Drones: two small drone shapes fly from the bay to each target and back (a dot with a short trail is enough), a blue zap spark on a hit.
- Hover Bot shell: a faint blue ring that flickers when a hit is halved (off in calm motion), the same idea as the Obsidian Knight's shimmer.
- Open sky: a "No tower can stand in open sky" message when a student taps it, and "No traps on a bridge" on a bridge (the Cinder Gate message).

---

## Level 2: Hangar Nine

Reading lesson: open syllables (ro-bot), flexing to a closed first part (cab-in), and y as a vowel (fly, happy). The map: the skyport's biggest hangar, a wide steel and plank floor with three open pits. Two roads come in through the west and east hangar doors, meet at the head of a runway, and one road runs down the runway and around two bends to the Rift Anchor, a radar post. Almost all of the map is floor a tower can stand on; no tower can stand in the three pits. New tower: Sonic Cannon. New creatures: Jet Trooper and Riot Mech. Brief: [docs/BRIEF-W6-L2.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W6-L2.md) (sections 1, 3, 4 and 12).

### [x] W6-L2-A. Map: Hangar Nine

- **Where used:** the battlefield of W6-L2. Claude traces the two roads, the open pits and the tower ground on it (stage 1b), so the road and pit shapes must follow the layout below and the sketch [docs/W6-L2-map-sketch.png](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W6-L2-map-sketch.png) (grey = floor, blue = open sky).
- **Layout (fractions of width and height, 0,0 is the top left):**
  - **The floor:** the whole picture is hangar floor, except the three pits.
  - **The hangar mouth (open sky):** from 0.39 to 0.61 wide, from the top edge down to 0.38 high.
  - **West launch shaft (open sky):** from 0.06 to 0.25 wide, from 0.23 to 0.58 high.
  - **East launch shaft (open sky):** from 0.75 to 0.94 wide, from 0.31 to 0.58 high.
  - **Rift A** in the west hangar door at (0.03, 0.14). **Rift B** in the east hangar door at (0.97, 0.22).
  - **Road A:** from rift A east to (0.32, 0.14), south to (0.32, 0.48), east to the join at (0.50, 0.48).
  - **Road B:** from rift B west to (0.68, 0.22), south to (0.68, 0.48), west to the join at (0.50, 0.48).
  - **The one road (the runway):** from the join straight south to (0.50, 0.74), east to (0.70, 0.74), south to (0.70, 0.90), west to the Anchor at (0.52, 0.90).
  - **The Rift Anchor** at (0.52, 0.90): a radar post, a short steel and brass tower with a slowly turning radar dish on top and one amber lamp.
- **Must show:** a hangar floor of steel deck plates and planks with crates, tool racks, fuel drums and rope coils near the walls and pit edges; painted runway marks along the straight road south of the join; clouds far below in the three pits. Keep the floor open for towers (no painted pads, no large objects in the middle of the floor, no parked airships).
- **Keep clear of:** road, rift or Anchor in the bottom-left corner (28% wide by 18% high; the Rift Locks bar sits there). That corner is plain floor in this layout.
- **Spec:** `src/assets/images/map_w6_l2_hangar_nine_<number>.jpg`. 1400 x 782 JPG, under 300 KB.
- **Check it:** two rifts in the two doors, both roads meeting at the head of the runway, one straight runway, two bends, the radar post at the end; three pits that clearly read as a drop; no road crosses a pit; no text.
- **Art request:**

```
Make a battle map painting for a level called Hangar Nine in a teen fantasy tower defense game. Same 2.5D top-down hand-inked illustrated style as the Saltglass Shore map (src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg) and the same sky city as the Skyport Docks map (src/assets/images/map_w6_l1_skyport_docks_*.jpg), but this is the inside floor of the skyport's biggest hangar, seen from above: a wide floor of worn steel deck plates and weathered wooden planks that fills the whole picture. Positions are fractions of the picture's width and height, from the top left. Three open pits in the floor with rough, broken edges, each showing soft layered clouds far below, clearly a drop: the hangar mouth from 0.39 to 0.61 of the width and from the top edge down to 0.38 of the height; a west launch shaft from 0.06 to 0.25 of the width and from 0.23 to 0.58 of the height; an east launch shaft from 0.75 to 0.94 of the width and from 0.31 to 0.58 of the height. Everything else is floor. A purple swirling rift in a hangar door on the west edge at (0.03, 0.14) and a second purple swirling rift in a hangar door on the east edge at (0.97, 0.22). The road is a plank walkway a little lighter than the floor, the same width as Saltglass Shore's road. Road A starts in the west rift, runs east to (0.32, 0.14), south to (0.32, 0.48), then east to (0.50, 0.48). Road B starts in the east rift, runs west to (0.68, 0.22), south to (0.68, 0.48), then west to (0.50, 0.48). From (0.50, 0.48) one road, the runway, runs straight south to (0.50, 0.74) with faded painted runway marks along it, then east to (0.70, 0.74), south to (0.70, 0.90), and west to (0.52, 0.90). No road crosses a pit. At (0.52, 0.90) stands a radar post: a short steel and brass tower with a radar dish on top and one amber lamp. On the floor: crates, tool racks, fuel drums and rope coils near the walls and the pit edges, with open floor everywhere else and no tower pads. Keep the bottom-left corner (28% of the width, 18% of the height) free of road, rift and tower. No text, no creatures, no towers, no airships.
Style lock: match the drawing quality of src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg, with a sky city hangar floor instead of a beach. A detailed hand-inked illustration with real texture everywhere: weathered wood planks with grain and nail heads, worn steel deck plates with rivets, iron frames, rope coils, crates and tool racks on the floor, and soft layered clouds far below in the open pits. Natural, slightly muted colors. Every pit edge is irregular (broken plank ends, jutting beams), never a neat geometric shape (no diamonds, circles, octagons or stickers). Thin dark ink lines, not thick bubbly outlines. No large flat areas of one color. Not cartoon, not cute, not a board game, no candy colors, no glossy toy look. No buildings except the ones named. The road shapes must still follow the positions given exactly.
Save as src/assets/images/map_w6_l2_hangar_nine_<number>.jpg, 1400 x 782 JPG, under 300 KB.
```

### [x] W6-L2-B. Sonic Cannon (tower sprite)

- **Where used:** the new road defender (code id `sonic`, cost 160). Tower bar, Loadout, Level Report, Intel and the map. It sits on the road like the Gravity Snare, and the World prompt draws rings of sound spreading from it.
- **Must show:** a low, wide device that could sit on a road: a round iron and brass base plate with one purple rift gem, and on it a wide brass horn like a big speaker cone pointing up and a little forward, with three thin rings of pale blue sound leaving the horn. Brass, steel and pale blue.
- **Different from:** the Gravity Snare (a dark ring with a purple pull), the Ember Cannon and Plasma Cannon (gun barrels), the Drone Bay (a launch deck): this one is a horn; it has no barrel and fires nothing solid.
- **Spec:** `src/assets/images/sprite_sonic_cannon_<number>.jpg`. 512 x 512, white `#FFFFFF` background, 30 to 90 KB (limit 120 KB). Seen from the front and a little above. Fills about 85% of the square.
- **Check it:** at 64 pixels you see a low brass horn with blue rings; not a gun; closed dark outline; pure white background.
- **Art request:**

```
Make a game sprite of a Sonic Cannon defender for a teen fantasy tower defense game, in the same style as the Harpoon Gun sprite (src/assets/images/sprite_harpoon_gun_1796921119202.jpg). A low, wide device that sits on a road: a round iron and brass base plate with one small purple gem, and on it a wide brass horn like a large speaker cone, pointing up and a little forward. Three thin rings of pale blue sound leave the mouth of the horn. Brass, steel and pale blue. No gun barrel, no coil, no drones. Seen from the front and a little above. Hand-inked dark outline, rich painterly color, serious fantasy style, not cute. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_sonic_cannon_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [x] W6-L2-C. Jet Trooper (creature sprite)

- **Where used:** the new flier (code id `jettrooper`, health 200, fast, metal coat). Called "the jet" in the battle orders.
- **Must show:** a lean robot soldier flying with a jet pack: dark steel plates with brass edges, a narrow helmet with one purple glowing visor slit, two short jet tubes on its back with small blue flames, body tilted forward in flight, facing right. Arms tucked in, no weapon held out.
- **Different from:** the Sky Glider (a flat gray glider creature), the Hover Bot (a round barrel machine near the ground), the Storm Hawk (a bird): this one is a robot shaped like a person, flying upright and tilted forward.
- **Spec:** `src/assets/images/sprite_jet_trooper_<number>.jpg`. 512 x 512, white background, under 120 KB, fills about 85% of the square. Drawn at normal creature size.
- **Check it:** at 64 pixels you see a steel robot with a jet pack and a purple visor; clearly not the Hover Bot; not cute, not a toy.
- **Art request:**

```
Make a game sprite of a Jet Trooper creature for a teen fantasy tower defense game, in the same style as the other creature sprites in src/assets/images/. A lean robot soldier flying with a jet pack: dark steel armor plates with brass edges, a narrow helmet with one purple glowing visor slit, two short jet tubes on its back with small blue flames. Its body is tilted forward in flight, arms tucked in, facing right, seen from the side and a little above. No held weapon. Menacing, not cute, not a toy. Hand-inked dark outline, rich painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_jet_trooper_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [x] W6-L2-D. Riot Mech (creature sprite)

- **Where used:** the new heavy ground creature (code id `riotmech`, health 520, slow, drawn 1.2 times a normal creature). Called "the tank" in the battle orders. It has a metal coat and a shell that halves every hit except zaps, beams of light and big blasts.
- **Must show:** a wide, heavy walking machine on two thick legs: thick dented steel plates with brass rivets, a low head sunk between the shoulders with one purple glowing eye-lens, and a tall curved steel shield plate fixed to its front like a riot shield. A pale blue shimmer around it like a shell of force.
- **Different from:** the Hover Bot (small, round, floats), the Obsidian Knight (a knight of black stone), the Ash Titan (a giant of rock and ash): this one is a wide steel machine behind a shield plate.
- **Spec:** `src/assets/images/sprite_riot_mech_<number>.jpg`. 512 x 512, white background, under 120 KB, fills about 85% of the square.
- **Check it:** at 64 pixels you see a wide steel walker behind a shield with one purple eye; heavier than the Hover Bot; not cute.
- **Art request:**

```
Make a game sprite of a Riot Mech creature for a teen fantasy tower defense game, in the same style as the other creature sprites in src/assets/images/. A wide, heavy walking machine on two thick legs: thick dented steel plates with brass rivets, a low head sunk between the shoulders with one purple glowing eye-lens, and a tall curved steel shield plate fixed to its front like a riot shield. A pale blue shimmer around the whole body like a shell of force. Seen from the side and a little above, facing right. Menacing and heavy, not cute: no smile, no cartoon eyes. Hand-inked dark outline, rich painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_riot_mech_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### Effects drawn by code (written with the World prompt)

Rings of pale blue sound that spread from the Sonic Cannon to the edge of its ring, a short slide back up the road when a creature is pushed (no slide with Reduced Motion), and the Riot Mech's shell flicker (the Hover Bot's).

## Level 3: Cloud Deck

Reading lesson: consonant-le (can-dle, ta-ble) and three consonants in the middle (hun-dred, mon-ster). The map: the open top deck of the skyport, a ring of deck around one big open well. Two roads come in from the west edge. One runs round the north and east sides of the well, the other round the west and south sides; they meet at the south-east corner and one road runs on to the Rift Anchor, a beacon. No tower can stand in the well, the broken north-east corner or the low south-west corner. New tower: Radar Tower. New creatures: Cloud Ray and Storm Mech. Brief: [docs/BRIEF-W6-L3.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W6-L3.md) (sections 1, 3, 4 and 12).

### [x] W6-L3-A. Map: Cloud Deck

- **Where used:** the battlefield of W6-L3. Claude traces the two roads, the open sky and the tower ground on it (stage 1b), so the road and sky shapes must follow the layout below and the sketch [docs/W6-L3-map-sketch.png](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W6-L3-map-sketch.png) (grey = deck, blue = open sky).
- **Layout (fractions of width and height, 0,0 is the top left):**
  - **The deck:** the whole picture is open-air deck under the sky, except the three open sky areas.
  - **The well (open sky):** from 0.34 to 0.60 wide, from 0.26 to 0.60 high, in the middle of the deck.
  - **The broken corner (open sky):** from 0.76 wide to the right edge, from the top edge down to 0.36 high.
  - **The low corner (open sky):** from the left edge to 0.34 wide, from 0.80 high to the bottom edge. The Rift Locks bar covers most of it.
  - **Rift A** on the west edge at (0.03, 0.17). **Rift B** on the west edge at (0.03, 0.40).
  - **Road A:** from rift A east to (0.24, 0.17), north to (0.24, 0.10), east to (0.67, 0.10), south to the join at (0.67, 0.69).
  - **Road B:** from rift B east to (0.27, 0.40), south to (0.27, 0.76), east to (0.52, 0.76), north to (0.52, 0.69), east to the join at (0.67, 0.69).
  - **The one road:** from the join east to (0.88, 0.69), south to (0.88, 0.90), west to the Anchor at (0.66, 0.90).
  - **The Rift Anchor** at (0.66, 0.90): a beacon, a short steel and brass mast with one large amber lamp on top.
- **Must show:** an open top deck of weathered planks and steel plates under a wide sky, with low rails, rope coils, crates and a few folded sail covers near the edges; thin drifting cloud wisps over parts of the deck (light enough that the road is always easy to see); clouds far below in the well and past the two corners. Keep the deck open for towers (no painted pads, no large objects in the middle of the deck, no parked airships).
- **Keep clear of:** road, rift or Anchor in the bottom-left corner (the Rift Locks bar sits there). That corner is open sky in this layout.
- **Spec:** `src/assets/images/map_w6_l3_cloud_deck_<number>.jpg`. 1400 x 782 JPG, under 300 KB.
- **Check it:** two rifts on the west edge, one road north and east of the well, one road west and south of it, the join at the south-east corner of the ring, the beacon at the end; a well that clearly reads as a drop; no road crosses open sky; no text.
- **Art request:**

```
Make a battle map painting for a level called Cloud Deck in a teen fantasy tower defense game. Same 2.5D top-down hand-inked illustrated style as the Saltglass Shore map (src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg) and the same sky city as the Skyport Docks map (src/assets/images/map_w6_l1_skyport_docks_1797555230096.jpg) and the Hangar Nine map (src/assets/images/map_w6_l2_hangar_nine_1797714623253.jpg), but this is the open top deck of the skyport, out in the air, seen from above: a wide deck of weathered wooden planks and worn steel plates that fills the picture. Positions are fractions of the picture's width and height, from the top left. Three areas of open sky with rough, broken edges, each showing soft layered clouds far below, clearly a drop: a big well in the middle of the deck from 0.34 to 0.60 of the width and from 0.26 to 0.60 of the height; the broken north-east corner from 0.76 of the width to the right edge and from the top edge down to 0.36 of the height; the low south-west corner from the left edge to 0.34 of the width and from 0.80 of the height to the bottom edge. Everything else is deck. Two purple swirling rifts on the west edge, one at (0.03, 0.17) and one at (0.03, 0.40). The road is a plank walkway a little lighter than the deck, the same width as Saltglass Shore's road. Road A starts in the upper rift, runs east to (0.24, 0.17), north to (0.24, 0.10), east to (0.67, 0.10), then south to (0.67, 0.69). Road B starts in the lower rift, runs east to (0.27, 0.40), south to (0.27, 0.76), east to (0.52, 0.76), north to (0.52, 0.69), then east to (0.67, 0.69), where it meets road A. From (0.67, 0.69) one road runs east to (0.88, 0.69), south to (0.88, 0.90), and west to (0.66, 0.90). No road crosses open sky. At (0.66, 0.90) stands a beacon: a short steel and brass mast with one large amber lamp on top. A few thin, pale wisps of cloud drift over the deck, light enough that the road and the deck stay easy to see. Low rails, rope coils, crates and folded sail covers sit near the edges only. Keep the deck open: no painted pads, no large objects in the middle of the deck, no parked airships, no text.
Style lock: match the drawing quality of src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg, with a sky city deck instead of a beach. A detailed hand-inked illustration with real texture everywhere: weathered wood planks with grain and nail heads, worn steel deck plates with rivets, iron rails, rope coils and crates, and soft layered clouds far below in the open sky. Natural, slightly muted colors. Every open sky edge is irregular (broken plank ends, jutting beams), never a neat geometric shape (no diamonds, circles, octagons or stickers). Thin dark ink lines, not thick bubbly outlines. No large flat areas of one color. Not cartoon, not cute, not a board game, no candy colors, no glossy toy look. No buildings except the beacon. The road shapes must still follow the positions given exactly.
Save as src/assets/images/map_w6_l3_cloud_deck_<number>.jpg, 1400 x 782 JPG, under 300 KB.
```

### [x] W6-L3-B. Radar Tower (tower sprite)

- **Where used:** the new tower (code id `radar`, cost 120). Tower bar, Loadout, Level Report, Intel and the map. It stands beside the road; every tower can aim at a hidden Cloud Ray inside its ring, and it fires a small bolt of its own.
- **Must show:** a slim steel and brass mast on a round base with one purple rift gem, a wide open-frame radar dish on top tilted to one side, and one thin pale green arc of signal leaving the dish. Brass, steel and pale green.
- **Different from:** the Sentinel Lens (a glass lens on a stand, src/assets/images/sprite_sentinel_lens_1796656766483.jpg), the Sonic Cannon (a low brass horn with blue rings), the radar post painted on the Hangar Nine map (short and squat, with an amber lamp): this one is tall and slim with an open-frame dish and a green signal.
- **Spec:** `src/assets/images/sprite_radar_tower_<number>.jpg`. 512 x 512, white `#FFFFFF` background, 30 to 90 KB (limit 120 KB). Seen from the front and a little above. Fills about 85% of the square.
- **Check it:** at 64 pixels you see a mast with a tilted dish and a green arc; not a lens, not a horn; closed dark outline; pure white background.
- **Art request:**

```
Make a game sprite of a Radar Tower defender for a teen fantasy tower defense game, in the same style as the Harpoon Gun sprite (src/assets/images/sprite_harpoon_gun_1796921119202.jpg). A slim steel and brass mast on a round iron base with one small purple gem. On top sits a wide radar dish made of an open brass frame, tilted to one side. One thin arc of pale green signal leaves the dish. Brass, steel and pale green. No glass lens, no horn, no gun barrel. Seen from the front and a little above. Hand-inked dark outline, rich painterly color, serious fantasy style, not cute. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_radar_tower_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [x] W6-L3-C. Cloud Ray (creature sprite)

- **Where used:** the new hidden flier (code id `cloudray`, health 240, quick). Called "the ray" in the battle orders. Towers cannot aim at it until a Radar Tower or a Sentinel Lens sees it; the game draws it faint until then.
- **Must show:** a flat flying machine shaped like a manta ray: wide curved wings of pale steel with brass ribs, a long thin tail, one purple glowing eye-lens on the front, and soft wisps of white cloud trailing from the wing tips. Facing right, seen from the side and a little above.
- **Different from:** the Sky Glider (a narrow gray glider, src/assets/images/sprite_sky_glider_1797556244181.jpg), the Jet Trooper (a robot shaped like a person), the Storm Hawk (a bird): this one is a wide, flat ray with a long tail and cloud wisps.
- **Spec:** `src/assets/images/sprite_cloud_ray_<number>.jpg`. 512 x 512, white background, under 120 KB, fills about 85% of the square. Drawn at normal creature size. Keep the outline dark and closed so the white background can be cut away even though the body is pale.
- **Check it:** at 64 pixels you see a wide flat ray with a tail and a purple eye; clearly not the Sky Glider; not cute, not a toy.
- **Art request:**

```
Make a game sprite of a Cloud Ray creature for a teen fantasy tower defense game, in the same style as the other creature sprites in src/assets/images/. A flat flying machine shaped like a manta ray: wide curved wings of pale steel with brass ribs, a long thin tail, and one purple glowing eye-lens on the front. Soft wisps of white cloud trail from the wing tips. Facing right, seen from the side and a little above. Menacing, not cute, not a toy. Hand-inked dark outline, rich painterly color. The outline is dark and closed all the way around, so the pale body stands out from the background. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text. Save as src/assets/images/sprite_cloud_ray_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [x] W6-L3-D. Storm Mech (creature sprite)

- **Where used:** the new heavy ground creature (code id `stormmech`, health 480, drawn 1.2 times a normal creature). Called "the storm brute" in the battle orders. It has a metal coat, and a zap does nothing to it.
- **Must show:** a tall walking machine on two legs with dark blue-gray steel plates and copper coils on its shoulders, a short copper rod rising from each shoulder with a small white-blue spark held between them, a narrow head with one purple glowing eye-lens, and heavy fists. No shield plate.
- **Different from:** the Riot Mech (wide, behind a tall riot shield with a pale blue shell, src/assets/images/sprite_riot_mech_1797714983074.jpg), the Hover Bot (small, round, floats): this one is tall, dark blue-gray, with copper rods and a spark, and no shield.
- **Spec:** `src/assets/images/sprite_storm_mech_<number>.jpg`. 512 x 512, white background, under 120 KB, fills about 85% of the square.
- **Check it:** at 64 pixels you see a tall dark machine with copper rods and a spark; clearly not the Riot Mech; not cute, not a toy.
- **Art request:**

```
Make a game sprite of a Storm Mech creature for a teen fantasy tower defense game, in the same style as the other creature sprites in src/assets/images/. A tall, heavy walking machine on two legs: dark blue-gray steel plates, copper coils on its shoulders, a short copper rod rising from each shoulder with one small white-blue spark held between the two rods, a narrow head with one purple glowing eye-lens, and heavy fists. No shield, no shell of light. Seen from the side and a little above, facing right. Menacing, not cute, not a toy. Hand-inked dark outline, rich painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_storm_mech_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### Effects drawn by code (written with the World prompt)

The Radar Tower's ring shown faintly while it is selected or being placed, a slow sweep line inside it (still with Reduced Motion), the Cloud Ray drawn faint until a Radar Tower or a Sentinel Lens sees it (the same look the Pirate Wraith and the Smoke Phantom use), and a small spark that fades when a zap hits the Storm Mech and does nothing.

---

## Level 4: Storm Gantry

Reading lesson: long words (fan-tas-tic, hel-i-cop-ter) and two vowels that split (li-on, ra-di-o). The map: a steel gantry frame high in a storm sky. Two rifts open at the top. Each road comes down one side of the frame, both walk the cross beam in the middle (in opposite directions), then each comes down the far leg and they join at the foot. One road runs on round a last loop to the Rift Anchor, a storm rod. No tower can stand in the two open top corners or the low south-west corner. New tower: Missile Silo. New creatures: Airship and Gun Drone. Brief: [docs/BRIEF-W6-L4.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W6-L4.md) (sections 1, 3, 4 and 11).

**Order for W6-L4 (map first):** the map (W6-L4-A) comes first, in its own short sitting, and is synced so Claude can trace it (stage 1b). The three sprites (W6-L4-B to D) can be banked any time before the World sitting.

### [x] W6-L4-A. Map: Storm Gantry (banked Dec 20, Studio 8e2a4af)

- **Where used:** the battlefield of W6-L4. Claude traces the two roads, the open sky and the tower ground on it (stage 1b), so the road and sky shapes must follow the layout below and the sketch [docs/W6-L4-map-sketch.png](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W6-L4-map-sketch.png) (grey = gantry floor, blue = open sky).
- **Layout (fractions of width and height, 0,0 is the top left):**
  - **The gantry floor:** the whole picture is steel and plank floor, except the three open sky areas.
  - **The north-west corner (open sky):** from the left edge to 0.24 wide, from the top edge down to 0.26 high.
  - **The north-east corner (open sky):** from 0.76 wide to the right edge, from the top edge down to 0.26 high.
  - **The low corner (open sky):** from the left edge to 0.30 wide, from 0.80 high to the bottom edge. The Rift Locks bar covers most of it.
  - **Rift A** on the top edge at (0.36, 0.03). **Rift B** on the top edge at (0.64, 0.03).
  - **Road A:** from rift A south to (0.36, 0.36), east along the cross beam to (0.64, 0.36), south to (0.64, 0.66), west to the join at (0.50, 0.66).
  - **Road B:** from rift B south to (0.64, 0.36), west along the same cross beam to (0.36, 0.36), south to (0.36, 0.66), east to the join at (0.50, 0.66).
  - So the roads draw a box: two lines down from the top, one cross beam, two legs, and a bottom line with the join in its middle.
  - **The one road:** from the join south to (0.50, 0.78), east to (0.82, 0.78), south to (0.82, 0.91), west to the Anchor at (0.60, 0.91).
  - **The Rift Anchor** at (0.60, 0.91): a storm rod, a tall copper rod on a steel base with a glass globe near the top.
- **Must show:** a wide floor of worn steel plates and weathered planks high in a dark storm sky, with heavy steel frame beams, bolts, chains, cable drums and a few crates near the edges; storm clouds far below past the three corners. Keep the floor open for towers (no painted pads, no large objects in the middle of the floor, no crane arm lying across the floor, no parked airships).
- **Keep clear of:** road, rift or Anchor in the bottom-left corner (the Rift Locks bar sits there). That corner is open sky in this layout.
- **Spec:** `src/assets/images/map_w6_l4_storm_gantry_<number>.jpg`. 1400 x 782 JPG, under 300 KB.
- **Check it:** two rifts on the top edge; the roads make a box with one cross beam; the join in the middle of the bottom line of the box; one road from there round a loop to the storm rod; three open sky corners that clearly read as a drop; no road crosses open sky; no lightning bolt painted across the floor; no text.
- **Art request:**

```
Make a battle map painting for a level called Storm Gantry in a teen fantasy tower defense game. Same 2.5D top-down hand-inked illustrated style as the Saltglass Shore map (src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg) and the same sky city as the Cloud Deck map (src/assets/images/map_w6_l3_cloud_deck_1797725024372.jpg), but this is the top of a great steel gantry frame high in a dark storm sky, seen from above: a wide floor of worn steel plates and weathered wooden planks that fills the picture. Positions are fractions of the picture's width and height, from the top left. Three areas of open sky with rough, broken edges, each showing dark layered storm clouds far below, clearly a drop: the north-west corner from the left edge to 0.24 of the width and from the top edge down to 0.26 of the height; the north-east corner from 0.76 of the width to the right edge and from the top edge down to 0.26 of the height; the low south-west corner from the left edge to 0.30 of the width and from 0.80 of the height to the bottom edge. Everything else is floor. Two purple swirling rifts on the top edge, one at (0.36, 0.03) and one at (0.64, 0.03). The road is a plank walkway a little lighter than the floor, the same width as Saltglass Shore's road. Road A starts in the left rift, runs south to (0.36, 0.36), east to (0.64, 0.36), south to (0.64, 0.66), then west to (0.50, 0.66). Road B starts in the right rift, runs south to (0.64, 0.36), west to (0.36, 0.36), south to (0.36, 0.66), then east to (0.50, 0.66), where it meets road A. So the two roads together draw a box: a line down from each rift, one cross beam from (0.36, 0.36) to (0.64, 0.36) that both roads use, a leg down each side, and a bottom line from (0.36, 0.66) to (0.64, 0.66). From the middle of the bottom line at (0.50, 0.66) one road runs south to (0.50, 0.78), east to (0.82, 0.78), south to (0.82, 0.91), and west to (0.60, 0.91). No road crosses open sky. At (0.60, 0.91) stands a storm rod: a tall copper rod on a steel base with a glass globe near the top that glows soft amber. Heavy steel frame beams, bolts, chains, cable drums and crates sit near the edges only. Keep the floor open: no painted pads, no large objects in the middle of the floor, no crane arm across the floor, no parked airships, no lightning bolt, no text.
Style lock: match the drawing quality of src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg, with a sky city gantry instead of a beach. A detailed hand-inked illustration with real texture everywhere: worn steel plates with rivets and rust streaks, weathered wood planks with grain and nail heads, iron rails, chains and crates, and dark layered storm clouds far below in the open sky. Natural, slightly muted colors, a little darker and cooler than Cloud Deck, but the road and the floor stay easy to tell apart. Every open sky edge is irregular (broken plank ends, jutting beams), never a neat geometric shape (no diamonds, circles, octagons or stickers). Thin dark ink lines, not thick bubbly outlines. No large flat areas of one color. Not cartoon, not cute, not a board game, no candy colors, no glossy toy look. No buildings except the storm rod. The road shapes must still follow the positions given exactly.
Save as src/assets/images/map_w6_l4_storm_gantry_<number>.jpg, 1400 x 782 JPG, under 300 KB.
```

### [x] W6-L4-B. Missile Silo (tower sprite) (banked Dec 20, Studio 8e2a4af)

- **Where used:** the new tower (code id `missile`, cost 200). Tower bar, Loadout, Level Report, Intel and the map. It can stand anywhere on the floor and hit a target anywhere on the map, slowly, with a blast.
- **Must show:** a low, wide round steel silo on the usual barrel base with iron bands and one purple rift gem, its two hatch doors open at the top, and the red-tipped nose of one large missile rising out of it. Dark steel, brass and one red tip.
- **Different from:** the Rocket Launcher (a rack of several small rockets on a swivel, src/assets/images/sprite_rocket_launcher_1797364207663.jpg), the Plasma Cannon (a long barrel with a glow), the Drone Bay (an open hatch with two small drones): this one is low and round with one big missile pointing straight up.
- **Spec:** `src/assets/images/sprite_missile_silo_<number>.jpg`. 512 x 512, white `#FFFFFF` background, 30 to 90 KB (limit 120 KB). Seen from the front and a little above. Fills about 85% of the square.
- **Check it:** at 64 pixels you see a round silo with one missile nose pointing up; not a rack of rockets, not a barrel; closed dark outline; pure white background.
- **Art request:**

```
Make a game sprite of a Missile Silo defender for a teen fantasy tower defense game, in the same style as the Harpoon Gun sprite (src/assets/images/sprite_harpoon_gun_1796921119202.jpg). A low, wide round silo of dark riveted steel on a barrel base with iron bands and one small purple gem. Two heavy hatch doors stand open at the top, and the nose of one large missile with a red tip rises straight up out of the silo. Brass trim, dark steel and one red tip. Only one missile, no rack of small rockets, no long gun barrel, no drones. Seen from the front and a little above. Hand-inked dark outline, rich painterly color, serious fantasy style, not cute. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_missile_silo_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [x] W6-L4-C. Airship (creature sprite) (banked Dec 20, Studio 8e2a4af)

- **Where used:** the new huge flier (code id `airship`, health 1300, slow, drawn 1.2 times a normal creature). Called "the airship" in the battle orders. It has a metal coat, and when it is shot down three Jet Troopers drop out of it.
- **Must show:** a heavy armored airship: a long gas bag covered in dark steel plates with brass ribs, a gondola slung under it with three round hatches in a row, one propeller at the back, and one purple glowing porthole at the front. Facing right, seen from the side and a little above.
- **Different from:** the Cloud Ray (flat and wide like a manta, src/assets/images/sprite_cloud_ray_1797726443490.jpg), the Sky Glider (a narrow gray glider), the Jet Trooper (a robot shaped like a person): this one is a long, fat, plated balloon ship with a gondola.
- **Spec:** `src/assets/images/sprite_airship_<number>.jpg`. 512 x 512, white background, under 120 KB, fills about 90% of the square (it is long).
- **Check it:** at 64 pixels you see a long plated balloon with a gondola under it; three hatches can be counted at full size; clearly not a ray or a glider; not cute, not a toy, not a party balloon.
- **Art request:**

```
Make a game sprite of an Airship creature for a teen fantasy tower defense game, in the same style as the other creature sprites in src/assets/images/. A heavy armored war airship: a long, fat gas bag covered in dark steel plates with brass ribs and rivets, a steel gondola slung under it with three round hatches in a row along its side, one propeller at the back, and one purple glowing porthole at the front. Facing right, seen from the side and a little above. Menacing, not cute, not a toy, not a party balloon. Hand-inked dark outline, rich painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_airship_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [x] W6-L4-D. Gun Drone (creature sprite) (banked Dec 20, Studio 8e2a4af; named Hornet Drone from Dec 20)

- **Where used:** the new small fast flier (code id `gundrone`, health 220). Called "the hornet" in the battle orders. It jams the nearest tower beside the road for a moment.
- **Must show:** a small flying machine shaped like a hornet: a narrow body in bands of dark steel and amber, two pairs of thin blurred wings, a short stinger barrel at the front with one small white-blue spark on its tip, and one purple glowing eye-lens. Facing right, seen from the side and a little above.
- **Different from:** the Drone Bay's own drones (square, four rotors, blue sparks: those belong to the player, so this one must not look like them), the Sky Glider, the Jet Trooper: this one is narrow, banded dark steel and amber, with insect wings and a stinger.
- **Spec:** `src/assets/images/sprite_gun_drone_<number>.jpg`. 512 x 512, white background, under 120 KB, fills about 85% of the square. Drawn at normal creature size.
- **Check it:** at 64 pixels you see a banded hornet shape with wings and a stinger; clearly not one of the Drone Bay's square drones; not cute, not a toy, not a real insect.
- **Art request:**

```
Make a game sprite of a Gun Drone creature for a teen fantasy tower defense game, in the same style as the other creature sprites in src/assets/images/. A small flying machine shaped like a hornet: a narrow body in bands of dark steel and amber, two pairs of thin wings shown slightly blurred, a short stinger barrel at the front with one small white-blue spark on its tip, and one purple glowing eye-lens. A machine, with rivets and plates, not a real insect. No square body, no four rotors. Facing right, seen from the side and a little above. Menacing, not cute, not a toy. Hand-inked dark outline, rich painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_gun_drone_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### Effects drawn by code (written with the World prompt)

The missile: it rises from the silo, arcs across the map with a thin smoke trail and ends in one round burst ring (no flash; with Reduced Motion the burst ring alone shows). The jam: a short spark line from the Gun Drone to the tower, then the tower is drawn dimmed with a small crossed-bolt badge and the word "Jam" above it until it works again, so color is never the only signal. The Airship: when it is shot down it sinks a little and three Jet Troopers step out where it was.

## Level 5: Overlord Spire (World 6 boss)

Reading lesson: the boss review of every way to split a word (bas-ket, ro-bot, can-dle, fan-tas-tic). The map: the Skyport Overlord's spire stands at the top middle of a floating sky fortress. The rift opens at the spire's gate, and one road comes down four terraces as switchbacks (west, east, west, east) to the Rift Anchor, a signal beacon, at the foot. Open sky on both flanks and on both sides of the spire. New tower: Orbital Laser. New creatures: Escort Gunship and the boss, the Skyport Overlord. Brief: [docs/BRIEF-W6-L5.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W6-L5.md) (sections 1, 3, 4 and 11).

**Order for W6-L5 (map first):** the map (W6-L5-A) comes first, in its own short sitting, and is synced so Claude can trace it (stage 1b). The three sprites (W6-L5-B to D) can be banked in the same sync or any time before the World sitting.

### [x] W6-L5-A. Map: Overlord Spire (banked Dec 22, Studio d98aaf4)

- **Where used:** the battlefield of W6-L5. Claude traces the road, the open sky and the tower ground on it (stage 1b), so the road and sky shapes must follow the layout below and the sketch [docs/W6-L5-map-sketch.png](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W6-L5-map-sketch.png) (grey = fortress floor, blue = open sky, dark = the spire).
- **Layout (fractions of width and height, 0,0 is the top left):**
  - **The spire:** the base of a tall dark tower at the top middle, from 0.42 to 0.58 wide and from the top edge down to 0.08. Seen from above, so only its wide base and lower walls show, with a great gate facing south. No tower can stand on it.
  - **The rift** in the gate at (0.50, 0.10).
  - **Open sky, west:** from the left edge to 0.42 wide and from the top edge down to 0.14, and the west flank from the left edge to 0.12 wide, from 0.14 down to 0.80.
  - **Open sky, east:** from 0.58 wide to the right edge and from the top edge down to 0.14, and the east flank from 0.88 wide to the right edge, from 0.14 down to 0.80.
  - **The fortress floor:** everything else, including the whole bottom band from 0.80 down (the Rift Locks bar sits in its left part).
  - **The road:** from the rift south to (0.50, 0.20), west to (0.30, 0.20), south to (0.30, 0.36), east to (0.70, 0.36), south to (0.70, 0.52), west to (0.30, 0.52), south to (0.30, 0.68), east to (0.50, 0.68), south to the Anchor at (0.50, 0.78). Four terraces, each one step lower than the one above.
  - **The Rift Anchor** at (0.50, 0.78): a signal beacon, a steel mast with a glass lamp that glows amber.
- **Must show:** a floating sky fortress of dark steel and pale stone in a clear high sky, with the four terraces as low steps of the floor, short railings at the terrace edges, vents, cable runs and a few crates near the flanks. Keep the floor open for towers (no painted pads, no large objects between the terraces).
- **Keep clear of:** road, rift or Anchor in the bottom-left corner (the Rift Locks bar sits there).
- **Spec:** `src/assets/images/map_w6_l5_overlord_spire_<number>.jpg`. 1400 x 782 JPG, under 300 KB.
- **Check it:** the spire's base at the top middle with the rift in its gate; one road that zigzags down four terraces to the beacon; open sky on both sides of the spire and down both flanks, clearly a drop; no road crosses open sky; no text.
- **Art request:**

```
Make a battle map painting for a level called Overlord Spire in a teen fantasy tower defense game. Same 2.5D top-down hand-inked illustrated style as the Saltglass Shore map (src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg) and the same sky city as the Cloud Deck map (src/assets/images/map_w6_l3_cloud_deck_1797725024372.jpg) and the Storm Gantry map (src/assets/images/map_w6_l4_storm_gantry_1797795462228.jpg), but this is a floating sky fortress of dark steel and pale stone, seen from above, high in a clear sky. Positions are fractions of the picture's width and height, from the top left. At the top middle, from 0.42 to 0.58 of the width and from the top edge down to 0.08 of the height, stands the wide base of a tall dark spire with a great gate facing south. A purple swirling rift fills the gate at (0.50, 0.10). Open sky with rough, broken edges, showing layered clouds far below, clearly a drop: on the west from the left edge to 0.42 of the width and from the top edge down to 0.14 of the height, and down the west flank from the left edge to 0.12 of the width, from 0.14 down to 0.80 of the height; on the east the same, mirrored (from 0.58 of the width to the right edge at the top, and from 0.88 of the width to the right edge down the flank). Everything else is fortress floor, including the whole bottom band below 0.80. The road is a stone walkway a little lighter than the floor, the same width as Saltglass Shore's road. It starts in the rift, runs south to (0.50, 0.20), west to (0.30, 0.20), south to (0.30, 0.36), east to (0.70, 0.36), south to (0.70, 0.52), west to (0.30, 0.52), south to (0.30, 0.68), east to (0.50, 0.68), and south to (0.50, 0.78). So it zigzags down four terraces, each one a low step below the one above, with short steel railings along the terrace edges. No road crosses open sky. At (0.50, 0.78) stands a signal beacon: a steel mast with a glass lamp that glows soft amber. Vents, cable runs and a few crates sit near the flanks only. Keep the floor open: no painted pads, no large objects between the terraces, no parked ships, no text.
Style lock: match the drawing quality of src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg, with a sky fortress instead of a beach. A detailed hand-inked illustration with real texture everywhere: worn steel plates with rivets, pale stone blocks with cracks, iron railings and cable runs, and layered clouds far below in the open sky. Natural, slightly muted colors, cooler and a little brighter than Storm Gantry, but the road and the floor stay easy to tell apart. Every open sky edge is irregular (broken stone, jutting beams), never a neat geometric shape. Thin dark ink lines, not thick bubbly outlines. No large flat areas of one color. Not cartoon, not cute, not a board game, no candy colors, no glossy toy look. No buildings except the spire's base and the beacon. The road shapes must still follow the positions given exactly.
Save as src/assets/images/map_w6_l5_overlord_spire_<number>.jpg, 1400 x 782 JPG, under 300 KB.
```

### [x] W6-L5-B. Orbital Laser (tower sprite) (banked Dec 22, Studio d98aaf4)

- **Where used:** the new tower (code id `orbital`, cost 230). Tower bar, Loadout, Level Report, Intel and the map. A beam comes down from the sky onto one target anywhere on the map and grows stronger the longer it stays on it.
- **Must show:** a ground dish that aims at the sky: a round steel dish on the usual barrel base with iron bands and one purple rift gem, its face turned straight up, a thin white-blue beam of light rising from its center into the air, and a small ring of three focusing lenses held above the dish on thin arms.
- **Different from:** the Radar Tower (a dish that scans sideways, no beam), the Prism (a crystal that splits light), the Missile Silo (a low silo with a missile): this one is a dish facing up with a thin beam going straight up.
- **Spec:** `src/assets/images/sprite_orbital_laser_<number>.jpg`. 512 x 512, white `#FFFFFF` background, 30 to 90 KB (limit 120 KB). Seen from the front and a little above. Fills about 85% of the square.
- **Check it:** at 64 pixels you see an upturned dish with a thin beam going up; not a radar dish turned sideways; closed dark outline; pure white background.
- **Art request:**

```
Make a game sprite of an Orbital Laser defender for a teen fantasy tower defense game, in the same style as the Harpoon Gun sprite (src/assets/images/sprite_harpoon_gun_1796921119202.jpg). A round steel dish on a barrel base with iron bands and one small purple gem. The dish faces straight up at the sky. Three small glass focusing lenses are held in a ring above the dish on thin brass arms, and a thin white-blue beam of light rises from the center of the dish straight up and out of the top of the picture. Brass trim and dark steel. No sideways radar dish, no crystal, no missile. Seen from the front and a little above. Hand-inked dark outline, rich painterly color, serious fantasy style, not cute. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_orbital_laser_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [x] W6-L5-C. Escort Gunship (creature sprite) (banked Dec 22, Studio d98aaf4)

- **Where used:** the new flier (code id `gunship`, health 600, metal coat). Called "the escort" in the battle orders. It flies with the Overlord, and the Overlord sends more when it is hurt.
- **Must show:** a compact armored flying ship: a wedge-shaped steel hull with brass trim, two short swept wings each with a round turbine, one purple glowing cockpit window at the front, and a small banner fin at the back in the Overlord's dark purple. Facing right, seen from the side and a little above.
- **Different from:** the Airship (a long plated balloon), the Jet Trooper (a robot shaped like a person), the Hornet Drone (a small banded insect shape), the Sky Glider (a narrow gray glider): this one is a short, heavy wedge with two turbines.
- **Spec:** `src/assets/images/sprite_escort_gunship_<number>.jpg`. 512 x 512, white background, under 120 KB, fills about 85% of the square.
- **Check it:** at 64 pixels you see a heavy wedge ship with two turbines; not a balloon, not a person, not an insect; not cute, not a toy.
- **Art request:**

```
Make a game sprite of an Escort Gunship creature for a teen fantasy tower defense game, in the same style as the Airship sprite (src/assets/images/sprite_airship_1797795752833.jpg). A compact armored flying war ship: a wedge-shaped hull of dark riveted steel with brass trim, two short swept wings each holding one round turbine, one purple glowing cockpit window at the front, and a small fin at the back painted dark purple. No balloon, no person shape, no insect wings. Facing right, seen from the side and a little above. Menacing, not cute, not a toy. Hand-inked dark outline, rich painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_escort_gunship_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [x] W6-L5-D. The Skyport Overlord (boss sprite) (banked Dec 22, Studio d98aaf4)

- **Where used:** the World 6 boss (code id `overlord`, drawn 1.6 times a normal creature). Called "the overlord" in the battle orders. It walks the road with a metal coat and a shell (shield) that only beams of light and zaps pass.
- **Must show:** a towering war robot that rules the sky fortress: a heavy steel body with brass trim, a high crowned head with one wide purple visor, a glowing blue-white shield ring around its chest, wide shoulder plates, and a long dark purple cape of armored plates. It walks. As impressive as the Ashfall Titan and the Leviathan.
- **Different from:** the Riot Mech (a squat tank robot), the Storm Mech (a broad robot with storm coils): this one is tall, crowned and caped, clearly a ruler.
- **Spec:** `src/assets/images/sprite_skyport_overlord_<number>.jpg`. 512 x 512, white background, under 120 KB, fills about 90% of the square. Facing right, seen from the front and a little above.
- **Check it:** at 64 pixels you see a tall crowned robot with a cape and a glowing ring on its chest; not cute, not a toy.
- **Art request:**

```
Make a game sprite of the Skyport Overlord, the boss of a sky world in a teen fantasy tower defense game, in the same style as the Ashfall Titan sprite (src/assets/images/sprite_ash_titan_1797526822645.jpg). A towering war robot that rules a floating sky fortress: a heavy body of dark riveted steel with brass trim, a high crowned head with one wide glowing purple visor, broad shoulder plates, a glowing blue-white shield ring floating around its chest, and a long cape of dark purple armored plates. It is walking, facing right, seen from the front and a little above. Tall, crowned and commanding, clearly a ruler, not a squat tank. Menacing, not cute, not a toy. Hand-inked dark outline, rich painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_skyport_overlord_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### Effects drawn by code (written with the World prompt)

The Orbital beam: a thin white-blue line comes down from the top of the screen onto its target and grows a little wider and brighter each second it stays on the same target (no flash; with Reduced Motion the line keeps one width and a small number shows the charge). The Overlord's shell: a soft blue ring around it; a hit that the shell halves shows a small ring flicker, a beam or a zap passes through it. Escort Call: when the Overlord is hurt to two thirds and to one third, two Escort Gunships fly out of its back. The boss victory video (as for the other bosses): Mr. Scott makes it when convenient; no flashes.
