# World 7 Art List (the art bank)

Written December 22, 2026 (Claude, Opus), with the W7-L1 brief ([docs/BRIEF-W7-L1.md](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/BRIEF-W7-L1.md)). Checked against Studio cfc7afe (`src/assets/images/`). Level 1 (Vault Gate) and Level 2 (Rune Hall) are here. Later World 7 levels are added at their own brief.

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

### [ ] W7-L2-B. Arc Lance (tower sprite)

- **Where used:** the new tower (code id `arclance`, cost 190). Tower bar, Loadout, Level Report, Intel and the map. The World prompt draws its bolt.
- **Must show:** the usual barrel base with iron bands and one purple rift gem; on top, one long bronze lance that points up and to the right, like a spear on a swivel mount, with three glass rings round its shaft and a forked tip with a small blue-white spark between the two points. Bronze, glass and blue-white.
- **Different from:** the Tesla Spire (a coil with a ball on top, no point), the Rail Turret (a thick gun barrel), the Harpoon Gun (a barbed hook and rope): this one is a thin, long lance with a forked sparking tip.
- **Spec:** `src/assets/images/sprite_arc_lance_<number>.jpg`. 512 x 512, white `#FFFFFF` background, 30 to 90 KB (limit 120 KB). Front view. Fills about 85% of the square.
- **Check it:** at 64 pixels you see a tower with one long thin lance and a spark at its tip; closed dark outline; pure white background.
- **Art request:**

```
Make a game sprite of an Arc Lance defender for a teen fantasy tower defense game, in the same style as the Harpoon Gun sprite (src/assets/images/sprite_harpoon_gun_1796921119202.jpg). A wooden barrel base with iron bands and one small purple gem. On top, a swivel mount that holds one long, thin bronze lance pointing up and to the right, with three glass rings round its shaft and a forked tip with a small blue-white electric spark between the two points. Bronze, glass and blue-white. No thick gun barrel, no coil, no ball on top, no hook, no rope. Front view. Hand-inked dark outline, rich painterly color, serious fantasy style, not cute. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_arc_lance_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [ ] W7-L2-C. Rune Golem (creature sprite)

- **Where used:** the new heavy ground creature (code id `runegolem`, health 700, slow, drawn 1.2 times a normal creature). Called "the rune golem" on the cards. The game draws its rune shield around it.
- **Must show:** a heavy golem built of dark slate-blue stone slabs held by bronze bands, round shoulders, short legs, long arms, no neck. Teal glowing runes are carved all over its chest, arms and back (simple marks, no real letters). Two small purple glowing eyes. Walking, facing right, seen from the side and a little above.
- **Different from:** the Vault Guardian (pale grey statue with a helmet head and a bronze collar, purple cracks): this one is darker and blue, rounder, and covered in teal runes. Different from the Stone Golem defender (friendly side, sits on the road).
- **Spec:** `src/assets/images/sprite_rune_golem_<number>.jpg`. 512 x 512, white background, under 120 KB, fills about 85% of the square.
- **Check it:** at 64 pixels you see a dark blue stone golem with teal glowing marks; you can tell it apart from the pale Vault Guardian at a glance; not cute.
- **Art request:**

```
Make a game sprite of a Rune Golem creature for a teen fantasy tower defense game, in the same style as the other creature sprites in src/assets/images/. A heavy golem built of dark slate-blue stone slabs held together by old bronze bands: round shoulders, no neck, long thick arms, short legs. Teal glowing runes are carved all over its chest, arms and back; the runes are simple marks, not real letters. Two small purple glowing eyes. No weapon. Walking, seen from the side and a little above, facing right. Menacing and heavy, not cute: no smile, no cartoon eyes. It must look clearly different from a pale grey stone statue: darker, bluer, rounder, covered in teal runes. Hand-inked dark outline, rich painterly color. Single subject on a pure white #FFFFFF background, no shadow, no ground, no text, closed dark outline all around. Save as src/assets/images/sprite_rune_golem_<number>.jpg, 512 x 512 JPG, under 120 KB.
```

### [ ] W7-L2-D. Glyph Wisp (creature sprite)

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
