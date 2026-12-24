# World 7 Art List (the art bank)

Written December 22, 2026 (Claude, Opus), with the W7-L1 brief ([docs/BRIEF-W7-L1.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W7-L1.md)). Checked against Studio cfc7afe (`src/assets/images/`). Level 1 (Vault Gate), Level 2 (Rune Hall) and Level 3 (Gilded Crypt) are here. Later World 7 levels are added at their own brief.

The how-to and the banking rules are the same as Worlds 5 and 6. The short version is below.

## How to use this list (Mr. Scott)

1. Open AI Studio. Paste the **Banking rules** below once at the start of the sitting.
2. Paste one piece's **Art request**. Check the result against **Check it**. Shrink it to a thumbnail: if you cannot tell what it is at about 64 pixels high, ask for a redo and say what to fix.
3. Make sure the file is saved under `src/assets/images/` with the name pattern shown. AI Studio adds its own number; that is fine.
4. Sync after the sitting. All four W7-L1 pieces together are under 0.7 MB and 4 files.
5. Tick the box here (or tell Claude which are done). Banked art changes nothing for students until the World prompts wire it in.

**Order for W7-L1 (map first):** the map (W7-L1-A) comes first, in its own short sitting, and is synced so Claude can trace it (stage 1b). The three sprites (W7-L1-B to D) can be banked any time before the World sitting.

## Banking rules (paste this once at the start of each art sitting)

```
Art bank task. Do only this: make the picture I ask for and save it into src/assets/images/ with the file name pattern I give.
Do NOT change any code. Do not touch any .ts or .tsx file, sprites.ts, level1.ts, App.tsx, BattleHUD.tsx, intel.ts or the Balance Lab. Do not add the picture to any level, defender list, creature list, loadout or wave. Do not replace, rename or delete any existing image. Do not make cutscene images.
Keep every picture under the size I give. Compress it. Save as JPG.
When you finish a piece, tell me the file name, the pixel size and the file size in KB.
Add one line to docs/SESSION-LOG.md: "Art bank: added <file names> (not wired in)." Run npm run build to confirm it still builds. Then remind me to sync.
```

## The World 7 look (The Sunken Vault)

An ancient vault, half under water, deep below the ground. Huge stone halls lit by torches and by a faint teal glow from the flooded floors. It must look like nothing before it: no sky, no clouds, no lava, no beach.

- **Map:** the same 2.5D top-down hand-inked style as every world. Floors of big worn stone slabs, cracked and uneven, with moss in the joints, fallen blocks, broken pillars, old chains and iron torch stands. Sunken floors are flooded: dark teal water with broken slabs and pillar stumps showing just under the surface. It must read at once as "water, nothing to stand on". The road is a path of paler, smoother stone worn by many feet, the same width as World 6's roads. The rift is the usual purple swirl (purple against grey stone and teal water is the World 7 contrast).
- **Creatures:** the vault's own guards and vermin, woken by the rift: dark outline, stone grey, old bronze and bone colors, one purple rift glow in the eyes or in cracks, as in every world.
- **Towers:** the usual barrel base with iron bands and one purple rift gem, with a main part on top in its own color. World 7 towers look like old vault machines: bronze, glass and clockwork.
- **Effects are drawn by code** (written with the World prompt).

## World 7 style lock for maps

Claude writes this block into every World 7 map request, so there is nothing to paste:

```
Style lock: match the drawing quality of src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg, with an ancient flooded stone vault instead of a beach. A detailed hand-inked illustration with real texture everywhere: big worn stone slabs with cracks and chipped edges, moss in the joints, fallen blocks, broken pillars, old chains, iron torch stands with small warm flames, and dark teal water in the sunken parts with broken slabs just under the surface. Natural, slightly muted colors: greys, old bronze, moss green, teal. Every edge of the water and of the stone floor is irregular (broken slabs, rubble), never a neat geometric shape (no diamonds, circles, octagons or stickers). Thin dark ink lines, not thick bubbly outlines. No large flat areas of one color. Not cartoon, not cute, not a board game, no candy colors, no glossy toy look. No sky. No buildings except the ones named. The road shapes must still follow the positions given exactly.
```

When Claude writes a map layout, it names shapes by what they are (a stone floor, a flooded court, a gate) and never as a geometric figure.

---

## Level 1: Vault Gate

Reading lesson: the endings -s, -es, -ed and -ing. The map: the great hall in front of the vault's gate. One rift glows inside the gate in the north wall. The road leaves the gate, forks around a flooded court, joins again, and bends twice to the Rift Anchor. No tower can stand on the flooded floor. New tower: Chrono Tower. New creatures: Vault Guardian and Tomb Swarm. Brief: [docs/BRIEF-W7-L1.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W7-L1.md) (sections 1, 3, 4 and 11).

### [x] W7-L1-A. Map: Vault Gate (banked Dec 22, Studio 8f84675)

- **Where used:** the battlefield of W7-L1. Claude traces the roads, the flooded floor and the tower ground on it (stage 1b), so the road and water shapes must follow the layout below and the sketch [docs/W7-L1-map-sketch.png](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W7-L1-map-sketch.png) (grey = stone floor, dark teal = flooded floor, dark grey = the gate wall).
- **Layout (fractions of width and height, 0,0 is the top left):**
  - **The gate wall:** a thick wall of huge stone blocks along the top edge, from the top down to 0.09 high, seen from above. In its middle, from 0.42 to 0.58 wide, **the vault gate**: a tall open doorway with a heavy bronze frame and two carved pillars. **The rift** glows purple inside the doorway at (0.50, 0.07).
  - **The road** leaves the gate and runs straight south to **the fork** at (0.50, 0.26).
  - **West road:** from the fork west to (0.22, 0.26), south to (0.22, 0.60), east to (0.50, 0.60).
  - **East road:** from the fork east to (0.78, 0.26), south to (0.78, 0.60), west to (0.50, 0.60).
  - **The join** at (0.50, 0.60). From there one road runs south to (0.50, 0.72), east to (0.76, 0.72), south to (0.76, 0.86), and west to the Anchor at (0.50, 0.86).
  - **The flooded court:** inside the ring the two roads make, from 0.27 to 0.73 wide and from 0.35 to 0.51 high. Dark teal water with broken slabs and pillar stumps under the surface. A strip of dry stone floor, about 0.05 wide, stays between the water and the road on every side.
  - **A second pool** fills the bottom-left corner, from the left edge to 0.34 wide and from 0.80 high to the bottom edge.
  - **Stone floor** everywhere else: open, dry, for towers.
  - **The Rift Anchor** at (0.50, 0.86): the explorers' camp beacon, a short bronze post with a glass lamp that glows amber, on a round stone base, with two supply crates beside it.
- **Must show:** worn stone slabs, moss, a few fallen blocks and broken pillars near the walls and edges, iron torch stands by the gate, water in the court and the corner. Keep the stone floor open for towers (no painted pads, no large rubble in the middle of a floor, and none close to the road).
- **Keep clear of:** road, rift or Anchor in the bottom-left corner (34% wide by 20% high; the Rift Locks bar sits there). That corner is water in this layout.
- **Spec:** `src/assets/images/map_w7_l1_vault_gate_<number>.jpg`. 1400 x 782 JPG, under 300 KB.
- **Check it:** one gate with the purple glow inside it; the road forks and joins again around the water; two bends to the lamp at the end; the water clearly reads as water; no sky; no text.
- **Art request:**

