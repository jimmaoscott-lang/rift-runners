# S-186: Barnacle Wreck words (oo with two sounds, ew, ue; ea as in head)

Written and tested by Claude (December 12, 2026) on a scratch copy of the Studio at 19b5501 (Siren Reef closed). Nothing was pushed to the Studio.

## What it adds
- **Level W4-L4, Barnacle Wreck**, after Siren Reef in World 4. 60 real words (oo 28: 17 say the moon sound and 11 the book sound; ew 13; ue 7; ea as in head 12, taught with no lock) and 24 runes (oo 7, ew 2, ue 3, and 12 review runes with oa, ai and oi). Locks oo, ew, ue. Rune rate 0.32. Word list: `tools/studio-tests/w4l4_list.py` (0 flags in the decodable and classroom-safe check); `w4l4-words.ts` is the same rows, for reference.
- **Every word names the sound its team tile plays** (`vowelSound`), as long u did in World 3: `u_e_oo` the moon sound (existing clip), `oo_book` the book sound (new clip `snd:oo_book`, recorded in S-188), `u_e` the yoo sound (existing clip; few, cue, hue), `e` short e (existing clip; the ea words). Every oo rune uses the moon sound.
- **Rule cards** for oo, ew, ue and ea as in head (exact text in `level1.ts.edits.txt`; audio ids `rule.oo.v1`, `rule.ew.v1`, `rule.ue.v1`, `rule.ea_short.v1`). The oo and ea cards teach "try one sound; if it is not a word you know, try the other", like ow. The card's sound row follows the word: book words show /ŏŏ/ and book, moon words /oo/ and moon; few shows /yoo/ and few, cue shows /yoo/ and cue.
- **Speech:** oo words accept either oo sound (book read with the moon sound passes; Spanish has no book sound); long o and short o miss. ew and ue accept oo or yoo; long o misses. ea as in head wants short e; long e (heed) misses. The long ea words (sea, heat) are unchanged.
- **Tiles:** kn in knew says n; the s in news says z; the ve in groove says v; health and wealth are h | ea | l | th, meant is m | ea | n | t, so every tile has a recorded sound (the S-177 rule).
- Voice Check rows (boot/boat, grew/grow, blue/blow, head/heed), lock colors, Spanish rule tips, Spanish glosses for all 60 words, and three caption-only story lines on pictures already in the game.
- **Stand-in battle:** the level copies Siren Reef's map, towers, waves and health until the World sitting. The level card's map follows Siren Reef's picture (a line after the map list), so S-186 and S-185 (the optional Siren Reef repaint) fit in either order.

## Files (copy exactly; each FIND appears once)
| File | Edits |
|---|---|
| `level1.ts.edits.txt` | 7 (edit 6 holds the word rows) |
| `speech.ts.edits.txt` | 6 |
| `ellSpanish.ts.edits.txt` | 3 |
| `audio.ts.edits.txt` | 3 |
| `SoundRuleModal.tsx.edits.txt` | 2 |
| `sprites.ts.edits.txt` | 2 |
| `BattleHUD.tsx.edits.txt`, `QuickVoiceCheckModal.tsx.edits.txt` | 1 each |
| `S-186.patch` | reference diff |
| `s186.test.ts` | Claude's test, not copied into the Studio |

## Tests
- Lint and build pass. `s186.test.ts` 7 of 7 (run with `WORDS_TS=studio-code/S-186/w4l4-words.ts`; add `CLIPS=1` after S-188 to require `snd:oo_book`).
- Mic fixtures (all four saved sets, plain, grace and Spanish modes, 1,551 scored tries) give exactly the same result before and after the speech edits. The saved tries hold no oo, ew or ea words, so the new rule is tested with built cases in `s186.test.ts` (book said with the moon sound passes; boke, bock, grow, blow and heed miss).
- `s175.test.ts` (with CLIPS=1) passes except its "Siren Reef is the last level" line, which is expected now. `s177.test.ts` lists only the 11 book-sound tiles (their clip comes in S-188).
- Browser (`tools/studio-tests/s186_barnacle.py`) at 1366 x 768 and 1093 x 614: the level opens with 580 crystals and 7 waves, the oo, ew and ue locks show, the word on screen is a Barnacle Wreck word with its three choices, no console errors besides the blocked speech host, no sideways scroll. It plays nothing: the new words have no clips until S-188.

## Not tested
- Real voices on the new sounds (no saved mic tries). Mr. Scott's 10-word mic check at stage 8 covers it.
