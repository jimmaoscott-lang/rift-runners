# S-234: Cinder Gate battle orders and the clips list

Written and tested by Claude (December 15, 2026) on a scratch copy of the Studio at d8e5568 plus S-233. Nothing was pushed to the Studio. S-233 must already be built.

## What it adds
- **48 battle orders** for Cinder Gate (ids w5a01 to w5a48), `W5_L1_BATTLE_ORDERS`, and the bank entry `'w5-l1'`. Text: `docs/W5-L1-ORDERS.md` (made by `tools/battle-orders/w5l1_orders.py`). Five cards a battle, before Waves 3 to 7, from the World 5 rule already in the Studio.
- **Clips (AI Studio records, prompt Part B):** 228 word clips, 2 sound clips, 2 rule clips.
  - 213 level clips: 53 words, 102 tap choices, 20 runes, 38 rune choices. Seven level words already have clips (hard, harm, for, or, short, forge, thorn).
  - 15 order words with no clip: ash, bold, cave, crept, cross, flash, hide, lost, peak, pick, read, rune, sick, skin, slug.
  - Sound spellings for all 228: `docs/drafts/w5l1-word-ipa.json`.
  - Sound clips `snd:ar`, `snd:or`. Rule clips `rule.ar.v1`, `rule.or.v1`.

## Files (copy exactly; each FIND appears once)
| File | Edits |
|---|---|
| `battleOrders.ts.edits.txt` (src/data/battleOrders.ts) | 2 |
| `S-234.patch` | reference diff |
| `s234.test.mts` | Claude's test, not copied into the Studio |

## Tests (scratch copy)
- Lint and build pass. `s234.test.mts` 7 of 7 with `ORDERS_DOC=docs/W5-L1-ORDERS.md` (add `CLIPS=1` after the clips are in). `s233.test.mts` still 7 of 7. `s202.test.mts` still 113 passed (older banks and the W4-L5 first-card rule unchanged).
- Edits applied to d8e5568 plus S-233 equal the tested copy.
- Browser (`tools/studio-tests/s234_orders.py`) at 1366 x 768 and 1093 x 614: 9 of 9. In three battles the card before Wave 3 is a Cinder Gate order, fits the screen and shows three choices.

## Notes
- `npm run check:audio` reports 207 older clips ("end not quiet") on d8e5568 in Claude's test machine, before and after this change. The prompt asks only that no new clip is reported.
- Order words without a clip use the computer voice until Part B is done.

## Not tested
- Real clips, audio and mic.