```
Make a battle map painting for a level called Vault Gate in a teen fantasy tower defense game. Same 2.5D top-down hand-inked illustrated style as the Saltglass Shore map (src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg), but the place is the great stone hall of an ancient vault deep under the ground, partly flooded. Positions are fractions of the picture's width and height, from the top left. Along the top edge, from the top down to 0.09 of the height, a thick wall of huge stone blocks seen from above. In the middle of that wall, from 0.42 to 0.58 of the width, the vault gate: a tall open doorway with a heavy bronze frame and two carved pillars, and a purple swirling rift glowing inside the doorway at (0.50, 0.07). The floor of the hall is big worn stone slabs. The road is a path of paler, smoother stone, the same width as Saltglass Shore's road. It leaves the gate and runs straight south to (0.50, 0.26), where it forks. The west road runs west to (0.22, 0.26), south to (0.22, 0.60), and east to (0.50, 0.60). The east road runs east to (0.78, 0.26), south to (0.78, 0.60), and west to (0.50, 0.60). The two roads join at (0.50, 0.60). From there one road runs south to (0.50, 0.72), east to (0.76, 0.72), south to (0.76, 0.86), and west to (0.50, 0.86), where it ends at a short bronze beacon post with a glass lamp that glows amber, on a round stone base, with two supply crates beside it. Inside the ring that the two roads make, from 0.27 to 0.73 of the width and from 0.35 to 0.51 of the height, the floor has sunk and is flooded: dark teal water with broken slabs and pillar stumps just under the surface, with rough broken edges, and a strip of dry stone floor between the water and the road on every side. A second pool of the same dark teal water fills the bottom-left corner, from the left edge to 0.34 of the width and from 0.80 of the height to the bottom edge. No road, rift or beacon in that corner. Everywhere else is open, dry stone floor: keep it clear, with only a few fallen blocks and broken pillars near the walls and the picture's edges, and iron torch stands with small flames beside the gate. No sky, no text, no labels, no grid, no towers, no creatures.
Style lock: match the drawing quality of src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg, with an ancient flooded stone vault instead of a beach. A detailed hand-inked illustration with real texture everywhere: big worn stone slabs with cracks and chipped edges, moss in the joints, fallen blocks, broken pillars, old chains, iron torch stands with small warm flames, and dark teal water in the sunken parts with broken slabs just under the surface. Natural, slightly muted colors: greys, old bronze, moss green, teal. Every edge of the water and of the stone floor is irregular (broken slabs, rubble), never a neat geometric shape (no diamonds, circles, octagons or stickers). Thin dark ink lines, not thick bubbly outlines. No large flat areas of one color. Not cartoon, not cute, not a board game, no candy colors, no glossy toy look. No sky. No buildings except the ones named. The road shapes must still follow the positions given exactly.
Save as src/assets/images/map_w7_l1_vault_gate_<number>.jpg, 1400 x 782 JPG, under 300 KB.
```

### [x] W7-L1-B. Chrono Tower (tower sprite) (banked Dec 22, Studio 8f84675)

- **Where used:** the new tower (code id `chrono`, cost 150). Tower bar, Loadout, Level Report, Intel and the map. The World prompt draws its ring and a slow clock hand around it.
- **Must show:** the usual barrel base with iron bands and one purple rift gem; on top, an old bronze clockwork machine: a large round clock face with no numbers (plain tick marks and two hands), open gears at its sides, and a glass hourglass set on top with pale teal sand. Bronze, glass and teal.
- **Different from:** the Radar Tower (a dish), the Cryo and Frost towers (ice and crystals), the Sentinel Lens (one glass lens): this one is a clock with gears and an hourglass.
- **Spec:** `src/assets/images/sprite_chrono_tower_<number>.jpg`. 512 x 512, white `#FFFFFF` background, 30 to 90 KB (limit 120 KB). Front view. Fills about 85% of the square.
- **Check it:** at 64 pixels you see a tower with a round clock face; no numbers or letters on the face; closed dark outline; pure white background.
- **Art request:**

```
Make a game sprite of a Chrono Tower defender for a teen fantasy tower defense game, in the same style as the Harpoon Gun sprite (src/assets/images/sprite_harpoon_gun_1796921119202.jpg). A wooden barrel base with iron bands and one small purple gem. On top, an old bronze clockwork machine: a large round clock face with plain tick marks and two hands, no numbers and no letters, open bronze gears at its sides, and a glass hourglass on top with pale teal glowing sand. Bronze, glass and teal. No gun barrel, no dish, no ice. Front view. Hand-inked dark outline, rich painterly color, serious fantasy style, not cute. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_chrono_tower_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [x] W7-L1-C. Vault Guardian (creature sprite) (banked Dec 22, Studio 8f84675)

- **Where used:** the new heavy ground creature (code id `vaultguardian`, health 620, slow, drawn 1.2 times a normal creature). Called "the stone giant" on the cards. Arrows and Rail shots bounce off it.
- **Must show:** a giant statue that has come alive: a broad, heavy body of grey carved stone blocks, thick arms and legs, a square head like a carved helmet with two purple glowing eye slits, purple light in the cracks at its joints, patches of moss, and a wide bronze collar. Walking, facing right, seen from the side and a little above.
- **Different from:** the Obsidian Knight (black glass, a shield), the Stone Golem defender (rounder, friendly side, sits on the road), the Riot Mech (a machine): this one is pale grey carved stone, an old statue, with no weapon and no shield.
- **Spec:** `src/assets/images/sprite_vault_guardian_<number>.jpg`. 512 x 512, white background, under 120 KB, fills about 85% of the square.
- **Check it:** at 64 pixels you see a heavy grey stone giant with purple eyes; clearly stone, clearly not a machine; not cute.
- **Art request:**

```
Make a game sprite of a Vault Guardian creature for a teen fantasy tower defense game, in the same style as the other creature sprites in src/assets/images/. A giant ancient statue that has come alive: a broad, heavy body made of pale grey carved stone blocks, thick arms and legs, a square head shaped like a carved helmet with two purple glowing eye slits, purple light shining from the cracks at its joints, patches of moss on its shoulders, and a wide old bronze collar. No weapon, no shield. Walking, seen from the side and a little above, facing right. Menacing and heavy, not cute: no smile, no cartoon eyes. Hand-inked dark outline, rich painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_vault_guardian_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [x] W7-L1-D. Tomb Swarm (creature sprite) (banked Dec 22, Studio 8f84675)

- **Where used:** the new small fast ground creature (code id `tombswarm`, health 80, comes in packs of 15 to 29). Called "the swarm" on the cards. The sprite is one bug; the game draws many.
- **Must show:** one beetle the size of a hand, like a scarab: a hard shell of dark bronze and black with a thin teal sheen, six sharp legs, short jagged jaws, two small purple glowing eyes and one purple glowing line down the middle of its shell. Running, facing right, seen from above and a little to the side.
- **Different from:** the Hornet Drone (a flying machine), the Ember Hound (a dog): this one is a low, flat beetle on the ground, with no wings showing.
- **Spec:** `src/assets/images/sprite_tomb_swarm_<number>.jpg`. 512 x 512, white background, under 120 KB, fills about 85% of the square. Drawn small in the game, so the shape must be simple and bold.
- **Check it:** at 48 pixels you still see a dark beetle with a purple line; not a spider (six legs), not cute.
- **Art request:**

