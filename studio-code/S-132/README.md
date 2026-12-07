# S-132: neutral miss wording and a Spanish line under the Forge feedback (prewritten code)

Made and tested on **Studio commit 08c2f1a** (S-130 and S-131 in place). If a FIND text in the edits file is not in the current file, stop and tell Mr. Scott.

## What it does, in plain words

- **Two English lines change.** After a first spoken miss the Forge said "Let's check the "sh" sound, then read it again." It now says "The mic heard something different. Check the "sh" sound, then read it again." When the mic hears nothing it said "Press SAY IT and read it clearly." It now says "Press SAY IT and try again." Both are true whether the student misread or the mic misheard, so neither blames the student. The sound to check is still named, so the decoding coaching is the same.
- **A Spanish line under the feedback.** When Spanish captions are on, eleven Forge coaching lines get a Spanish line under them (miss coaching, the reveal after a second miss, the sound check line, the mic and checker lines, the Tap mode line). The Spanish says "the marked part of the word" in place of naming the sound, so no sound name is translated. Button names stay as they look on screen (Forge, SAY IT). Lines not on the list (praise lines, "Opening mic...") get no Spanish line.
- The Spanish line is 11 px, the same size as the English feedback, tagged `lang="es"` so screen tools read it as Spanish.
- Nothing else changes: speech scoring, crystals, the sound check, Tap only mode, the rule card.

## Decision recorded (Claude, Dec 7)

The review's item 5 also asked to "offer tap after two spoken tries with the same reward." Not built: in speak mode the three sound choices already show from the start (Speak First is 0 by default), the sound check already covers accent cases on the taught sound at full pay, and paying full after two misses would pay for misses. Recorded in DESIGN.md section 8.

## Files

| File here | Goes to (in the Studio) | What |
|---|---|---|
| `forgeSpanish.ts` | `src/lib/forgeSpanish.ts` (new) | The eleven English line patterns and their Spanish lines |
| `RuneForgePanel.tsx.edits.txt` | `src/components/RuneForgePanel.tsx` | 4 edits: import, two English lines, the Spanish line under the feedback |
| `S-132.patch` | (reference only) | All of the above as one diff on 08c2f1a |
| `test_forgeSpanish.mts` | (Claude's test) | 37 checks; copy to the Studio root and run with tsx |

## What was tested (scratch copy of 08c2f1a)

- `npm run lint` and the build pass. The edits file applied to 08c2f1a gives the tested file byte for byte.
- `test_forgeSpanish.mts`: 37 of 37. Every line maps (including silent e, soft c, vowel and tch variants), praise lines map to nothing, the old wording is gone from the panel, no dashes or labels in the Spanish.
- Headless Chrome, `tools/studio-tests/s132_forge_spanish.py`, 22 of 22 at 1366 x 768 and 1093 x 614, W2-L1 with the saved ship-said-chip reply: captions on, first miss shows the new English line and its Spanish line, SAY IT and Forge stay on screen, second miss shows "Listen to the word..." and its Spanish line; captions off, English only; captions and voice fit on, the sound check line shows its Spanish line. No console errors.

## Not tested

- The Spanish wording by a Spanish speaker. All eleven lines join the Spanish teacher's review (`docs/spanish-review/New lines Dec 7.md`).
- Audio: the Spanish line is text only, like the other Forge captions.
