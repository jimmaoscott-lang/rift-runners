# S-326: Storm Gantry reading code

Written and tested by Claude (Dec 20, 2026) on a scratch copy of the Studio. Base: Studio 8e2a4af. Nothing a student sees changes until S-327 adds the words.

## What it adds
- **Two new patterns with syllable tiles:** `multi3` (long words of three or four parts: fan | tas | tic, hel | i | cop | ter) and `v_v` (two vowels that split: li | on). Each tile plays its own `syl:` clip. A long word shows a split mark before every part after the first.
- **Parts said as in the word** (`PART_SOUNDS` in audio.ts): a vowel alone in the middle of a long word plays a soft clip (`syl:i_soft` in animal, capital, family, president, navigate, helicopter; `syl:e_soft` in enemy, benefit and telescope; `syl:u_soft` in document; `syl:o_soft` in violin and pioneer; `syl:a_soft` at the end of idea), and the "ee" i plays `syl:di_ee` (radio, studio, audio). Every other part plays its clip as spelled. The list names only Storm Gantry words, so no older word changes.
- **Two rule cards** (`rule.multi3.v1`, `rule.v_v.v1`), with lock colors and Spanish tips (draft lines for the Spanish teacher review):
  - Long words: "A long word? Find the vowels. Split the word into parts with the rules you know. Read each part, then put them together: fan, tas, tic, fantastic. A vowel alone in the middle can be soft and quick: an, i, mal, animal."
  - Two vowels: "Two vowels side by side that are not a team? Split between them. The first vowel is long: li, on, lion. In a long word, i before a vowel can say ee: ra, di, o, radio."
- **Speech checking** (`scoreMultiPartWord` in speech.ts): the S-287 two-part check extended to any number of parts. The sounds are split between each pair of vowels; every part must be heard (its consonants, or its vowel when it has none); a final vowel that is not relaxed must be heard; relaxed vowels inside are not judged. So "fantas" misses for fantastic and a natural "animal" passes. For two vowels that split, the second vowel must be heard, so "line" misses for lion and "quite" misses for quiet. **fuel, cruel, duel and poem:** a one-beat reading ("fyool", "pome") is correct, so their second vowel is not judged on its own (`ONE_BEAT_OK_WORDS`); "few" for fuel still misses.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `audio.ts.edits.txt` | src/lib/audio.ts, 2 blocks |
| `speech.ts.edits.txt` | src/lib/speech.ts, 3 blocks |
| `level1.ts.edits.txt` | src/data/level1.ts, 1 block |
| `RuneForgePanel.tsx.edits.txt` | src/components/RuneForgePanel.tsx, 2 blocks |
| `SoundRuleModal.tsx.edits.txt` | src/components/SoundRuleModal.tsx, 2 blocks |
| `BattleHUD.tsx.edits.txt` | src/components/BattleHUD.tsx, 1 block |
| `ellSpanish.ts.edits.txt` | src/data/ellSpanish.ts, 1 block |

Do not copy `S-326.patch` or `s326.test.mts`.

## Tests (scratch copy)
- Lint passes. The edit files applied to 8e2a4af give exactly the tested files.
- `s326.test.mts` 9 of 9: tiles and soft parts; split marks; rule cards; every built level's 1,697 words, tile sounds and speech keys unchanged; long words pass and miss; two vowels pass and miss; one beat for fuel, cruel, duel, poem; grace mode.
- Mic replay of every saved try (4 fixture sets, plain, grace and Spanish modes): 1,551 lines, 0 changed.
- Not tested: a real mic on a long word. No saved tries of these words exist, so Mr. Scott's stage 8 play is the first real check.
