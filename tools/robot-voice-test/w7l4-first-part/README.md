# Robot voice test: slips before the ending (Dec 24, Test 187, S-430)

Five robot voices read 27 Shifting Sands words with a slip in a tile before the ending (espansion, unvasion, enjayable), with a wrong ending (expander, protector) and right. 52 readings, 260 clips, about 14 cents. `replies-first-part.jsonl` holds the checker's answers; each row's `want` is the tile the slip sits in (END: the ending or the root itself).

Replay, from a scratch Studio with S-430: `tsx ../w7l4/locate.mts replies-first-part.jsonl` (V=1 shows every voice's note).

Result with S-430:
- Slip before the ending, 185 clips: 57 pass, 31 Sound check, 97 miss. Of the 97: 66 right tile, 28 line with no tile, 1 wrong tile, 2 the card.
- Wrong ending or root, 35 clips: 10 pass, 8 Sound check, 17 miss. Of the 17: 16 the card, 1 a tile.
- Right readings, 40 clips: 39 pass, 1 miss.

Open point (rank 3, for Build C): a changed vowel before the ending often passes. All 5 voices: constriction for construction, rizzonable for reasonable, incrudible for incredible, perdict for predict, expert for export, destruct for distract. S-430 does not change pass or miss.
