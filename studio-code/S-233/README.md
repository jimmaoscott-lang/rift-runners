# S-233: Cinder Gate words (W5-L1: ar and or, the first vowels with r)

Written and tested by Claude (December 15, 2026) on a scratch copy of the Studio at d8e5568 (the Dec 15 art bank sync). Nothing was pushed to the Studio.

## What it adds
- **World 5 and its first level.** `WorldId` gains `w5`, `LevelId` gains `w5-l1`. World name: "World 5: The Ashfall Caldera" (the name already in the Studio's `plannedLevels.ts`). W4-L5 now leads to W5-L1. The World 5 tab shows on the title screen with one level, Cinder Gate.
- **The word list:** 60 real words (30 ar, 30 or) and 20 runes (10 ar, 10 or), rune share 0.25. Every row has two tap choices and `vowelSound` equal to its pattern. Builder: `tools/studio-tests/w5l1_list.py`. `w5l1-words.ts` is a reference copy of the rows.
- **Two patterns, `ar` and `or`** (`PATTERN_RULES`): a lock each, a rule card each (`rule.ar.v1`, key word car; `rule.or.v1`, key word corn), Spanish rule tips, lock colours, a voice fit pair (farm and form).
- **Tile sounds** (`tileSoundKey` in `audio.ts`): the ar or or tile plays `snd:ar` or `snd:or`. In these words a final se plays s (horse), a final ve plays v (carve), and ce and ge keep their own clips (force, large).
- **Speech checking** (`speech.ts`): Azure hears ar and or as one sound each. Before this change the vowel check found no vowel in an ar or or word and passed it on the whole-word score alone. Now the ar or or sound is the checked vowel: "for" said for "far" is a miss with the note "expected ar, heard or", and "fur" for "far" is a miss. Only words with the ar or or pattern use the new path.
- **Spanish supports:** 60 word glosses with plain English meanings, two rule tips, three cutscene caption lines.
- **Stand-in battle** until the World batch (S-235 to S-238): W5-L1 copies Barnacle Wreck (W4-L4) for map, tower ground, towers, locked specialties, start crystals, waves and health. Cutscenes are three caption-only stand-ins.

## Already in the Studio, nothing built
Reading pay x1.15 per world past World 3, the kill cap for World 5 (53), intel card audio off in World 5, and five order cards with no scout reports and no Seal on W5-L1 all come from the world number.

## Files (copy exactly; each FIND appears once)
| File | Edits |
|---|---|
| `level1.ts.edits.txt` (src/data/level1.ts) | 7 |
| `speech.ts.edits.txt` (src/lib/speech.ts) | 7 |
| `ellSpanish.ts.edits.txt` (src/data/ellSpanish.ts) | 3 |
| `audio.ts.edits.txt` (src/lib/audio.ts) | 1 |
| `SoundRuleModal.tsx.edits.txt` (src/components/SoundRuleModal.tsx) | 1 |
| `BattleHUD.tsx.edits.txt` (src/components/BattleHUD.tsx) | 1 |
| `QuickVoiceCheckModal.tsx.edits.txt` (src/components/QuickVoiceCheckModal.tsx) | 1 |
| `sprites.ts.edits.txt` (src/game/sprites.ts) | 1 |
| `buildGround.ts.edits.txt` (src/data/buildGround.ts) | 1 |
| `S-233.patch` | reference diff |
| `w5l1-words.ts` | reference copy of the word rows, not a Studio file |
| `s233.test.mts` | Claude's test, not copied into the Studio |

## Tests (scratch copy)
- Lint and build pass. `s233.test.mts` 7 of 7 (`WORDS_TS=studio-code/S-233/w5l1-words.ts`; add `CLIPS=1` after S-234).
- Word checks (`w5l1_list.py`, `word_check.py`): 0 flags on 2,700 words in 41 levels (decodable, classroom-safe).
- All 21 older levels' words are identical before and after. `PATTERN_RULES` only gained ar and or.
- Saved mic tries (4 files, 517 tries, three settings, 1,551 scored): every result identical before and after.
- A made-up Azure answer, "far" heard as "for": a match before the change, a miss after it (vowel swap, expected ar, heard or).
- Edits applied to a pristine d8e5568 equal the tested copy (9 files, 26 edits).
- Browser (`tools/studio-tests/s233_cinder.py`) at 1366 x 768 and 1093 x 614: 6 of 6. The World 5 tab opens Cinder Gate, ar and or locks, a word with three choices, no new console errors, no sideways scroll.
- `s177.test.ts` on this copy misses only `snd:ar` and `snd:or` (S-234 records them). `s201.test.mts` and `s186.test.ts` each fail their "last level" checks, as expected now that a level follows W4-L5.

## Notes
- Five world tabs fit one row at 1093 x 614 (right edge 1035 of 1093). A sixth will need a second look.
- The World 5 tab uses the default colour. World 5's look belongs to AI Studio.
- Until S-234, new words and the ar and or tiles use the computer voice.

## Not tested
- Real voices on ar and or words. No saved mic tries hold these sounds. The code handles Azure sending the sound as one piece or as a vowel plus r. Stage 4 and stage 8 mic play are the check.
- "for" and "or" said quickly inside a sentence. In this level each is read alone.
- Golden plan replays were not rerun: no Lab, engine, tower, creature or older level battle data changed.
