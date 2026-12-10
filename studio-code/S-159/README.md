# S-159: vowel teams (ee, ea, ai, ay) and World 4 Level 1, Saltglass Shore (words, runes, tiles, tap choices)

Written and tested by Claude (December 10, 2026) on a scratch copy of the Studio at e11ea87. Nothing was pushed to the Studio. First prompt of the W4-L1 Words sitting; S-160 comes next.

## What it adds
- **Four new patterns** the game has never taught: ee and ea (long e), ai and ay (long a). Rule cards (`PATTERN_RULES`), lock colors, voice-check profiles, Spanish tips.
  - Each team tile plays the long vowel clip the game already has (`snd:e_e` or `snd:a_e`), so **no new sound clips** are needed. Every word sets `vowelSound` to `e_e` or `a_e`. A final `se` tile says z (please).
  - Speech: a team word wants long e (`i`) or long a (`eɪ`) from its own pattern (`VOWEL_TEAM_WANT`), never from Azure's dictionary guess. Before this, a rune like zail read with a long i would pass (Azure guessed long i); now it misses. `inferWordPatterns` finds the teams; new floors in `DEFAULT_PATTERN_FLOOR`.
  - Rule lines (new clips in S-160): ee "Two e letters together say long e, the name of the letter e, like in tree." ea "When e and a sit together, they usually say long e, like in sea. You do not hear the a." ai "When a and i sit together, they say long a, like in rain. You do not hear the i." ay "At the end of a word, a and y say long a, like in day."
- **World 4, "The Drowned Coast"**, and its first level, **Saltglass Shore** (`w4-l1`): 60 real words and 20 runes from `docs/WORD-PLAN.md`, tap choices (the required Spanish swap sets included), Spanish glosses with English meanings for all 60 words, three caption-only cutscenes (images reused, no narration: cutscenes are paused). Stormspire Keep now leads to it.
- **Stand-in battle**: the level borrows The Silver Crown's map, waves and health, and Stormspire Keep's towers, until S-161 to S-164 (the same way S-120 did). World 4 looks on the title page (world tab color and the rest) are AI Studio's in S-163.

## Files (copy exactly; each FIND appears once)
| File | Edits |
|---|---|
| `level1.ts.edits.txt` | 7: WorldId and LevelId, the four rule cards, Stormspire Keep's next level, the words, cutscenes and level (after `W3_LEVEL6.balance`), LEVELS, LEVEL_ORDER, WORLDS and WORLD_ORDER |
| `speech.ts.edits.txt` | 5 |
| `audio.ts.edits.txt` | 1 (tileSoundKey) |
| `ellSpanish.ts.edits.txt` | 3 (Spanish tips, 60 glosses, 3 caption lines) |
| `BattleHUD.tsx.edits.txt`, `QuickVoiceCheckModal.tsx.edits.txt`, `SoundRuleModal.tsx.edits.txt`, `sprites.ts.edits.txt` | 1 each |
| `w4l1-words.ts` | the word rows (the same rows are inside the level1 edit; for reading) |
| `S-159.patch` | the whole change as a diff, for reference |
| `s159.test.ts` | Claude's test, not copied into the Studio |

The word rows were written by `tools/studio-tests/w4l1_list.py`, nothing typed by hand.

## Tests (scratch copy)
- Lint and build pass. Applying the edits to e11ea87 gives the tested files byte for byte.
- `w4l1_list.py` (planned-level mode, every planned level after it included): **0 flags** in `word_check.py` (2,701 words). One choice was changed after the first run (speak: speck sounds like a blocked word; now spoke). 172 new clips: 56 words, 61 choices, 20 runes, 35 rune choices (IPA in `docs/drafts/w4l1-word-ipa.json`).
- Word dump: the built `w4-l1` equals Claude's list word for word; every World 1 to 3 level's word data is identical before and after.
- `s159.test.ts`: 7 of 7 (level and world wiring; team tile is the target and vowelSound matches; rule cards; every tile of every word has a sound clip, please ends in z; old words infer no new pattern; long e and long a pass, the short vowel misses, a rune read with Azure's wrong vowel misses; Spanish and glosses present).
- Saved mic tries (4 fixture files, 517 tries, plain, grace and Spanish modes): every outcome identical to e11ea87.
- Browser (with S-160 to S-164): Saltglass Shore opens from the World 4 tab, the lock bar shows ee, ea, ai and ay.

## Not tested
- The sound of any new word (clips come in S-160), a real mic on the new vowels, a Chromebook.
