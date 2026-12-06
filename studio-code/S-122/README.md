# S-122: Teacher can change the teacher code, prewritten and tested code

Written and tested by Claude on Studio commit 82d82d1 (December 6, 2026) with S-121 already applied, in a private copy. Prompt S-122 tells AI Studio to copy the rule file exactly. AI Studio keeps the look of the form.

## What is in this folder

| File here | Goes to | Kind | What it does |
|---|---|---|---|
| `teacherCode.ts` | `src/lib/teacherCode.ts` (a NEW file) | LOGIC, copy exactly, whole file | `STARTING_TEACHER_CODE`, `checkTeacherCodeChange(savedCode, currentEntry, newEntry, newEntryAgain)` returning `{ ok: true, code }` or `{ ok: false, message }` with the five messages in order, `builderCodeAllowed(savedCode)`, `unlockResult(savedCode, entry, builderCode)`, `usesStartingCode(savedCode)`, and the exact message texts. It has no imports. It never saves, sends, logs or shows a code. |
| `SettingsModal.tsx.edits.txt` (6 edits) | `src/components/SettingsModal.tsx` | form is ON-SCREEN (tested starting point); the calls to `teacherCode.ts` are LOGIC | The import, the state, the reset effect, the new form, the Turn off reset, and the unlock handler. These edits are written for the file as it is after S-121. |
| `S-122.patch` | `SettingsModal.tsx` and the new file | reference only | The whole change as a unified diff on top of S-121 (`S-121.patch` first). Both apply cleanly with `git apply` to a clean 82d82d1. |
| `teacher_code_rule_test.mts`, `s122_check.py` | not for the Studio | Claude's tests | See below |

Claude checked by script that applying the six edits to the Studio file after S-121 gives exactly the file Claude tested. If a FIND text is not in the file, stop and tell Mr. Scott.

## What Claude tested

- `teacher_code_rule_test.mts` (node with tsx, no browser): 62 of 62 pass. It covers the exact text of the five messages, the order of the checks (a wrong current code beats a bad new code, and so on), capital letters (`Rift2026` is not the starting code but `RIFT2026` is a valid new code; the current code must match capitals), spaces inside and around a new code, 3, 4, 20 and 21 characters, symbols, an empty new code, an empty, missing or null saved code (all act as the starting code), a current entry with a trailing space, a custom code replaced by another, the Builder code on a starting-code device and on a custom-code device, and the unlock decision.
- `npm run lint` and `npm run build` with `VITE_BASE_PATH=/rift-runners-studio/`: pass.
- `s122_check.py` in headless Chrome at 1366 x 768 and at 1093 x 614: 63 of 63 checks pass at both sizes.
  - The form: three empty password boxes (type, empty, `maxLength` 20, `autocomplete` off), the placeholder, "Show codes" switches all three to text and back, the help line, the forgotten-code note, the amber reminder, no mention of the Builder code on screen, the old one-box form is gone.
  - All five errors, each with its exact text and in red, fields not cleared, nothing saved.
  - Success: green text, fields cleared, "Show codes" off, still in Teacher Mode, amber line gone, no `fetch`, XHR, beacon, WebSocket or EventSource call during the change.
  - Storage: the new code appears once, in the one saved settings blob, and nowhere else; the starting code is not stored; nothing in session storage; no console message contains a code; the Progress Note holds no code.
  - Reload: the starting code no longer unlocks ("That code did not work."), wrong capitals do not unlock, the new code unlocks and still works after a second reload, and a second change from a custom code works.
  - Builder code: with a custom code, typing it shows "That code did not work." and opens nothing; with the starting code it still opens Builder Mode (and the form and amber line show there).
  - A saved code that is not 4 to 20 letters or numbers falls back to `rift2026` (existing `loadProgress` check, untouched).
  - "Turn off" and then unlock again: the form starts empty with no message.
  - Layout: at 1093 x 614 the three boxes and the button sit inside the Settings panel width and the Change code button scrolls fully into view (screenshots looked right). No console or page errors.
- The Teacher Note and Progress Note are built from the reading supports list and never read `teacherCode`. In the whole Studio source `teacherCode` appears only in `metrics.ts` (type, default, the load check), `SettingsModal.tsx` and the new file.

## What Claude could not test

- Chrome's own settings pages. The forgotten-code note names a menu path ("Settings, Privacy and security, Site settings, View permissions and data stored across sites") that Claude wrote from memory. Mr. Scott should check on a Chromebook that the words match Chrome's menu.

## What Claude changed from the first draft of the prompt, and why

1. The rules are now a small separate file, `src/lib/teacherCode.ts`, instead of being written inside the form. That is what made the full test possible. The prompt's five messages, their order and their text are unchanged.
2. The "Current teacher code" entry is trimmed before it is compared (the unlock box already trims). The new code is never trimmed, so a code with a space in it gets the "Use 4 to 20 letters or numbers" message.
3. The unlock handler now asks `unlockResult()` instead of comparing by hand. Behavior is as the prompt says: the Builder code is accepted only while the saved code is the starting code (or empty). The old handler checked the Builder code first, with no condition.
4. The reset when Teacher Mode turns off is an effect on `teacherMode` (so it also runs when the mode ends any other way), and the Turn off button resets the same fields. The third box and the Show codes checkbox are included in both.
5. `useEffect` is added to the React import in `SettingsModal.tsx`.
6. The Builder Mode check passes: Builder Mode also shows the Teacher code panel and the amber line, because the panel sits inside the existing `teacherMode` block (Builder Mode sets Teacher Mode too).
7. If a teacher changes the code while in Builder Mode, Builder Mode stays on for that session (the prompt says the teacher stays in Teacher Mode). The Builder code stops working at the next unlock.
8. The "Teacher Note" is on the end-of-level screen, the "Copy Progress Note" button is in Settings. Neither contains a code (checked in the source and by clipboard test of the Progress Note).

Line numbers in the prompt were right (form about 1291 to 1346, unlock handler about 1362 to 1390, state near line 124 before S-121; about 50 lines further down after S-121).

## How to re-run Claude's tests (not needed by AI Studio)

```
<studio>/node_modules/.bin/tsx teacher_code_rule_test.mts          # uses teacherCode.ts in this folder
python3 -I s122_check.py http://localhost:PORT/rift-runners-studio/ 1366 768
python3 -I s122_check.py http://localhost:PORT/rift-runners-studio/ 1093 614
```
