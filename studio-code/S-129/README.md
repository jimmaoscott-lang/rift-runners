# S-129: first-launch language question and the neutral "Spanish help" name (prewritten logic)

Made and tested on **Studio commit f9aa406 with S-128 applied**. Run S-128 first. If a FIND text in the edits file is not in the current file, stop and tell Mr. Scott.

## What it does, in plain words

- A new setting, `languageAsked`, saved on the device. It starts false, so every student sees the question once, including on devices that already have progress (no one was asked before).
- `src/lib/languageQuestion.ts` holds the exact words of the question and buttons, the neutral preset name, and what each answer does:
  - **Yes** turns on the Spanish help preset: all five switches (Spanish meanings, Spanish voice fit, Slow Blend, Spanish sound tips, Spanish captions), the same as the old "Turn All On" button. Each switch can still be turned off on its own.
  - **No thanks**, or closing the question, changes nothing else. A switch a teacher already turned on stays on.
  - Either way the question is not asked again on that device.
- The question card, its speaker buttons and the label renames are AI Studio's work (the look). This folder has only the logic.

## Files

| File here | Goes to (in the Studio) | What it is |
|---|---|---|
| `languageQuestion.ts` | `src/lib/languageQuestion.ts` (new file, copy whole) | Question text, preset name, `shouldAskLanguage`, `applyLanguageAnswer` |
| `metrics.ts.edits.txt` | `src/lib/metrics.ts` | 2 edits: the `languageAsked` field and its default |
| `S-129.patch` | (reference only) | The metrics.ts change as one diff (on top of S-128) |
| `test_languageQuestion.mts` | (Claude's test) | 11 checks, run with tsx |

## What was tested (scratch copy of f9aa406 plus S-128)

- `npm run lint` and the build pass.
- `test_languageQuestion.mts`: 11 of 11 pass. A new device is asked; Yes turns on exactly the five switches and nothing else; No and close leave a teacher's switches on; an older save without the field is asked once and keeps its settings; the answer survives a save and reload.