```
Make a game sprite of one Tomb Swarm beetle for a teen fantasy tower defense game, in the same style as the other creature sprites in src/assets/images/. One beetle like a scarab: a hard shell of dark bronze and black with a thin teal sheen, six sharp legs, short jagged jaws, two small purple glowing eyes and one purple glowing line down the middle of its shell. Wings closed and not showing. Running, seen from above and a little to the side, facing right. A simple, bold shape that still reads when drawn very small. Menacing, not cute. Hand-inked dark outline, rich painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_tomb_swarm_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### Effects drawn by code (written with the World prompt)

- Chrono ring: a faint ring at the tower's reach and one slow clock hand that turns inside it; creatures in the ring get a pale tint. Time Lock: frozen creatures hold still with a stronger pale tint. Decay Field: small rust-colored flecks on creatures in the ring. No flash. Calm motion: a plain ring, no turning hand.
- Vault Guardian: a small grey spark and the hit bouncing away when an arrow or a Rail shot does nothing (the Obsidian Knight's shimmer idea).
- Flooded floor: the message "No tower can stand on the sunken floor" when a student taps it.

---

## Level 2: Rune Hall

Added December 22, 2026 (Claude, Opus), with the W7-L2 brief ([docs/BRIEF-W7-L2.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W7-L2.md), sections 1, 3, 4 and 11). Reading lesson: the endings -er, -est, -ly, -ful, -less, -ness and -ment. The map: a long hall of carved rune pillars. Two doors (two rifts), one in the west wall and one in the north wall. The two roads cross once in the hall, go their own ways, join, and run one last road to the Rift Anchor. No tower can stand on a rune stone or on the fallen floor. New tower: Arc Lance. New creatures: Rune Golem and Glyph Wisp.

**Order for W7-L2 (map first):** the map (W7-L2-A) comes first, in its own short sitting, and is synced so Claude can trace it (stage 1b). The three sprites (W7-L2-B to D) can be banked any time before the World sitting. All four pieces together are under 0.7 MB and 4 files.

### [x] W7-L2-A. Map: Rune Hall (banked Dec 22, Studio 0c465c4)

- **Where used:** the battlefield of W7-L2. Claude traces the roads, the pillars and the tower ground on it (stage 1b), so the road shapes must follow the layout below and the sketch [docs/W7-L2-map-sketch.png](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W7-L2-map-sketch.png) (grey = stone floor, dark grey = the north wall, bronze squares = rune pillars, dark teal = the fallen floor).
- **Layout (fractions of width and height, 0,0 is the top left):**
  - **The north wall:** a thick wall of huge stone blocks along the top edge, from the top down to 0.08 high, seen from above. In it, from 0.35 to 0.49 wide, **the north door**: an open doorway with a bronze frame. A rift glows purple inside it at (0.42, 0.07).
  - **The west door:** an open doorway in the left edge of the picture at 0.34 high, with a bronze frame. A rift glows purple inside it at (0.03, 0.34).
  - **West road:** from the west door east to (0.20, 0.34), north to (0.20, 0.26), east to (0.58, 0.26), south to (0.58, 0.44), east to (0.74, 0.44), south to (0.74, 0.60), west to (0.58, 0.60).
  - **North road:** from the north door straight south to (0.42, 0.42), west to (0.26, 0.42), south to (0.26, 0.60), east to (0.58, 0.60).
  - **The crossing** at (0.42, 0.26): the north road runs straight across the west road. A plain crossing of two paths, no bridge.
  - **The join** at (0.58, 0.60). From there one road runs south to (0.58, 0.74), east to (0.78, 0.74), south to (0.78, 0.88), and west to the Anchor at (0.60, 0.88).
  - **Seven rune pillars**, each a square stone pillar seen from above, about 0.045 wide and 0.08 high, with one carved rune that glows faint teal on its top. Centers at (0.34, 0.51), (0.66, 0.52), (0.10, 0.17), (0.70, 0.16), (0.90, 0.30), (0.90, 0.64) and (0.12, 0.58). No pillar touches a road.
  - **The fallen floor** fills the bottom-left corner, from the left edge to 0.34 wide and from 0.80 high to the bottom edge: the slabs have dropped away and dark teal water shows below.
  - **Stone floor** everywhere else: open, dry, for towers.
  - **The Rift Anchor** at (0.60, 0.88): the explorers' camp beacon, a short bronze post with a glass lamp that glows amber, on a round stone base, with two supply crates beside it.
- **Must show:** worn stone slabs with runes carved in a few of them (flat, part of the floor), moss, iron torch stands by the two doors, the seven pillars, the water in the corner. Keep the stone floor open for towers (no painted pads, no rubble in the middle of a floor, and none close to a road).
- **Keep clear of:** road, rift or Anchor in the bottom-left corner (34% wide by 20% high; the Rift Locks bar sits there). That corner is the fallen floor in this layout.
- **Spec:** `src/assets/images/map_w7_l2_rune_hall_<number>.jpg`. 1400 x 782 JPG, under 300 KB.
- **Check it:** two doors with a purple glow, one on the left edge and one in the top wall; the two roads cross once; they join and bend twice to the lamp at the end; seven pillars, none on a road; no sky; no text and no readable letters (runes are simple marks).
- **Art request:**

```
Make a battle map painting for a level called Rune Hall in a teen fantasy tower defense game. Same 2.5D top-down hand-inked illustrated style as the Vault Gate map (the file in src/assets/images/ whose name starts with map_w7_l1_vault_gate), and the same place: a great stone hall of an ancient vault deep under the ground. Positions are fractions of the picture's width and height, from the top left. Along the top edge, from the top down to 0.08 of the height, a thick wall of huge stone blocks seen from above. In that wall, from 0.35 to 0.49 of the width, the north door: an open doorway with a heavy bronze frame, and a purple swirling rift glowing inside it at (0.42, 0.07). In the left edge of the picture, at 0.34 of the height, the west door: a second open doorway with a bronze frame, and a purple swirling rift glowing inside it at (0.03, 0.34). The floor of the hall is big worn stone slabs. The roads are paths of paler, smoother stone, the same width as the Vault Gate road. The west road runs from the west door east to (0.20, 0.34), north to (0.20, 0.26), east to (0.58, 0.26), south to (0.58, 0.44), east to (0.74, 0.44), south to (0.74, 0.60), and west to (0.58, 0.60). The north road runs from the north door straight south to (0.42, 0.42), west to (0.26, 0.42), south to (0.26, 0.60), and east to (0.58, 0.60). The north road crosses straight over the west road at (0.42, 0.26): a plain flat crossing of two paths, no bridge. The two roads join at (0.58, 0.60). From there one road runs south to (0.58, 0.74), east to (0.78, 0.74), south to (0.78, 0.88), and west to (0.60, 0.88), where it ends at the explorers' camp beacon: a short bronze post with a glass lamp that glows amber, on a round stone base, with two supply crates beside it. Seven rune pillars stand in the hall: each is a square stone pillar seen from above, about 0.045 of the width wide and 0.08 of the height high, with one simple carved rune glowing faint teal on its top. Their centers are at (0.34, 0.51), (0.66, 0.52), (0.10, 0.17), (0.70, 0.16), (0.90, 0.30), (0.90, 0.64) and (0.12, 0.58). No pillar touches a road. The bottom-left corner, from the left edge to 0.34 of the width and from 0.80 of the height to the bottom edge, is a fallen floor: the slabs have dropped away and dark teal water with broken slabs shows below. No road goes into that corner. Everywhere else is open, dry stone floor with moss in the joints and a few flat runes carved in the slabs. Iron torch stands with small warm flames by the two doors. Keep the floor open: no painted pads, no rubble in the middle of a floor and none close to a road. No text, no readable letters, no numbers.
Style lock: match the drawing quality of src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg, with an ancient flooded stone vault instead of a beach. A detailed hand-inked illustration with real texture everywhere: big worn stone slabs with cracks and chipped edges, moss in the joints, fallen blocks, broken pillars, old chains, iron torch stands with small warm flames, and dark teal water in the sunken parts with broken slabs just under the surface. Natural, slightly muted colors: greys, old bronze, moss green, teal. Every edge of the water and of the stone floor is irregular (broken slabs, rubble), never a neat geometric shape (no diamonds, circles, octagons or stickers). Thin dark ink lines, not thick bubbly outlines. No large flat areas of one color. Not cartoon, not cute, not a board game, no candy colors, no glossy toy look. No sky. No buildings except the ones named. The road shapes must still follow the positions given exactly.
Save as src/assets/images/map_w7_l2_rune_hall_<number>.jpg, 1400 x 782 JPG, under 300 KB.
```

### [x] W7-L2-B. Arc Lance (tower sprite)

- **Where used:** the new tower (code id `arclance`, cost 190). Tower bar, Loadout, Level Report, Intel and the map. The World prompt draws its bolt.
- **Must show:** the usual barrel base with iron bands and one purple rift gem; on top, one long bronze lance that points up and to the right, like a spear on a swivel mount, with three glass rings round its shaft and a forked tip with a small blue-white spark between the two points. Bronze, glass and blue-white.
- **Different from:** the Tesla Spire (a coil with a ball on top, no point), the Rail Turret (a thick gun barrel), the Harpoon Gun (a barbed hook and rope): this one is a thin, long lance with a forked sparking tip.
- **Spec:** `src/assets/images/sprite_arc_lance_<number>.jpg`. 512 x 512, white `#FFFFFF` background, 30 to 90 KB (limit 120 KB). Front view. Fills about 85% of the square.
- **Check it:** at 64 pixels you see a tower with one long thin lance and a spark at its tip; closed dark outline; pure white background.
- **Art request:**

```
Make a game sprite of an Arc Lance defender for a teen fantasy tower defense game, in the same style as the Harpoon Gun sprite (src/assets/images/sprite_harpoon_gun_1796921119202.jpg). A wooden barrel base with iron bands and one small purple gem. On top, a swivel mount that holds one long, thin bronze lance pointing up and to the right, with three glass rings round its shaft and a forked tip with a small blue-white electric spark between the two points. Bronze, glass and blue-white. No thick gun barrel, no coil, no ball on top, no hook, no rope. Front view. Hand-inked dark outline, rich painterly color, serious fantasy style, not cute. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_arc_lance_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [x] W7-L2-C. Rune Golem (creature sprite)

- **Where used:** the new heavy ground creature (code id `runegolem`, health 700, slow, drawn 1.2 times a normal creature). Called "the rune golem" on the cards. The game draws its rune shield around it.
- **Must show:** a heavy golem built of dark slate-blue stone slabs held by bronze bands, round shoulders, short legs, long arms, no neck. Teal glowing runes are carved all over its chest, arms and back (simple marks, no real letters). Two small purple glowing eyes. Walking, facing right, seen from the side and a little above.
- **Different from:** the Vault Guardian (pale grey statue with a helmet head and a bronze collar, purple cracks): this one is darker and blue, rounder, and covered in teal runes. Different from the Stone Golem defender (friendly side, sits on the road).
- **Spec:** `src/assets/images/sprite_rune_golem_<number>.jpg`. 512 x 512, white background, under 120 KB, fills about 85% of the square.
- **Check it:** at 64 pixels you see a dark blue stone golem with teal glowing marks; you can tell it apart from the pale Vault Guardian at a glance; not cute.
- **Art request:**

```
Make a game sprite of a Rune Golem creature for a teen fantasy tower defense game, in the same style as the other creature sprites in src/assets/images/. A heavy golem built of dark slate-blue stone slabs held together by old bronze bands: round shoulders, no neck, long thick arms, short legs. Teal glowing runes are carved all over its chest, arms and back; the runes are simple marks, not real letters. Two small purple glowing eyes. No weapon. Walking, seen from the side and a little above, facing right. Menacing and heavy, not cute: no smile, no cartoon eyes. It must look clearly different from a pale grey stone statue: darker, bluer, rounder, covered in teal runes. Hand-inked dark outline, rich painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_rune_golem_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [x] W7-L2-D. Glyph Wisp (creature sprite)

