# S-602: voice fits that only stretch one sound

Written and tested by Claude (January 1, 2027) on a scratch copy of the Studio at e997567 with S-601 in it. Nothing was pushed to the Studio.

| File | What it does |
|---|---|
| `voiceFits.ts` | New file, goes to `src/lib/voiceFits.ts`. All the rules |
| `QuickVoiceCheckModal.tsx` | The whole file. Replaces `src/components/QuickVoiceCheckModal.tsx` |
| `speech.ts.edits.txt` | 18 edits. The old voice fits come out of the grading; one new fit may forgive one close sound |
| `SettingsModal.tsx.edits.txt` | 11 edits. The teacher's list and tester follow the new rules |
| `RuneForgePanel.tsx`, `metrics.ts`, `App.tsx`, `ResultsScreen.tsx`, `RiftScanScreen.tsx` `.edits.txt` | 4, 3, 2, 1 and 1 edits |

**The rules (Mr. Scott, December 31).** A student may save a voice fit when one sound is off, the two sounds are close (30 pairs, such as sh for ch), every other sound is right, and the student reads it the same way three times in a row. A wrong word can never be saved. A fit never turns a game word into a rude word. Only one fit counts in a reading. Easier grading for a soft voice works the same way, for one lesson sound. Fits belong to the student code. The Rift Scan counts only the fits a teacher approved. The old voice fits are cleared.

**The screen** names the part that was off. It no longer says it heard a word, because the speech checker usually repeats the word it was told to expect.

**Checked:** `apply_edits_check.py` OK; lint and build; `s602.test.mts` 26 of 26 on 1,485 game words (every allowed swap; a second wrong sound never passes; 25,681 rude readings with all 30 fits on, none pass); `s602_play.py` fits 16 of 16 at 1366 x 768, 1093 x 614 and 1093 x 500, forge 3 of 3; `s600_play.py` 19 of 19; `s599_ready.py` seal and scan 7 of 7. **Not tested:** real voices and real accents. The answers of the speech checker were made up.
