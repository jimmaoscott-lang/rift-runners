# S-596: skin Batch 3 in the shop

Written and tested by Claude (December 31, 2026) on a scratch copy of the Studio at 0488033. Nothing was pushed to the Studio. Looks only: no battle number changes.

| File | What it does |
|---|---|
| `skins.ts.edits.txt` | 2 edits in `src/data/skins.ts`: eight new skins for sale (Polar Night, Race Day, Arcade, Solar Flare, Boom Box, Retro Rocket and Eight Ball at 60 cogs; Stained Glass at 100) |
| `sprites.ts.edits.txt` | 1 edit in `src/game/sprites.ts`: more closed white gaps on the `SKIN_HOLES` list (Boom Box, Race Day, Polar Night, Stained Glass) |

After this the shop has 30 skins: 27 for sale for 1,640 cogs in all, and 3 rare.

**Checked:** `apply_edits_check.py` OK; lint and build; `tools/studio-tests/s596_shop.py` 35 of 35 at 1366 x 768 and 1093 x 614 (the eight cards, names, prices, a purchase, every skin loads in battle, the gaps are cut out, Arcade, Solar Flare, Retro Rocket and Eight Ball get no holes, and older gaps still work).

Left alone on purpose: the bright spots on the Retro Rocket and the Boom Box's rim. They are highlights.
