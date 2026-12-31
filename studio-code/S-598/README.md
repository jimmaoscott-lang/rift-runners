# S-598: the Spanish voice

Written and tested by Claude (December 31, 2026) on a scratch copy of the Studio at a97bf68 with S-597 in it. Nothing was pushed to the Studio. No look or text on the screen changes.

| File | What it does |
|---|---|
| `spanishSpeech.ts` | New file, goes to `src/lib/spanishSpeech.ts`. Cleans a Spanish line for the voice, and cuts a sound tip into Spanish pieces and English words |
| `audio.ts.edits.txt` | 4 edits in `src/lib/audio.ts`: Spanish text is cleaned before the browser voice gets it, and `speakSequence` can say a Spanish piece |
| `SoundRuleModal.tsx.edits.txt` | 2 edits in `src/components/SoundRuleModal.tsx`: the Escuchar button plays the pieces |

**What was wrong.** The Escuchar button sent the whole tip, English example words included, to the Spanish voice, so "ship" and "rush" were read by Spanish rules. A meaning such as "espalda / atrás" (71 of them) went to the voice with its slash.

**After it.** The Spanish voice reads the Spanish. Each of the 318 English example words plays its own recorded English clip (sheep and cow have none, so the browser's English voice says them). A slash is a short stop. A tip is said a sentence at a time, because some Chrome voices stop after about 15 seconds of one long line; the longest tip was 310 letters, the longest piece is now 121.

**Checked:** `apply_edits_check.py` OK; lint and build; `s598.test.mts` 687 of 687 (no word of any tip is lost); `s598_cards.py` 14 of 14 on the real card, with a stand-in Spanish voice because the test computer has none.
