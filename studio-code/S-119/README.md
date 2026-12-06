# S-119: silent e hint, the z sound, the Boss label and the six card grid

Written and tested by Claude on Studio commit 82d82d1 (December 6, 2026). Prompt S-119 tells AI Studio to copy this code exactly.

| File here | Goes to | How |
|---|---|---|
| `RuneForgePanel-hintSoundPhrase.ts` | `src/components/RuneForgePanel.tsx` | Replace the whole function `hintSoundPhrase` with the one in this file. One line is new (the `silent e` line). |
| `audio-tileSoundKey.ts` | `src/lib/audio.ts` | Part 1: add the constant `VOICED_S_E_WORDS` (and its comment line) directly above the function `normalizeTileSound`. Part 2: replace the whole function `tileSoundKey` with the one in this file. One block is new (the one that returns `'z'`). |
| `TitleScreen-suggestion.tsx` | `src/components/TitleScreen.tsx` | A tested suggestion. It lists five small changes with the exact code. AI Studio may adjust the look (spacing, text size). The three behaviours must stay: Boss only for ids in `BOSS_LEVEL_IDS`, short lock labels on cards that are not boss cards, and six cards in one row when a world has six or more levels. |
| `S-119.patch` | all three files | Reference only. The same changes as a unified diff against 82d82d1. `git apply` works on a clean 82d82d1 checkout. |

The first two files are logic. Copy them exactly, do not retype or reorder them. If a function in the Studio no longer looks like the "before" version (the Studio has changed since 82d82d1), stop and tell Mr. Scott.

## What Claude tested (all on a private copy of 82d82d1 with these changes)

- `npm run lint`: passes. `npm run build` with `VITE_BASE_PATH=/rift-runners-studio/`: passes.
- `tools/studio-tests/w3boss_tilekeys.py`: 84 entries (61 words and 23 runes of the World 3 boss list), 0 differences from the expected clip keys.
- The 12 clip key lines in the prompt (use, fuse, these, rose, rise, chose, base, prize, make, rule, throne, scale): all 12 match exactly.
- Every word and rune in every level (415 entries) run through the old and the new `tileSoundKey`: only 4 entries change, and they are the intended ones: chose (World 3 Level 2), and fuse, use, these (World 3 Level 3). Each now plays `snd:z` for the s tile.
- In headless Chrome at 1366 x 768 and 1093 x 614: Slow blend and the Forge tile taps on chose (Level 2) play ch, long o, z. Use (Level 3) plays u_e, z.
- Miss hint: "make" (Level 1), chose (Level 2), use and rule (Level 3) all show "Look at the silent e, then try again." Level 4 hints still read `"ng" sound` and `"ll" sound`. The speak mode hint line comes from the same function (checked in the code; headless Chrome cannot use the microphone).
- Title screen at 1366 x 768 and 1093 x 614: World 1 and World 2 cards unchanged, Boss only on Level 5 of each. In World 3 (five levels before S-120) The Silver Crown no longer says Boss and reads "c · g · str · i o". After S-120 (six levels) the sixth card reads "Boss · All 4" and the six cards fit in one row.

## One thing the first version of the prompt got wrong, found by testing

The prompt said to shrink the small lock label text if six cards clipped. In the test the lock labels fit. The text that clipped was the level name: with six cards in one row, "Dawnbreak Terrace" at the normal size was 7 pixels too wide and showed "Dawnbreak Terra...". The fix (CHANGE 5 in `TitleScreen-suggestion.tsx`) uses a slightly smaller name text only in worlds with six or more levels. After the fix, no card label is cut off at either size.

## Cannot be tested here

Headless Chrome cannot hear audio. Mr. Scott should listen to the s tile in rose, rise, chose and use (it should say z) and to Slow blend on base (it should still end with s).
