# S-130: teacher note behind the teacher lock, neutral support names, tap check counts (prewritten code)

Made and tested on **Studio commit c679c9e** (S-128 and S-129 in place). If a FIND text in an edits file is not in the current file, stop and tell Mr. Scott.

## What it does, in plain words

- **Results screen.** The support box ("Accommodation Snapshot (Teacher / IEP Note)") shows only in Teacher Mode, renamed "Support Snapshot (teacher note)". A student sees only a small "Teacher note" button (lock icon). It opens Settings, where the teacher enters the code; after closing Settings the box and Copy Teacher Note are there. Students could not open Settings from the results screen before, so without this button a teacher would have had to turn on Teacher Mode before the battle.
- **Settings.** The "Teacher Progress & Accommodation Snapshot" section shows only in Teacher Mode, renamed "Teacher Progress & Support Snapshot", with "for IEP, ARD or LPAC notes". "Active ELL supports: N" becomes "Spanish help on: N of 5"; a recent battle row says "Spanish help: N" in place of "ELL: N". One student line in Quick Sound Check now says "save a voice fit for your accent or speech" in place of "speech accommodation".
- **Support names** (teacher views and notes): Spanish voice fit, Slow Blend, Spanish word meanings, Spanish sound tips, Spanish captions. The saved field is still called `ellSupports` so older saves load.
- **Counts.** Two new counts are saved with each battle: sound checks asked and answered right (from S-128), and words the Spanish voice fit accepted. The old "Voice-fit matches" is split into "Words accepted with the Spanish voice fit" and "Words accepted with a personal voice fit". A Spanish voice fit word counts only when the same Azure reply misses with the fit off, or for the s-blend extra e ("espot"), so the count shows what the fit changed.
- **Note wording.** Every teacher note (battle, placement, progress) says "Spanish help on (emergent bilingual supports): ..." and ends with "Caution: speech checking can mishear accents. Use these counts with other classroom evidence." A battle with sound checks adds one line explaining them. The progress note lists sound checks per recent battle.
- Speech scoring is unchanged. Only a new flag (`usedSpanishFit`) rides along on a match.

## Files

| File here | Goes to (in the Studio) | Edits |
|---|---|---|
| `speech.ts.edits.txt` | `src/lib/speech.ts` | 4: the flag, the fit-off rescore, the two match results |
| `metrics.ts.edits.txt` | `src/lib/metrics.ts` | 9: names, counts, `formatSupportUse`, three note formatters |
| `RuneForgePanel.tsx.edits.txt` | `src/components/RuneForgePanel.tsx` | 3: count Spanish voice fit words |
| `App.tsx.edits.txt` | `src/App.tsx` | 3: empty stats, saved battle counts, `teacherMode` to ResultsScreen |
| `ResultsScreen.tsx.edits.txt` | `src/components/ResultsScreen.tsx` | 8: Teacher Mode box, Teacher note button, shared count list |
| `SettingsModal.tsx.edits.txt` | `src/components/SettingsModal.tsx` | 5: Teacher Mode section, names, one student line |
| `S-130.patch` | (reference only) | All of the above as one diff on c679c9e |
| `test_teacherNote.mts` | (Claude's test) | 18 checks; copy to the Studio root and run with tsx |

## What was tested (scratch copy of c679c9e)

- `npm run lint` and the build pass.
- `test_teacherNote.mts`: 18 of 18. Names and order, the count list, every note line, the caution line last, the sound check line only when there were sound checks, older saves (no new fields) still print, no "ELL", "L1", "Glosses" or "Voice-fit matches" in any note.
- Speech unchanged: `mic_eval.mts` on all fixtures gives the same calls as c679c9e in plain and Spanish modes (462 and 460 right); `s128_tapcheck_replay.mts` still 16 of 517.
- Headless Chrome, `tools/studio-tests/s130_teacher_note.py`, 30 of 30 at 1366 x 768 and 1093 x 614: W2-L1 with the Spanish voice fit, ship said as "chip" gives a sound check, right tap, win. As a student the results screen and Settings show no teacher box, no "IEP", "ELL", "L1", "LPAC", "accommodation" or counts; the Teacher note button is 44 px tall. After the teacher code: Settings shows "Teacher Progress & Support Snapshot" and "Spanish help on: 1 of 5"; Copy Progress Note has the new title, Spanish help line, "Sound checks 1/1 right" and the caution; the results box shows "Sound checks: 1 right of 1"; Copy Teacher Note has every new line. No console errors.

## Not tested

- The "Spanish voice fit" count in a real battle: the saved mic tries have no fit-only pass outside a level that teaches the sound (those become sound checks). Tested by code reading and by the unit checks on the count list.
