# S-175: Siren Reef words (oi, oy, aw, au, silent k and w)

Written and tested by Claude (December 12, 2026) on a scratch copy of the Studio at f1bfa47 (S-171 to S-174 synced). Nothing was pushed to the Studio.

## What it adds
- **Level W4-L3, Siren Reef**, after The Mirror Shoals in World 4. 59 real words (oi 14, oy 6, aw 17, au 11, kn and wr 11) and 23 runes (oi 6, oy 6, aw 6, au 5; no kn or wr runes). Rune rate 0.30. Word list: `tools/studio-tests/w4l3_list.py` (0 flags in the classroom-safe check); `w4l3-words.ts` is the same rows, for reference.
- **Rule cards** for oi, oy, aw, au and kn/wr (exact text in `level1.ts.edits.txt`, audio ids `rule.oi.v1`, `rule.oy.v1`, `rule.aw.v1`, `rule.au.v1`, `rule.kn_wr.v1`). The oi/oy and aw/au cards teach where each spelling goes (oy and aw at the end of a word).
- **Sounds:** oi and oy want /ɔɪ/; aw and au want /ɔ/ (the cot vowel /ɑ/ is also accepted, as before). The team tile plays the new sound keys `oi` and `aw` (clips come in S-176; until then the computer voice). A final se tile says /z/ (noise, pause, cause, clause), a final ce tile says /s/ (choice, voice, sauce).
- **kn and wr words** (pattern `kn_wr`): the target tile is kn or wr, which plays /n/ or /r/. Each word's `vowelSound` says its vowel (know long o, knee and kneel long e, knight and write long i; the rest short), and speech checking follows it.
- Voice Check rows (coin/cone, toy/toe, saw/say, haul/howl), lock colors, Spanish rule tips, Spanish glosses for all 59 words, and three caption-only story lines (open, victory, defeat) on pictures already in the game.
- **Stand-in battle:** the level copies The Mirror Shoals' map, towers, waves and health until the World sitting (map, Tide Mortar, Siren, Tide Runner, waves). Start crystals 580.

## Files (copy exactly; each FIND appears once)
| File | Edits |
|---|---|
| `level1.ts.edits.txt` | 7 (edit 4 holds the word rows) |
| `speech.ts.edits.txt` | 5 |
| `ellSpanish.ts.edits.txt` | 3 |
| `audio.ts.edits.txt` | 2 |
| `SoundRuleModal.tsx.edits.txt`, `BattleHUD.tsx.edits.txt`, `QuickVoiceCheckModal.tsx.edits.txt`, `sprites.ts.edits.txt` | 1 each |
| `S-175.patch` | reference diff |
| `s175.test.ts` | Claude's test, not copied into the Studio |

## Tests
- Lint and build pass. `s175.test.ts` 7 of 7 (run with `WORDS_TS=studio-code/S-175/w4l3-words.ts`; add `CLIPS=1` after S-176 to require the snd:oi and snd:aw clips).
- Mic fixtures (all four saved sets) score exactly the same before and after the speech edits: plain 462 right, Spanish 460 right.
- The built game loads to the title screen at 1366 x 768 and 1093 x 614.

## Not tested
- Real voices on the new sounds (no saved mic tries say /ɔɪ/ yet). Mr. Scott's 10-word mic check at stage 8 covers it.