- **Where used:** the new small, very fast, hidden ground creature (code id `glyphwisp`, health 140). Called "the wisp" on the cards. Drawn faint until it is inside the ring of a Sentinel Lens or a Radar Tower.
- **Must show:** a small floating flame of pale teal light with a darker core, a short trailing tail, and one simple purple rune mark glowing in its middle like an eye. No face, no arms. Moving right, the tail streaming left.
- **Different from:** the Rift Wisp of World 1 (purple) and the Ice Wisp (white and blue ice): this one is pale teal with a purple rune in its core.
- **Spec:** `src/assets/images/sprite_glyph_wisp_<number>.jpg`. 512 x 512, white background, under 120 KB, fills about 80% of the square. Drawn small in the game, so the shape must be simple and bold. The outline must stay dark and closed even though the body is light.
- **Check it:** at 48 pixels you still see a teal flame shape with a purple mark; it does not vanish against white; not cute, no smiling face.
- **Art request:**

```
Make a game sprite of one Glyph Wisp creature for a teen fantasy tower defense game, in the same style as the other creature sprites in src/assets/images/. A small floating flame of pale teal light with a darker teal core and a short tail that streams to the left, as if it is rushing to the right. In its middle, one simple purple glowing rune mark, like a single eye; the rune is a simple mark, not a real letter. No face, no mouth, no arms, no legs. A simple, bold shape that still reads when drawn very small. Eerie, not cute. Hand-inked dark outline that stays dark and closed all the way round, rich painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text. Save as src/assets/images/sprite_glyph_wisp_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### Effects drawn by code (written with the World prompt)

- Arc Lance: a thin blue-white bolt from the lance tip to its target, drawn for a moment, with a small spark where it lands. Arc Spear: the bolt carries on in a straight line through the creatures behind. No screen flash. Calm motion: a plain line, no flicker.
- Rune shield: a faint teal ring of runes round the Rune Golem while the shield is up. A zap breaks it: the ring fades out and stays gone for 4 seconds, then fades back in. A hit on a whole shield shows a small teal glint. No flash, no blink.
- Glyph Wisp: faint (about one third visible) while hidden; plain inside a Lens or Radar ring; plain on Easy.
- Rune pillars and the fallen floor: the messages "No tower can stand on a rune stone" and "No tower can stand on the sunken floor" when a student taps them.

## Level 3: Gilded Crypt

Added December 23, 2026 (Claude, Opus), with the W7-L3 brief ([docs/BRIEF-W7-L3.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W7-L3.md), sections 1, 3, 4 and 11). Reading lesson: the prefixes un-, re-, pre-, dis- and mis-. The map: a crypt trimmed with old gold. Three doors (three rifts): west, north and east. The west and north roads join first; the east road joins them late; one last road runs to the Rift Anchor. No tower can stand on a gold statue or on the sunken floor. New tower: Gamma Ray. New creatures: Gilded Beetle and Crystal Spider.

**Order for W7-L3 (map first):** the map (W7-L3-A) comes first, in its own short sitting, and is synced so Claude can trace it (stage 1b). The three sprites (W7-L3-B to D) can be banked any time before the World sitting. All four pieces together are under 0.7 MB and 4 files.

### [x] W7-L3-A. Map: Gilded Crypt

- **Where used:** the battlefield of W7-L3. Claude traces the roads, the statues and the tower ground on it (stage 1b), so the road shapes must follow the layout below and the sketch [docs/W7-L3-map-sketch.png](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W7-L3-map-sketch.png) (grey = stone floor, dark grey = the north wall, gold squares = gold statues, dark teal = the sunken floor).
- **Layout (fractions of width and height, 0,0 is the top left):**
  - **The north wall** along the top edge, from the top down to 0.08 high. In it, from 0.41 to 0.55 wide, **the north door**, with a rift at (0.48, 0.07).
  - **The west door** in the left edge at 0.30 high, rift at (0.03, 0.30). **The east door** in the right edge at 0.30 high, rift at (0.97, 0.30).
  - **West road:** from the west door east to (0.16, 0.30), north to (0.16, 0.16), east to (0.32, 0.16), south to (0.32, 0.44), west to (0.20, 0.44), south to (0.20, 0.60), east to (0.44, 0.60).
  - **North road:** from the north door south to (0.48, 0.32), east to (0.60, 0.32), south to (0.60, 0.46), west to (0.44, 0.46), south to (0.44, 0.60).
  - **The first join** at (0.44, 0.60). One road goes on south to (0.44, 0.74) and east to (0.64, 0.74).
  - **East road:** from the east door west to (0.84, 0.30), north to (0.84, 0.16), west to (0.70, 0.16), south to (0.70, 0.46), east to (0.80, 0.46), south to (0.80, 0.60), west to (0.64, 0.60), south to (0.64, 0.74).
  - **The second join** at (0.64, 0.74). One last road runs east to (0.84, 0.74), south to (0.84, 0.88), and west to the Anchor at (0.62, 0.88).
  - **No road crosses another.** (Rune Hall had the crossing; this map has two joins.)
  - **Five gold statues**, each on a square stone base about 0.045 wide and 0.08 high. Centers at (0.26, 0.30), (0.54, 0.62), (0.08, 0.50), (0.92, 0.52) and (0.76, 0.30). No statue touches a road.
  - **The sunken floor** fills the bottom-left corner, from the left edge to 0.34 wide and from 0.80 high to the bottom edge.
  - **Stone floor** everywhere else: open, dry, for towers.
  - **The Rift Anchor** at (0.62, 0.88): the explorers' camp beacon, as on Rune Hall.
- **Must show:** worn stone slabs with thin lines of old gold in some joints, moss, iron torch stands by the three doors, the five gold statues, the water in the corner. Keep the stone floor open for towers (no painted pads, no heaps of treasure, no rubble in the middle of a floor, and none close to a road).
- **Keep clear of:** road, rift or Anchor in the bottom-left corner (34% wide by 20% high; the Rift Locks bar sits there). That corner is the sunken floor in this layout.
- **Spec:** `src/assets/images/map_w7_l3_gilded_crypt_<number>.jpg`. 1400 x 782 JPG, under 300 KB.
- **Check it:** three doors with a purple glow (left edge, top wall, right edge); the west and north roads join in the middle; the east road joins lower down; the last road bends twice to the lamp; no road crosses another; five gold statues, none on a road; no sky; no text and no readable letters. Nothing grim: no bones, no skulls, no coffins.
- **Art request:**

```
Make a battle map painting for a level called Gilded Crypt in a teen fantasy tower defense game. Same 2.5D top-down hand-inked illustrated style as the Rune Hall map (the file in src/assets/images/ whose name starts with map_w7_l2_rune_hall), and the same place: an ancient vault deep under the ground. This room is a treasure crypt trimmed with old, worn gold. Positions are fractions of the picture's width and height, from the top left. Along the top edge, from the top down to 0.08 of the height, a thick wall of huge stone blocks seen from above, with a band of worn gold leaf along it. In that wall, from 0.41 to 0.55 of the width, the north door: an open doorway with a heavy gold frame, and a purple swirling rift glowing inside it at (0.48, 0.07). In the left edge of the picture, at 0.30 of the height, the west door: an open doorway with a gold frame, and a purple swirling rift glowing inside it at (0.03, 0.30). In the right edge of the picture, at 0.30 of the height, the east door: a third open doorway with a gold frame, and a purple swirling rift glowing inside it at (0.97, 0.30). The floor is big worn stone slabs with thin lines of old gold set into some of the joints. The roads are paths of paler, smoother stone, the same width as the Rune Hall roads. The west road runs from the west door east to (0.16, 0.30), north to (0.16, 0.16), east to (0.32, 0.16), south to (0.32, 0.44), west to (0.20, 0.44), south to (0.20, 0.60), and east to (0.44, 0.60). The north road runs from the north door south to (0.48, 0.32), east to (0.60, 0.32), south to (0.60, 0.46), west to (0.44, 0.46), and south to (0.44, 0.60), where it joins the west road. From that join one road runs south to (0.44, 0.74) and east to (0.64, 0.74). The east road runs from the east door west to (0.84, 0.30), north to (0.84, 0.16), west to (0.70, 0.16), south to (0.70, 0.46), east to (0.80, 0.46), south to (0.80, 0.60), west to (0.64, 0.60), and south to (0.64, 0.74), where it joins the other road. From that second join one last road runs east to (0.84, 0.74), south to (0.84, 0.88), and west to (0.62, 0.88), where it ends at the explorers' camp beacon: a short bronze post with a glass lamp that glows amber, on a round stone base, with two supply crates beside it. No road crosses another road. Five gold statues stand in the crypt: each is a tall statue of a robed vault keeper, covered in worn gold leaf, on a square stone base about 0.045 of the width wide and 0.08 of the height high, seen from above and a little to the front. Their centers are at (0.26, 0.30), (0.54, 0.62), (0.08, 0.50), (0.92, 0.52) and (0.76, 0.30). No statue touches a road. The bottom-left corner, from the left edge to 0.34 of the width and from 0.80 of the height to the bottom edge, is a sunken floor: the slabs have dropped away and dark teal water with broken slabs and a few gold coins shows below. No road goes into that corner. Everywhere else is open, dry stone floor with moss in the joints. Iron torch stands with small warm flames by the three doors. Keep the floor open: no painted pads, no heaps of treasure, no rubble in the middle of a floor and none close to a road. No text, no readable letters, no numbers. Nothing grim: no bones, no skulls, no coffins.
Style lock: match the drawing quality of src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg, with an ancient flooded stone vault instead of a beach. A detailed hand-inked illustration with real texture everywhere: big worn stone slabs with cracks and chipped edges, moss in the joints, fallen blocks, broken pillars, old chains, iron torch stands with small warm flames, and dark teal water in the sunken parts with broken slabs just under the surface. Natural, slightly muted colors: greys, old bronze, moss green, teal. Every edge of the water and of the stone floor is irregular (broken slabs, rubble), never a neat geometric shape (no diamonds, circles, octagons or stickers). Thin dark ink lines, not thick bubbly outlines. No large flat areas of one color. Not cartoon, not cute, not a board game, no candy colors, no glossy toy look. No sky. No buildings except the ones named. The road shapes must still follow the positions given exactly.
Save as src/assets/images/map_w7_l3_gilded_crypt_<number>.jpg, 1400 x 782 JPG, under 300 KB.
```

### [x] W7-L3-B. Gamma Ray (tower sprite)

- **Where used:** the new tower (code id `gammaray`, cost 180). Tower bar, Loadout, Level Report, Intel and the map. The World prompt draws its ray and the glow it leaves on a creature.
- **Must show:** the usual barrel base with iron bands and one purple rift gem; on top, a short, wide bronze dish like a lamp reflector on a swivel mount, pointing up and to the right, with a thick glass rod in its center that glows soft yellow-green. Bronze, glass and yellow-green.
- **Different from:** the Arc Lance (a long thin lance with a blue-white spark), the Laser Turret and the Prism Tower (clear glass, white or rainbow light), the Radar Tower (a dish with no glowing rod): this one is a wide dish with one yellow-green glowing rod.
- **Spec:** `src/assets/images/sprite_gamma_ray_<number>.jpg`. 512 x 512, white `#FFFFFF` background, 30 to 90 KB (limit 120 KB). Front view. Fills about 85% of the square.
- **Check it:** at 64 pixels you see a tower with a dish and a yellow-green glow; closed dark outline; pure white background. No warning signs, no symbols, no letters.
- **Art request:**

