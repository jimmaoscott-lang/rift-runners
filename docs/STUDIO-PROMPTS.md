# AI Studio Prompts

Claude writes each prompt. Mr. Scott copies everything inside the prompt box into Google AI Studio (the `rift-runners-studio` app), lets it build, plays the change, and syncs to GitHub after the last prompt of the batch (or right away when a prompt says "Sync now"). The next Claude chat tests it against the "Done when" list. Rules for writing prompts are in `CLAUDE.md` ("Writing AI Studio prompts").

Newest at the top.

**Ready:** S-599, then S-600, one sync. S-588 to S-598 are built and tested. S-93, S-118, S-132, S-133, S-185, S-535 to S-537 and S-570 are cancelled; never run them.

S-478 to S-508, S-510, S-511, S-515 to S-529, S-531 to S-534, S-538 to S-541, S-550 to S-569, S-571 to S-587 are built and tested (S-487, S-509, S-512 to S-514, S-530 and S-535 to S-537 are cancelled). Do not run them again.

S-447 to S-477 are built and tested. Do not run them again. Finished prompts are in the [archive](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md).

---

## Template

```
S-##: <title>
Status: ready | sent | built | tested
Goes with: CHECKLIST step, test report problem number

PASTE INTO AI STUDIO:
<the prompt>

CLAUDE TESTS AFTER:
<what Claude checks in the next session>
```

---

# Batch: the mic (S-599, S-600), one sync

**Order:** first the new Sheet script ([steps](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/TEACHER-SHEET-SETUP.md), part H), then S-599, then S-600, then sync. If the sync comes before the Sheet script, every mic is off until the script is in. Nothing breaks: the game works by tapping.

---

## S-599: Get ready, and the mic opens only on a tap

Status: ready
Prewritten code: yes ([studio-code/S-599](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-599); tested on Studio 70e13b2)
Goes with: CHECKLIST, "Before any student plays"

PASTE INTO AI STUDIO:

```
Task S-599: the microphone opens only when the student taps, on every reading card. Do only this task. Files: src/lib/speech.ts, src/components/PhraseCard.tsx, src/components/StoryCard.tsx, src/components/PassageCard.tsx, src/components/RiftSealScreen.tsx, src/components/RiftScanScreen.tsx, BUILD.md, docs/SESSION-LOG.md.

This is prewritten code in the director's repo (jimmaoscott-lang/rift-runners, main): studio-code/S-599/. Read its README.md first.

1. Apply the six .edits.txt files, each to the file with the same name. Copy them exactly, in order. Each FIND text appears once. If a FIND text is not there, stop and tell Mr. Scott.
   What they do: a reading card no longer opens the mic when it shows. The student's tap opens it. "Get ready" shows until the mic is really on, then the card says to read.
2. In BUILD.md, "Mr. Scott's decisions", replace the line that begins "The Rift Seal and the Rift Scan read with the Forge's mic, which opens when the passage shows." with:
- The mic opens only on the student's own tap, on every card and screen, never when a card shows. "Get ready" shows until the mic is on. Nothing said after that is thrown away, and after a tap on Next the mic keeps up to 0.45 seconds more for that sentence. Do not change this without Claude. (Mr. Scott and Claude, Dec 31, S-599; replaces S-510's early opening)
3. In BUILD.md, in the line that begins "Phrase reads (S-463):", replace "the card opens the mic when it shows (speech.prepareMic)" with "the student's tap opens the mic (S-599)".

Leave alone: speech scoring, voice fits, the single word mic (SAY IT), Tap only mode, Spanish supports, save data, every sound file.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-599: the mic opens only on a tap, with a Get ready moment (studio-code/S-599)."
```

Done when (Mr. Scott checks):
1. Lint and build pass, and all 23 edits fit.
2. Open a level with a Rift Seal or a phrase card. Wait on the card. The mic light stays off.
3. Tap Read it aloud (or SAY IT). "Get ready" shows, then the first sentence lights up. Start reading then. No first word is marked wrong.
4. Go on to S-600 before you sync.

CLAUDE TESTS AFTER:
`apply_edits_check.py`; `s599/s599_ready.py` 7 of 7 on phrase, story, passage, seal and scan.

---

## S-600: the mic follows the teacher's Sheet

Status: ready (after S-599)
Prewritten code: yes ([studio-code/S-600](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-600); tested on Studio 70e13b2 with S-599)
Goes with: CHECKLIST, "Before any student plays"

PASTE INTO AI STUDIO:

```
Task S-600: the microphone is off until the teacher's Sheet says yes for the student's code. Do only this task. The Studio must have S-599. Files: src/lib/micPermission.ts (new), src/App.tsx, src/components/SettingsModal.tsx, src/components/EllSupportModal.tsx, BUILD.md, docs/SESSION-LOG.md.

This is prewritten code in the director's repo (jimmaoscott-lang/rift-runners, main): studio-code/S-600/. Read its README.md first.

1. Copy studio-code/S-600/micPermission.ts to src/lib/micPermission.ts, whole and unchanged.
2. Apply App.tsx.edits.txt (13 edits), SettingsModal.tsx.edits.txt (9 edits) and EllSupportModal.tsx.edits.txt (2 edits), each to the file with the same name. Copy them exactly, in order. Each FIND text appears once. If a FIND text is not there, stop and tell Mr. Scott.
3. Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- The mic is off until the teacher ticks Mic on beside the student's code on the Roster tab of the Sheet, after a parent signs. The game asks the Sheet (only the code is sent), keeps the answer on the device by code, and the Sheet wins every time it answers. A teacher can allow the mic on one computer in Teacher Mode. Tap only mode still turns the mic off for everyone on the device. The rule is in src/lib/micPermission.ts; change it only through Claude. (Mr. Scott, Dec 31, S-600)

You may adjust the look of the new "Microphone for" row in Teacher Mode to match the rows around it. Do not change its words or what its buttons do.
Leave alone: src/lib/teacherReport.ts, speech scoring, voice fits, the Tap only mode switch, Spanish supports, save data.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-600: the mic follows the Mic on box in the teacher's Sheet (studio-code/S-600)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Sync. Wait two minutes, then open https://jimmaoscott-lang.github.io/rift-runners-studio/ with your playtest code.
3. With your Mic on box empty: a level shows no SAY IT button, and tapping works.
4. Tick the box, reload the game: SAY IT is back.
5. Settings, Teacher Mode shows "Microphone for" and your code, with what the Sheet said.

CLAUDE TESTS AFTER:
`apply_edits_check.py`; `s600/s600.test.mts` 29 of 29; `s600/s600_play.py` 19 of 19 at 1366 x 768, 1093 x 614 and 1093 x 500; the privacy page, parent letter and meeting notes get their final mic wording.
