# S-131: Forge score readout in Teacher Mode only; Forge button shows +18 during a sound check (prewritten code)

Made and tested on **Studio commit c679c9e with S-130 applied**. Run S-130 first. If a FIND text is not in the file, stop and tell Mr. Scott.

## What it does

- The grey line under the Forge feedback ("Heard ... · azure: vowel ... [Spanish L1 fit]") shows only in Teacher Mode. Students no longer see Azure's numbers or a label for the Spanish fit.
- While a sound check is open on the first try, the Forge button shows +18 (what a right tap pays). Before, it showed +12. After a wrong tap it shows the help amount (+4), as before.

## Files

| File here | Goes to | Edits |
|---|---|---|
| `RuneForgePanel.tsx.edits.txt` | `src/components/RuneForgePanel.tsx` | 2 |
| `S-131.patch` | (reference only) | Same as one diff on top of S-130 |

## What was tested

- Lint and build pass.
- `tools/studio-tests/s131_forge_check.py`, 16 of 16 at 1366 x 768 and 1093 x 614: as a student the readout is hidden and the button says +18 during the sound check, +4 after a wrong tap; in Teacher Mode the readout shows and the button says +18.
- `s130_teacher_note.py` still 30 of 30 with both prompts applied.