```
Make a game sprite of a Gamma Ray defender for a teen fantasy tower defense game, in the same style as the Arc Lance sprite (the file in src/assets/images/ whose name starts with sprite_arc_lance). A wooden barrel base with iron bands and one small purple gem. On top, a swivel mount that holds a short, wide bronze dish like an old lamp reflector, pointing up and to the right. In the center of the dish, a thick glass rod that glows soft yellow-green. Bronze, glass and yellow-green. No long lance, no spark, no coil, no rainbow, no warning signs, no symbols, no letters. Front view. Hand-inked dark outline, rich painterly color, serious fantasy style, not cute. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_gamma_ray_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [x] W7-L3-C. Gilded Beetle (creature sprite)

- **Where used:** the new heavy ground creature (code id `gildedbeetle`, health 560, slow, drawn 1.2 times a normal creature). Called "the gold beetle" on the cards.
- **Must show:** a big scarab beetle with a thick, domed shell of dull worn gold, dented and scratched, with dark seams between the plates. Six short dark legs, two short horns. Purple rift glow in the two small eyes and in one crack of the shell. Walking, facing right, seen from the side and a little above.
- **Different from:** the Granite Shellback (grey stone shell), the Rune Golem (blue stone, upright), the Tomb Swarm (many tiny dark beetles): this one is one large beetle, and gold.
- **Spec:** `src/assets/images/sprite_gilded_beetle_<number>.jpg`. 512 x 512, white background, under 120 KB, fills about 85% of the square.
- **Check it:** at 64 pixels you see one big gold beetle; you can tell it apart from the small dark swarm beetles at a glance; not cute, not shiny like a toy.
- **Art request:**

```
Make a game sprite of a Gilded Beetle creature for a teen fantasy tower defense game, in the same style as the other creature sprites in src/assets/images/. One big scarab beetle with a thick, domed shell of dull, worn gold, dented and scratched, with dark seams between the shell plates. Six short dark legs and two short horns. Purple glow in its two small eyes and in one crack of the shell. Walking, seen from the side and a little above, facing right. Heavy and menacing, not cute: no smile, no cartoon eyes, not shiny like a toy. Hand-inked dark outline, rich painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_gilded_beetle_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [x] W7-L3-D. Crystal Spider (creature sprite)

- **Where used:** the new fast ground creature (code id `crystalspider`, health 260). Called "the glass spider" on the cards. When it is beaten, three Tomb Swarm creatures appear in its place (their sprite is already banked).
- **Must show:** a spider whose body and eight legs are made of clear, pale blue-white crystal with sharp flat faces, like cut glass. A small dark core inside the body with a purple rift glow. Walking, facing right, seen from the side and a little above. Thin legs, but a bold body shape.
- **Different from:** the Mirror Crab (a wide crab with a mirror shell) and the small dark Tomb Swarm beetles: this one is a long-legged spider of clear crystal with flat faces. No built creature is a spider yet.
- **Spec:** `src/assets/images/sprite_crystal_spider_<number>.jpg`. 512 x 512, white background, under 120 KB, fills about 85% of the square. The body is pale, so the outline must stay dark and closed.
- **Check it:** at 64 pixels you see a pale crystal spider that does not vanish against white; not cute; no realistic hairy spider detail.
- **Art request:**

