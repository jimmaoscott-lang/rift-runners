# S-166: The Mirror Shoals words (igh, oa, ow, ou)

Written and tested by Claude (December 11, 2026) on a scratch copy of the Studio at c5ed3b8. Nothing was pushed to the Studio.

## What it adds
- **Level W4-L2, The Mirror Shoals**, after Saltglass Shore in World 4. 59 real words (igh 13, oa 15, ow 15, ou 16) and 22 runes (igh 8, oa 7, ou 7; no ow runes: a made-up ow word has no single right sound). Rune rate 0.28. Word list: `tools/studio-tests/w4l2_list.py` (0 flags in the classroom-safe check); `w4l2-words.ts` is the same rows, for reference.
- **Rule cards** for the four teams (exact text in `level1.ts.edits.txt`, audio ids `rule.igh.v1`, `rule.oa.v1`, `rule.ow.v1`, `rule.ou.v1`). The ow card teaches the flex: try long o, and if it is not a word you know, try ow.
- **Each word carries `vowelSound`:** igh says long i (`i_e`), oa long o (`o_e`), ou the ow of cow (`ow_cow`), ow either `o_e` (show, low, grow, slow, throw, snow, bowl, own) or `ow_cow` (how, now, down, town, brown, crown, crowd). The team tile plays that sound; speech checking wants that sound; the sound card shows /ow/ with "down" or /ō/ with "snow".
- A final `se` tile says /s/ (house, mouse). New sound key `ow_cow` (clip comes in S-167).
- Voice Check rows, lock colors and Spanish rule tips for the four teams; Spanish glosses for all 59 words; three caption-only story lines (open, victory, defeat) on pictures already in the game.
- **Stand-in battle:** the level copies Saltglass Shore's map, towers, waves and health until S-168 (map) and S-170 (waves). Start crystals 580.

## Files (copy exactly; each FIND appears once)
| File | Edits |
|---|---|
| `speech.ts.edits.txt` | 11 |
| `level1.ts.edits.txt` | 7 (edit 4 holds the word rows) |
| `ellSpanish.ts.edits.txt` | 3 |
| `SoundRuleModal.tsx.edits.txt`, `audio.ts.edits.txt` | 2 each |
| `BattleHUD.tsx.edits.txt`, `QuickVoiceCheckModal.tsx.edits.txt`, `sprites.ts.edits.txt` | 1 each |
| `S-166.patch` | reference diff |
| `s166.test.ts` | Claude's test, not copied into the Studio |

## Tests
- Lint and build pass. `s166.test.ts` 7 of 7 (run with `WORDS_TS=studio-code/S-166/w4l2-words.ts`), also after S-167, S-169 and S-170.
- Mic fixtures (all four saved sets) score exactly the same before and after the speech edits: plain 462 right, Spanish 460 right.
- No earlier word gains a new pattern from the new pattern finder.

## Not tested
- Real voices on the new teams (no saved mic tries say /ow/ yet). Mr. Scott's 10-word mic check at stage 8 covers it.
