# S-590: skin Batch 1 in the shop

Written and tested by Claude (December 31, 2026) on a scratch copy of the Studio at 750a431. Nothing was pushed to the Studio. Looks only: no battle number changes.

| File | What it does |
|---|---|
| `skins.ts.edits.txt` | 2 edits in `src/data/skins.ts`: six new skins for sale (Night Watch 40, Black Ice 40, Dragon Teeth 40, Dragon Scale 60, Steel Giant 60, Black Hole 60) and the picture paths of the two rare skins (Runeforged, Warden's Iron) |
| `sprites.ts.edits.txt` | 2 edits in `src/game/sprites.ts`: a list of closed white gaps for skin pictures, so the map shows through them in battle (Steel Giant, Abyssal, Black Ice, Molten Core) |

**Decided (Claude):** a student who earned a rare skin before its picture existed owns it at once and sees it in the shop; no late banner.

**Checked:** `apply_edits_check.py` OK; lint and build; `tools/studio-tests/s590_shop.py` 29 of 29 at 1366 x 768 and 1093 x 614 (the eight cards, names, prices, a purchase, every skin loads in battle, the gaps are cut out and the other skins get no holes); the older `s214_215_shop.py` 36 of 37, and the one miss is its old line "no Warden's Iron (no art)".

The gap points come from `tools/skins-sheet/gaps.py`. The Tesla Spire and Rail Turret skins have small white spots too; they are left alone because some are highlights.