```
Make a game sprite of a Crystal Spider creature for a teen fantasy tower defense game, in the same style as the other creature sprites in src/assets/images/. A spider whose body and eight legs are made of clear, pale blue-white crystal with sharp flat faces, like cut glass. Inside the body, a small dark core with a purple glow. No hair, no fangs dripping, no web. Walking, seen from the side and a little above, facing right. Eerie, not cute: no smile, no cartoon eyes. Hand-inked dark outline that stays dark and closed all the way round even though the body is pale, rich painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text. Save as src/assets/images/sprite_crystal_spider_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### Effects drawn by code (written with the World prompt)

- Gamma Ray: a thin yellow-green ray from the dish to its target, drawn for a moment. Gamma Burst: a soft ring spreads from the hit. No screen flash. Calm motion: a plain line, no flicker.
- The glow: a creature the ray has hit shows a soft, steady yellow-green outline for as long as the glow lasts (5 seconds), then it fades out. Steady, never blinking.
- Gilded Beetle: a small gold glint where a hit is cut by the coat. Crystal Spider: a beam of light that reaches it stops at the spider with a small white glint, and three swarm beetles appear where it is beaten.
- Gold statues and the sunken floor: the messages "No tower can stand on a gold statue" and "No tower can stand on the sunken floor" when a student taps them.


---

## Level 4: Shifting Sands

Added December 24, 2026 (Claude, Opus), with the W7-L4 brief ([docs/BRIEF-W7-L4.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W7-L4.md), sections 1, 3, 4 and 11). Reading lesson: -tion and -sion, -ture, -able and -ible, and eight Latin roots. The map: a vault hall where the roof has cracked and desert sand has poured in. One door (one rift) in the north wall. One shared road, then a fork: the west road and the east road run round a sand pit and reach the Rift Anchor from two sides. No tower can stand on the sand pit or on the sunken floor. New tower: Ion Beam. New creatures: Sand Wraith and Shadow Twin.

**Order for W7-L4 (map first):** the map (W7-L4-A) comes first, in its own short sitting, and is synced so Claude can trace it (stage 1b). The three sprites (W7-L4-B to D) can be banked any time before the World sitting. All four pieces together are under 0.7 MB and 4 files.

### [x] W7-L4-A. Map: Shifting Sands

**Done Dec 24** (synced, Studio c5ff105; traced, no redo needed). The three sprites below are the last art this level needs.

- **Where used:** the battlefield of W7-L4. Claude traces the roads, the sand pit and the tower ground on it (stage 1b), so the road shapes must follow the layout below and the sketch [docs/W7-L4-map-sketch.png](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W7-L4-map-sketch.png) (grey = stone floor, dark grey = the north wall, sand yellow = the sand pit, dark teal = the sunken floor).
- **Layout (fractions of width and height, 0,0 is the top left):**
  - **The north wall** along the top edge, from the top down to 0.08 high. In it, from 0.13 to 0.27 wide, **the door**, with a rift at (0.20, 0.07). It is the only door.
  - **The shared road:** from the door south to (0.20, 0.30), east to (0.40, 0.30), north to (0.40, 0.16), east to (0.62, 0.16), south to (0.62, 0.46).
  - **The fork** at (0.62, 0.46). The road splits in two here.
  - **West road:** from the fork west to (0.42, 0.46), south to (0.42, 0.74), east to (0.50, 0.74), south to (0.50, 0.88), east to the Anchor at (0.62, 0.88).
  - **East road:** from the fork east to (0.84, 0.46), south to (0.84, 0.88), west to the Anchor at (0.62, 0.88).
  - **The sand pit** between the two roads: deep, soft sand with a slow swirl in it. It runs from 0.52 to 0.74 wide and from 0.54 to 0.66 high, and its east part goes on down to 0.78 high (from 0.60 to 0.74 wide). It touches no road.
  - **The sunken floor** fills the bottom-left corner, from the left edge to 0.34 wide and from 0.80 high to the bottom edge.
  - **Stone floor** everywhere else: open, dry, for towers. A thin dusting of sand on the slabs is fine; it must still read as stone floor.
  - **The Rift Anchor** at (0.62, 0.88): the explorers' camp beacon, as on Gilded Crypt. The two roads reach it from the left and from the right.
- **Must show:** worn stone slabs with a thin dusting of sand, a crack in the wall or roof edge where sand has poured in, the one sand pit, iron torch stands by the door, the water in the corner. Keep the stone floor open for towers (no painted pads, no dunes or rubble in the middle of a floor, and none close to a road).
- **Keep clear of:** road, rift or Anchor in the bottom-left corner (34% wide by 20% high; the Rift Locks bar sits there). That corner is the sunken floor in this layout.
- **Spec:** `src/assets/images/map_w7_l4_shifting_sands_<number>.jpg`. 1400 x 782 JPG, under 300 KB.
- **Check it:** one door with a purple glow in the top wall, at the left; one road that bends four times and then splits in two; the two roads go round the sand pit and meet again only at the lamp; the sand pit looks like deep sand, plainly different from the stone floor; no sky; no text and no readable letters. Nothing grim: no bones, no skulls.
- **Art request:**

```
Make a battle map painting for a level called Shifting Sands in a teen fantasy tower defense game. Same 2.5D top-down hand-inked illustrated style as the Gilded Crypt map (the file in src/assets/images/ whose name starts with map_w7_l3_gilded_crypt), and the same place: an ancient vault deep under the ground. In this hall the wall has cracked and pale desert sand has poured in. Positions are fractions of the picture's width and height, from the top left. Along the top edge, from the top down to 0.08 of the height, a thick wall of huge stone blocks seen from above. In that wall, from 0.13 to 0.27 of the width, the door: an open doorway with a heavy bronze frame, and a purple swirling rift glowing inside it at (0.20, 0.07). It is the only door. The floor is big worn stone slabs with a thin dusting of pale sand in the joints. The roads are paths of paler, smoother stone, the same width as the Gilded Crypt roads. The road runs from the door south to (0.20, 0.30), east to (0.40, 0.30), north to (0.40, 0.16), east to (0.62, 0.16), and south to (0.62, 0.46). At (0.62, 0.46) the road splits in two, like the letter T. The west road runs from the split west to (0.42, 0.46), south to (0.42, 0.74), east to (0.50, 0.74), south to (0.50, 0.88), and east to (0.62, 0.88). The east road runs from the split east to (0.84, 0.46), south to (0.84, 0.88), and west to (0.62, 0.88). The two roads meet again only at (0.62, 0.88), where they end at the explorers' camp beacon: a short bronze post with a glass lamp that glows amber, on a round stone base, with two supply crates beside it. Between the two roads lies a sand pit: a hollow in the floor filled with deep, soft, pale sand with a slow swirl drawn in it, and broken slab edges all round it. The sand pit runs from 0.52 to 0.74 of the width and from 0.54 to 0.66 of the height, and its right part goes on down to 0.78 of the height (from 0.60 to 0.74 of the width). The sand pit touches no road. A wide crack in the top wall near the right corner, with a fan of sand spilling from it on to the floor, no further down than 0.14 of the height. The bottom-left corner, from the left edge to 0.34 of the width and from 0.80 of the height to the bottom edge, is a sunken floor: the slabs have dropped away and dark teal water with broken slabs shows below. No road goes into that corner. Everywhere else is open, dry stone floor. Iron torch stands with small warm flames by the door. Keep the floor open: no painted pads, no dunes, no rubble in the middle of a floor and none close to a road. No text, no readable letters, no numbers. Nothing grim: no bones, no skulls, no coffins.
Style lock: match the drawing quality of src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg, with an ancient flooded stone vault instead of a beach. A detailed hand-inked illustration with real texture everywhere: big worn stone slabs with cracks and chipped edges, moss in the joints, fallen blocks, broken pillars, old chains, iron torch stands with small warm flames, and dark teal water in the sunken parts with broken slabs just under the surface. Natural, slightly muted colors: greys, old bronze, moss green, teal. Every edge of the water and of the stone floor is irregular (broken slabs, rubble), never a neat geometric shape (no diamonds, circles, octagons or stickers). Thin dark ink lines, not thick bubbly outlines. No large flat areas of one color. Not cartoon, not cute, not a board game, no candy colors, no glossy toy look. No sky. No buildings except the ones named. The road shapes must still follow the positions given exactly.
Save as src/assets/images/map_w7_l4_shifting_sands_<number>.jpg, 1400 x 782 JPG, under 300 KB.
```

### [x] W7-L4-B. Ion Beam (tower sprite)

- **Where used:** the new tower (code id `ion`, cost 210). Tower bar, Loadout, Level Report, Intel and the map. The World prompt draws its beam.
- **Must show:** the usual barrel base with iron bands and one purple rift gem; on top, a tall bronze frame that holds three glass rings in a row, each smaller than the one before, pointing up and to the right like a spyglass with no tube, with a steady violet-white light in the rings. Bronze, glass and violet-white.
- **Different from:** the Gamma Ray (a wide dish with a yellow-green rod), the Arc Lance (a long thin lance with a blue-white spark), the Laser Turret and the Prism Tower (one lens or a prism, white or rainbow light), the Sentinel Lens (one big lens, no light beam): this one is three rings in a row with violet-white light.
- **Spec:** `src/assets/images/sprite_ion_beam_<number>.jpg`. 512 x 512, white `#FFFFFF` background, 30 to 90 KB (limit 120 KB). Front view. Fills about 85% of the square.
- **Check it:** at 64 pixels you see a tower with a row of rings and a violet-white light; closed dark outline; pure white background. No symbols, no letters.
- **Art request:**

