# Skins Art List (the art bank)

Written December 11, 2026 (Claude). Checked against Studio ff8e643 (`src/assets/images/`). Skins are looks only (Mr. Scott, Dec 11): a visible shop, a separate credit earned by winning levels, rare skins for hard feats, no loot crates. The shop, prices and which feat unlocks which rare skin come later in Claude's one-page skins design. Banked skins change nothing for students until a prompt wires them in.

## How to use this list (Mr. Scott)

1. Open AI Studio. Paste the **Banking rules** from `docs/ART-LIST-W4.md` once at the start of the sitting.
2. Paste one piece's **Art request**. Check it against **Check it**. Shrink it to about 64 pixels high: you must still tell which tower it is. If you can't, ask for a redo and say what to fix.
3. Sync after the sitting. Six pieces come to under 0.5 MB and 6 files.
4. Tick the box here (or tell Claude which are done).

**The one rule for every skin:** same tower, new materials. Keep the shape, size, camera angle, framing and background of the current sprite. Students pick towers by shape, so a skin may change colors and materials but never the outline.

**Anchor skins wait.** The Anchor is painted into each map, so an Anchor skin needs a new way to draw it. Claude decides that in the skins design; bank Anchor art after that.

## The skin sets (ideas)

Each set can cover every tower over time. Start with the starter batch below.

| Set | Look | Shop or rare |
|---|---|---|
| Glacier | Frosted blue ice, white frost, polished silver bands, ice-blue gem | Shop |
| Molten Core | Black obsidian with glowing orange lava cracks, dark iron bands, ember gem | Shop |
| Neon Circuit | Matte black metal, glowing green circuit lines, chrome bands, green gem | Shop |
| Abyssal | Deep navy shell and coral, glowing cyan spots like deep-sea creatures, barnacled bands | Shop |
| Royal Gold | Polished gold, white marble, deep blue sapphire gem | Shop (most expensive) |
| Rift Shadow | Dark purple void with tiny stars inside, crackling purple rift energy along the edges | Rare (a hard feat, such as every World 4 level won on Expert) |
| Warden's Iron | Battle-scarred dark steel with red glowing seams, from the Iron Warden boss | Rare (a boss level won on Expert) |

## Starter batch (four towers, the most used)

### [ ] SKIN-1. Tesla Spire: Glacier

Art request:
```
Make a skin for the Tesla Spire. Open src/assets/images/sprite_tesla_spire_1795474930821.jpg and copy it exactly: same shape, outline, size, camera angle, framing and background. Change only the materials and colors: frosted blue ice instead of stone and wood, white frost on the edges, polished silver bands instead of brass and iron, an ice-blue gem instead of the purple one, and pale blue lightning at the top. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_tesla_spire_glacier.jpg
```
Check it: side by side with the old Tesla Spire, the outline matches; it reads as ice at 64 px.

### [ ] SKIN-2. Flamethrower: Molten Core

Art request:
```
Make a skin for the Flamethrower. Open src/assets/images/sprite_flamethrower_1796667916928.jpg and copy it exactly: same shape, outline, size, camera angle, framing and background. Change only the materials and colors: black obsidian with glowing orange lava cracks, dark iron bands, a glowing ember-orange gem instead of the purple one. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_flamethrower_molten.jpg
```
Check it: outline matches; the cracks glow; it doesn't look like a different tower.

### [ ] SKIN-3. Rail Turret: Neon Circuit

Art request:
```
Make a skin for the Rail Turret. Open src/assets/images/sprite_rail_turret_1795606909483.jpg and copy it exactly: same shape, outline, size, camera angle, framing and background. Change only the materials and colors: matte black metal, thin glowing green circuit lines along the barrel and base, chrome bands, a glowing green gem instead of the purple one. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_rail_turret_neon.jpg
```
Check it: outline matches; the green lines show at 64 px.

### [ ] SKIN-4. Stone Golem: Abyssal

Art request:
```
Make a skin for the Stone Golem. Open src/assets/images/sprite_stone_golem_1795459980272.jpg and copy it exactly: same shape, outline, pose, size, camera angle, framing and background. Change only the materials and colors: deep navy stone covered in coral and barnacles, glowing cyan spots like deep-sea creatures, cyan glowing eyes and gem instead of purple. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_stone_golem_abyssal.jpg
```
Check it: same pose and outline; it reads as a sea golem at 64 px.

### [ ] SKIN-5. Tesla Spire: Rift Shadow (rare)

Art request:
```
Make a rare skin for the Tesla Spire. Open src/assets/images/sprite_tesla_spire_1795474930821.jpg and copy it exactly: same shape, outline, size, camera angle, framing and background. Change only the materials and colors: a dark purple void surface with tiny stars inside it, like looking into space, crackling purple rift energy along the edges, a bright white-violet gem, and violet lightning at the top. It should look special and rare. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_tesla_spire_riftshadow.jpg
```
Check it: outline matches; clearly fancier than the Glacier one.

### [ ] SKIN-6. Rail Turret: Royal Gold

Art request:
```
Make a skin for the Rail Turret. Open src/assets/images/sprite_rail_turret_1795606909483.jpg and copy it exactly: same shape, outline, size, camera angle, framing and background. Change only the materials and colors: polished gold barrel and bands, white marble base, a deep blue sapphire gem instead of the purple one. 512 x 512 JPG, under 80 KB. Save as src/assets/images/skin_rail_turret_gold.jpg
```
Check it: outline matches; gold and marble read at 64 px.

## Later

Your son's own ideas go in the table above. Any skin idea works if it keeps the tower's outline. Skins for the other towers (Archer, Ember Cannon, Frost Totem, Laser and the rest) come after the shop is built and the starter batch is in.
