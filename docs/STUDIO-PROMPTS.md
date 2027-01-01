# AI Studio Prompts

Claude writes each prompt. Mr. Scott copies everything inside the prompt box into Google AI Studio (the `rift-runners-studio` app), lets it build, plays the change, and syncs to GitHub after the last prompt of the batch (or right away when a prompt says "Sync now"). The next Claude chat tests it against the "Done when" list. Rules for writing prompts are in `CLAUDE.md` ("Writing AI Studio prompts").

Newest at the top.

**Ready:** S-604, S-605, S-606, S-607, in order, one sync. S-588 to S-603 are built and tested. S-93, S-118, S-132, S-133, S-185, S-535 to S-537 and S-570 are cancelled; never run them.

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

# Batch: when something goes wrong (S-604 to S-607), one sync

**Order:** S-604, S-605, S-606, S-607, then sync once. They are small.

---

## S-604: a message when the game breaks

Status: ready
Prewritten code: yes ([studio-code/S-604](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-604); tested on Studio 842830c)
Goes with: the first pass of the audit (December 31)

PASTE INTO AI STUDIO:

```
Task S-604: a message and a button in place of a blank page when the game breaks. Do only this task. Files: src/components/CrashScreen.tsx (new), src/main.tsx, docs/SESSION-LOG.md.

This is prewritten code in the director's repo (jimmaoscott-lang/rift-runners, main): studio-code/S-604/. Read its README.md first.

1. Copy studio-code/S-604/CrashScreen.tsx to src/components/CrashScreen.tsx, whole and unchanged.
2. Apply main.tsx.edits.txt (2 edits) to src/main.tsx. Copy them exactly, in order. Each FIND text appears once. If a FIND text is not there, stop and tell Mr. Scott.

Leave alone: every game screen, save data, sound and speech.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-604: a message and a button show when the game breaks (studio-code/S-604)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. The game opens and plays as before. You should never see the new screen; Claude breaks the game on purpose to test it.

CLAUDE TESTS AFTER:
`apply_edits_check.py`; `s604/s604_play.py` 27 of 27 at three sizes (it covers S-604 to S-607).

---

## S-605: tell the student when this computer cannot save

Status: ready (after S-604)
Prewritten code: yes ([studio-code/S-605](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-605); tested on Studio 842830c with the prompts before it)
Goes with: the first pass of the audit (December 31)

PASTE INTO AI STUDIO:

```
Task S-605: a warning on the title screen when the browser cannot save the game. Do only this task. The Studio must have S-604. Files: src/lib/saveCheck.ts (new), src/components/SaveWarning.tsx (new), src/lib/metrics.ts, src/App.tsx, docs/SESSION-LOG.md.

This is prewritten code in the director's repo (jimmaoscott-lang/rift-runners, main): studio-code/S-605/. Read its README.md first.

1. Copy studio-code/S-605/saveCheck.ts to src/lib/saveCheck.ts, whole and unchanged.
2. Copy studio-code/S-605/SaveWarning.tsx to src/components/SaveWarning.tsx, whole and unchanged.
3. Apply metrics.ts.edits.txt (2 edits) to src/lib/metrics.ts and App.tsx.edits.txt (2 edits) to src/App.tsx. Copy them exactly, in order. Each FIND text appears once. If a FIND text is not there, stop and tell Mr. Scott.

Leave alone: what is saved and where, the runner code card, the language question, reports to the Sheet.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-605: the title screen warns when this computer cannot save (studio-code/S-605)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. The game opens with no warning on your computer, and your levels are still there.

CLAUDE TESTS AFTER:
`apply_edits_check.py`; `s604/s604_play.py` 27 of 27 at three sizes (it covers S-604 to S-607).

---

## S-606: keyboard focus in every window, and slider names

Status: ready (after S-605)
Prewritten code: yes ([studio-code/S-606](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-606); tested on Studio 842830c with the prompts before it)
Goes with: the first pass of the audit (December 31)

PASTE INTO AI STUDIO:

```
Task S-606: the keyboard stays inside an open window, and the sliders have names for a screen reader. Do only this task. The Studio must have S-605. Files: src/lib/dialogFocus.ts (new), src/App.tsx, src/components/SettingsModal.tsx, docs/SESSION-LOG.md.

This is prewritten code in the director's repo (jimmaoscott-lang/rift-runners, main): studio-code/S-606/. Read its README.md first.

1. Copy studio-code/S-606/dialogFocus.ts to src/lib/dialogFocus.ts, whole and unchanged.
2. Apply App.tsx.edits.txt (4 edits) to src/App.tsx and SettingsModal.tsx.edits.txt (1 edit) to src/components/SettingsModal.tsx. Copy them exactly, in order. Each FIND text appears once. If a FIND text is not there, stop and tell Mr. Scott.

Leave alone: every look, every other keyboard key, the tutorial, the battle.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-606: keyboard focus stays inside an open window; the sliders have names (studio-code/S-606)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Open Settings and press Tab many times. The highlight stays inside Settings.
3. Press Escape. Settings closes.

CLAUDE TESTS AFTER:
`apply_edits_check.py`; `s604/s604_play.py` 27 of 27 at three sizes (it covers S-604 to S-607).

---

## S-607: the browser tab says Rift Runners

Status: ready (after S-606)
Prewritten code: yes ([studio-code/S-607](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-607); tested on Studio 842830c with the prompts before it)
Goes with: the first pass of the audit (December 31)

PASTE INTO AI STUDIO:

```
Task S-607: the browser tab says Rift Runners. Do only this task. Files: index.html, docs/SESSION-LOG.md.

This is prewritten code in the director's repo (jimmaoscott-lang/rift-runners, main): studio-code/S-607/. Read its README.md first.

1. Replace index.html in the top folder with studio-code/S-607/index.html, whole and unchanged.

Leave alone: metadata.json, server.ts and everything else.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-607: the browser tab says Rift Runners (studio-code/S-607)."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync, and wait two minutes.
2. Reload the game. The browser tab says Rift Runners.

CLAUDE TESTS AFTER:
`apply_edits_check.py`; `s604/s604_play.py` 27 of 27 at three sizes (it covers S-604 to S-607).