```
Make a game sprite of an Ion Beam defender for a teen fantasy tower defense game, in the same style as the Gamma Ray sprite (the file in src/assets/images/ whose name starts with sprite_gamma_ray). A wooden barrel base with iron bands and one small purple gem. On top, a tall bronze frame on a swivel mount that holds three glass rings in a row, each ring smaller than the one before it, pointing up and to the right like a spyglass with no tube. A steady violet-white light shines in the rings. Bronze, glass and violet-white. No dish, no lance, no spark, no rainbow, no symbols, no letters. Front view. Hand-inked dark outline, rich painterly color, serious fantasy style, not cute. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_ion_beam_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [x] W7-L4-C. Sand Wraith (creature sprite)

- **Where used:** the new fast ground creature (code id `sandwraith`, health 300, drawn 1.2 times a normal creature). Called "the sand wraith" or "the wraith" on the cards. Shots pass through it until an Ion Beam makes it solid for a moment.
- **Must show:** a tall, hooded shape made of pale blowing sand, with two long arms and no legs: the body trails away into a stream of sand near the ground. Two small purple rift lights for eyes inside the hood. The edges break up into loose grains. Drifting, facing right, seen from the side and a little above.
- **Different from:** the Pirate Wraith and the Gale Wraith (cloth and wind, dark or blue-white): this one is sand colored and grainy. The Glyph Wisp is a small pale flame.
- **Spec:** `src/assets/images/sprite_sand_wraith_<number>.jpg`. 512 x 512, white background, under 120 KB, fills about 85% of the square. The body is pale, so the outline must stay dark and closed.
- **Check it:** at 64 pixels you see a sand colored hooded shape that does not vanish against white; no face, no skull; eerie, not cute.
- **Art request:**

```
Make a game sprite of a Sand Wraith creature for a teen fantasy tower defense game, in the same style as the other creature sprites in src/assets/images/. A tall, hooded shape made of pale blowing sand, with two long arms and no legs: below the waist the body trails away into a stream of sand. Inside the hood, only darkness and two small purple glowing eyes: no face, no skull, no bones. The edges of the body break up into loose grains of sand. Drifting, seen from the side and a little above, facing right. Eerie, not cute: no smile, no cartoon eyes. Hand-inked dark outline that stays dark and closed all the way round even though the body is pale, rich painterly color, warm sand tones. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text. Save as src/assets/images/sprite_sand_wraith_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [x] W7-L4-D. Shadow Twin (creature sprite)

- **Where used:** the new fast, hidden ground creature (code id `shadowtwin`, health 280). Called "the shadow twin" or "the twin" on the cards. When it is beaten, two Glyph Wisps appear in its place (their sprite is already banked).
- **Must show:** two thin, dark figures joined at the shoulder and hip like one figure and its shadow, leaning forward as they run. Deep blue-black, with a thin purple rift glow along the line where the two join and in the eyes. Running, facing right, seen from the side and a little above.
- **Different from:** the Glyph Wisp (a small pale flame) and the Sand Wraith (pale sand, hooded): this one is dark, and plainly two figures in one.
- **Spec:** `src/assets/images/sprite_shadow_twin_<number>.jpg`. 512 x 512, white background, under 120 KB, fills about 85% of the square.
- **Check it:** at 64 pixels you see a dark double figure; you can tell it is two in one; not cute, not gory.
- **Art request:**

```
Make a game sprite of a Shadow Twin creature for a teen fantasy tower defense game, in the same style as the other creature sprites in src/assets/images/. Two thin, dark figures joined at the shoulder and the hip, like a runner and its shadow moving as one, both leaning forward as they run. Deep blue-black bodies with soft edges, a thin purple glow along the line where the two join, and small purple glowing eyes. No faces, no weapons. Running, seen from the side and a little above, facing right. Eerie, not cute: no smile, no cartoon eyes. Hand-inked dark outline, rich painterly color. Single subject on a pure white #FFFFFF background, no shadow on the ground, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_shadow_twin_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### Effects drawn by code (written with the World prompt)

- Ion Beam: a thin, steady violet-white line from the rings to its target for as long as it holds that target. It grows a little thicker as the beam gets stronger. Ion Storm: two thinner lines jump on to two more creatures. No screen flash. Calm motion: a plain line, no flicker.
- Sand Wraith: drawn a little see-through while shots pass it. A shot that passes it shows a small puff of sand and no hit number. After an Ion Beam hit it is drawn solid, with a clear dark outline, for as long as it stays solid, then it fades back. The change is a slow fade, never a blink.
- Shadow Twin: hidden like the Glyph Wisp (and plainly visible on Easy). Two wisps appear where it is beaten.
- The sand pit and the sunken floor: the messages "No tower can stand on the sand pit" and "No tower can stand on the sunken floor" when a student taps them.

## Level 5: Keeper Throne (boss)

Added December 24, 2026 (Claude, Opus), with the W7-L5 brief ([docs/BRIEF-W7-L5.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W7-L5.md), sections 1, 3, 4 and 11). Reading lesson: a review of every World 7 word part. The map: the throne room at the heart of the vault. One door (one rift) in the north wall behind the throne. One road that comes down the throne steps, crosses the room in one long straight stretch and bends twice to the Rift Anchor. No tower can stand on the throne steps or on the sunken floor. New tower: Phase Sniper. New creature: Vault Drake. Boss: The Vault Keeper.

**Order for W7-L5 (map first):** the map (W7-L5-A) comes first, in its own short sitting, and is synced so Claude can trace it (stage 1b). The three sprites (W7-L5-B to D) can be banked any time before the World sitting. All four pieces together are under 0.7 MB and 4 files. Mr. Scott approved the map idea and the looks on Dec 24.

### [x] W7-L5-A. Map: Keeper Throne

**Done Dec 24** (synced, Studio 28b7d43; traced, no redo needed). The three sprites below are the last art this level needs.

- **Where used:** the battlefield of W7-L5. Claude traces the road and the tower ground on it (stage 1b), so the road must follow the layout below and the sketch [docs/W7-L5-map-sketch.png](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/W7-L5-map-sketch.png) (grey = stone floor, dark grey = the north wall, gold = the throne steps, dark teal = the sunken floor).
- **Layout (fractions of width and height, 0,0 is the top left):**
  - **The north wall** along the top edge, from the top down to 0.08 high. In it, from 0.43 to 0.57 wide, **the door**, with a rift at (0.50, 0.07). It is the only door.
  - **The throne steps:** a raised platform of wide gold-trimmed steps in front of the door, from 0.40 to 0.60 wide and from 0.08 to 0.18 high. An empty stone throne stands at the top, to one side of the road, at about (0.44, 0.11). The road runs down the middle of the steps.
  - **The road:** from the door south to (0.50, 0.24), west to (0.26, 0.24), south to (0.26, 0.46), east in one long straight line to (0.74, 0.46), south to (0.74, 0.68), west to (0.56, 0.68), south to (0.56, 0.88), east to the Anchor at (0.68, 0.88).
  - **The sunken floor** fills the bottom-left corner, from the left edge to 0.34 wide and from 0.80 high to the bottom edge.
  - **Stone floor** everywhere else: open, dry, for towers.
  - **The Rift Anchor** at (0.68, 0.88): the explorers' camp beacon, as on Shifting Sands.
- **Must show:** a grander hall than the other World 7 maps: big worn slabs with thin gold lines set in the joints, the throne steps, the empty throne, iron torch stands by the door, the water in the corner. Keep the stone floor open for towers (no painted pads, no pillars, statues or rubble in the middle of a floor, and none close to the road).
- **Keep clear of:** road, rift or Anchor in the bottom-left corner (34% wide by 20% high; the Rift Locks bar sits there). That corner is the sunken floor in this layout.
- **Spec:** `src/assets/images/map_w7_l5_keeper_throne_<number>.jpg`. 1400 x 782 JPG, under 300 KB.
- **Check it:** one door with a purple glow in the middle of the top wall; steps and an empty throne in front of it; one road with seven corners; the long stretch runs straight across the middle of the room; no sky; no text and no readable letters. Nothing grim: no bones, no skulls. The throne is empty: the Keeper is a sprite, never painted on the map.
- **Art request:**

```
Make a battle map painting for a level called Keeper Throne in a teen fantasy tower defense game. Same 2.5D top-down hand-inked illustrated style as the Shifting Sands map (the file in src/assets/images/ whose name starts with map_w7_l4_shifting_sands), and the same place: an ancient vault deep under the ground. This is its throne room, the grandest hall of the vault. Positions are fractions of the picture's width and height, from the top left. Along the top edge, from the top down to 0.08 of the height, a thick wall of huge stone blocks seen from above. In that wall, from 0.43 to 0.57 of the width, the door: an open doorway with a heavy bronze frame, and a purple swirling rift glowing inside it at (0.50, 0.07). It is the only door. In front of the door, from 0.40 to 0.60 of the width and from 0.08 to 0.18 of the height, a raised platform of wide stone steps with gold trim. At the top of the steps, to the left of the road at about (0.44, 0.11), an empty stone throne with gold trim. Nobody sits on it. The floor is big worn stone slabs with thin lines of old gold set in the joints. The road is a path of paler, smoother stone, the same width as the Shifting Sands roads. The road runs from the door south down the middle of the steps to (0.50, 0.24), west to (0.26, 0.24), south to (0.26, 0.46), then east in one long straight line all the way to (0.74, 0.46), south to (0.74, 0.68), west to (0.56, 0.68), south to (0.56, 0.88), and east to (0.68, 0.88), where it ends at the explorers' camp beacon: a short bronze post with a glass lamp that glows amber, on a round stone base, with two supply crates beside it. The bottom-left corner, from the left edge to 0.34 of the width and from 0.80 of the height to the bottom edge, is a sunken floor: the slabs have dropped away and dark teal water with broken slabs shows below. No road goes into that corner. Everywhere else is open, dry stone floor. Iron torch stands with small warm flames by the door and at the foot of the steps. Keep the floor open: no painted pads, no pillars, no statues, no rubble in the middle of a floor and none close to the road. No creature and no figure anywhere. No text, no readable letters, no numbers. Nothing grim: no bones, no skulls, no coffins.
Style lock: match the drawing quality of src/assets/images/map_w4_l1_saltglass_shore_1796921158440.jpg, with an ancient flooded stone vault instead of a beach. A detailed hand-inked illustration with real texture everywhere: big worn stone slabs with cracks and chipped edges, moss in the joints, old gold inlay, old chains, iron torch stands with small warm flames, and dark teal water in the sunken part with broken slabs just under the surface. Natural, slightly muted colors: greys, old bronze, old gold, moss green, teal. Every edge of the water and of the stone floor is irregular (broken slabs, rubble), never a neat geometric shape (no diamonds, circles, octagons or stickers). Thin dark ink lines, not thick bubbly outlines. No large flat areas of one color. Not cartoon, not cute, not a board game, no candy colors, no glossy toy look. No sky. No buildings except the ones named. The road shape must still follow the positions given exactly.
Save as src/assets/images/map_w7_l5_keeper_throne_<number>.jpg, 1400 x 782 JPG, under 300 KB.
```

### [ ] W7-L5-B. Phase Sniper (tower sprite)

- **Where used:** the new tower (code id `phasesniper`, cost 220). Tower bar, Loadout, Level Report, Intel and the map. The World prompt draws its shot.
- **Must show:** the usual barrel base with iron bands and one purple rift gem; on top, one very long, thin bronze barrel on a swivel mount, pointing up and to the right, with a small round glass sight on top of it and a faint pale blue shimmer at the tip. Bronze, dark iron and pale blue.
- **Different from:** the Arc Lance (a lance with a blue-white spark along it), the Ion Beam (three glass rings in a row), the Rail Turret (two rails side by side): this one is a single long thin barrel with a sight.
- **Spec:** `src/assets/images/sprite_phase_sniper_<number>.jpg`. 512 x 512, white `#FFFFFF` background, 30 to 90 KB (limit 120 KB). Front view. Fills about 85% of the square.
- **Check it:** at 64 pixels you see a tower with one long thin barrel; closed dark outline; pure white background. No symbols, no letters, no person.
- **Art request:**

