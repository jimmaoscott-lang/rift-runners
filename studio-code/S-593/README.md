# S-593: skin Batch 2 in the shop

Written and tested by Claude (December 31, 2026) on a scratch copy of the Studio at b03f8cb. Nothing was pushed to the Studio. Looks only: no battle number changes.

| File | What it does |
|---|---|
| `skins.ts.edits.txt` | 2 edits in `src/data/skins.ts`: eight new skins for sale at 60 cogs each (Storm Cell, Hazard, Jade, Dragon Eye, Sand Storm, Shark Bite, Street Art, Kraken) |
| `sprites.ts.edits.txt` | 1 edit in `src/game/sprites.ts`: more closed white gaps in the `SKIN_HOLES` list of S-590 (the coil of all three Tesla Spire skins, Hazard, Dragon Eye, Kraken, Sand Storm) |

**Checked:** `apply_edits_check.py` OK; lint and build; `tools/studio-tests/s593_shop.py` 36 of 36 at 1366 x 768 and 1093 x 614 (the eight cards, names, prices, a purchase, every skin loads in battle, the gaps are cut out, Jade, Shark Bite and Street Art get no holes, and the S-590 gaps still work).

Left alone on purpose: the white teeth of Shark Bite, the bright spots on the Storm Cell's orb, and one small spot beside the Jade crystal. They are highlights or too small to tell.
