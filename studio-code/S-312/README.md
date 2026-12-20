# S-312: Cloud Deck reading code

Written and tested by Claude (Dec 20, 2026) on a scratch copy of the Studio. Base: Studio db307c4. Nothing a student sees changes until S-313 adds the words.

## What it adds
- **Two new patterns with syllable tiles:** `cle` (consonant-le: can | dle, ta | ble) and `vcccv` (three consonants in the middle: hun | dred). Each tile plays its own `syl:` clip, as on Skyport Docks and Hangar Nine. The split mark sits before the second tile.
- **Two rule cards** (`rule.cle.v1`, `rule.vcccv.v1`), with lock colors and Spanish tips (draft lines for the Spanish teacher review):
  - Consonant-le: "A consonant and le at the end? Count back three letters and split there. If the first part ends in a vowel, the vowel is long: ta, ble, table. If it ends in a consonant, the vowel is short: can, dle, candle."
  - Three consonants: "Three consonants in the middle? Two of them stay together. Split so they stay in one part: hun, dred, hundred."
- **Speech checking** (`scoreTwoSyllableWord` in speech.ts): both new patterns are two-part words (both parts must be heard; relaxed vowels pass, as S-287 set). A `vcccv` word that ends in a vowel (empty, angry, entry) uses the S-302 end-vowel rule. A consonant-le word splits before the consonant of the le part, and that part counts only as well as its final l is heard. So "can" alone misses for candle, "lit" misses for little, and a plain "candl" passes. The le part's weak vowel is relaxed.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `audio.ts.edits.txt` | src/lib/audio.ts, 1 block |
| `speech.ts.edits.txt` | src/lib/speech.ts, 4 blocks |
| `level1.ts.edits.txt` | src/data/level1.ts, 1 block |
| `BattleHUD.tsx.edits.txt` | src/components/BattleHUD.tsx, 1 block |
| `ellSpanish.ts.edits.txt` | src/data/ellSpanish.ts, 1 block |

Do not copy `S-312.patch` or `s312.test.mts`.

## Tests (scratch copy)
- Lint and build pass. The edit files applied to db307c4 give exactly the tested files.
- `s312.test.mts` 7 of 7: tiles and rule cards; every built level's words unchanged; consonant-le passes and misses; three-consonant words; every older two-part word scores the same.
- Mic replay of every saved try (4 fixture sets, plain, grace and Spanish modes): 1,551 lines, 0 changed.
- Not tested: a real mic on an le word. No saved tries of le words exist yet, so Mr. Scott's stage 8 play is the first real check.
