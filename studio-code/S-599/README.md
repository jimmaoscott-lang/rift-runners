# S-599: Get ready, and the mic opens only on a tap

Written and tested by Claude (December 31, 2026) on a scratch copy of the Studio at 70e13b2. Nothing was pushed to the Studio.

| File | Edits | What it does |
|---|---|---|
| `speech.ts.edits.txt` | 1 | Takes out `prepareMic`, the only code that opened the mic without a tap |
| `PhraseCard.tsx`, `StoryCard.tsx`, `PassageCard.tsx` `.edits.txt` | 4, 6, 6 | The card no longer opens the mic. The button says GET READY... until the mic is on |
| `RiftSealScreen.tsx.edits.txt` | 4 | The same on the Rift Seal, with a Spanish line |
| `RiftScanScreen.tsx.edits.txt` | 2 | The same on the Rift Scan stories |

**Why.** Since S-463 and S-510 the mic opened when a reading card appeared, so its light, or Chrome's question, could come before the student chose to speak. The fix that keeps the first word (nothing after the opening is thrown away) stays.

**Checked:** `apply_edits_check.py` OK; lint and build; `tools/studio-tests/s599/s599_ready.py` with a stand-in mic that takes 0.8 seconds to open, on a phrase, a story, a passage, the Seal and a Scan story: 7 of 7 each. The mic is shut until the tap, Get ready shows, and the recording begins no later than the moment the card says to read. The build before fails the first check. **Not tested:** a real mic, how long a Chromebook takes to open it.