```
Make a game sprite of a Phase Sniper defender for a teen fantasy tower defense game, in the same style as the Ion Beam sprite (the file in src/assets/images/ whose name starts with sprite_ion_beam). A wooden barrel base with iron bands and one small purple gem. On top, one very long, thin bronze barrel on a swivel mount, pointing up and to the right, with a small round glass sight fixed on top of it and a faint pale blue shimmer at the tip of the barrel. Bronze, dark iron and pale blue. A machine only: no person, no hands. No rings, no dish, no spark, no symbols, no letters. Front view. Hand-inked dark outline, rich painterly color, serious fantasy style, not cute. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_phase_sniper_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [ ] W7-L5-C. Vault Drake (creature sprite)

- **Where used:** the new fast flier (code id `vaultdrake`, health 300). Called "the vault drake" or "the drake" on the cards. Shots pass through it until an Ion Beam makes it solid for a moment.
- **Must show:** a small, lean drake (a little dragon) with wide wings, made of pale blowing sand like the Sand Wraith: the wing edges and the tail break up into loose grains. Two small purple rift lights for eyes. Flying, facing right, seen from the side and a little above.
- **Different from:** the Sand Wraith (hooded, no wings, on the ground), the Lava Drake and other older fliers (solid bodies, fire or metal): this one is sand colored and grainy, with wings.
- **Spec:** `src/assets/images/sprite_vault_drake_<number>.jpg`. 512 x 512, white background, under 120 KB, fills about 85% of the square. The body is pale, so the outline must stay dark and closed.
- **Check it:** at 64 pixels you see a sand colored winged shape that does not vanish against white; no skull, no bones; fierce, not cute.
- **Art request:**

```
Make a game sprite of a Vault Drake creature for a teen fantasy tower defense game, in the same style as the Sand Wraith sprite (the file in src/assets/images/ whose name starts with sprite_sand_wraith). A small, lean drake, a little dragon, with wide wings spread in flight, made of pale blowing sand. The edges of its wings and the end of its tail break up into loose grains of sand. A narrow head with two small purple glowing eyes. No skull, no bones, no fire. Flying, seen from the side and a little above, facing right. Fierce, not cute: no smile, no cartoon eyes. Hand-inked dark outline that stays dark and closed all the way round even though the body is pale, rich painterly color, warm sand tones. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text. Save as src/assets/images/sprite_vault_drake_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [ ] W7-L5-D. The Vault Keeper (boss sprite)

- **Where used:** the World 7 boss (code id `vaultkeeper`, health 4,400, drawn 1.6 times a normal creature). Called "the keeper" on the cards. Twice in the fight it turns to sand for 3 seconds; the code draws that by fading the sprite.
- **Must show:** a giant statue of old gold and stone that has stood up from the throne and walks: broad shoulders, a tall plain helm with no face (a smooth gold mask with two purple rift lights for eyes), a long robe of carved stone, and a heavy ring of keys in one hand. Thin purple rift light in the cracks of the stone. Walking, facing right, seen from the side and a little above.
- **Different from:** the Vault Guardian (a smaller stone guard with a shield) and the Rune Golem (rough rock with glowing runes): this one is tall, robed, gold and carries keys.
- **Spec:** `src/assets/images/sprite_vault_keeper_<number>.jpg`. 512 x 512, white background, under 120 KB, fills about 90% of the square.
- **Check it:** at 100 pixels you see a tall gold and stone figure with a ring of keys; plainly a boss; no skull, no bones, no blood; grand and stern, not cute and not gory.
- **Art request:**

```
Make a game sprite of the Vault Keeper, the boss creature of a teen fantasy tower defense game, in the same style as the Vault Guardian sprite (the file in src/assets/images/ whose name starts with sprite_vault_guardian) but far grander. A giant statue of old gold and grey stone that has come alive and walks: broad shoulders, a tall plain helm, a smooth gold mask with no face and two small purple glowing eyes, a long robe carved from stone with gold trim, and a heavy bronze ring of large keys held in one hand. Thin purple light glows in the cracks of the stone. No weapon. No skull, no bones, no blood. Walking, seen from the side and a little above, facing right. Grand and stern, not cute: no smile, no cartoon eyes. Hand-inked dark outline, rich painterly color: old gold, grey stone, purple glow. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_vault_keeper_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### Effects drawn by code (written with the World prompt)

- Phase Sniper: one thin pale blue line from the barrel to its target for a moment at each shot. No screen flash.
- Vault Drake: drawn a little see-through while shots pass it, and solid for as long as an Ion Beam hit keeps it solid (the Sand Wraith drawing rule).
- The Vault Keeper: when it turns to sand it fades to a pale, grainy, see-through look over about half a second, stays so for 3 seconds or until an Ion Beam hits it, and fades back. A slow fade, never a blink or a flash.
- The throne steps and the sunken floor: the messages "No tower can stand on the throne steps" and "No tower can stand on the sunken floor" when a student taps them.
- **Boss win video:** after the level is built, Mr. Scott makes clips, Claude makes the finished video, and AI Studio only adds the file. No flashes.
