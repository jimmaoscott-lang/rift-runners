# AI Studio Prompts

Claude writes each prompt. Mr. Scott copies everything inside the prompt box into Google AI Studio (the `rift-runners-studio` app), lets it build, plays the change, and syncs to GitHub after the last prompt of the batch (or right away when a prompt says "Sync now"). The next Claude chat tests it against the "Done when" list. Rules for writing prompts are in `CLAUDE.md` ("Writing AI Studio prompts").

Newest at the top.

**Ready:** S-601, S-602, S-603, in order, one sync. S-588 to S-600 are built and tested. S-93, S-118, S-132, S-133, S-185, S-535 to S-537 and S-570 are cancelled; never run them.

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

# Batch: voice fits (S-601, S-602, S-603), one sync

**Order:** first the new Sheet script ([steps](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/TEACHER-SHEET-SETUP.md), part I), then S-601, S-602, S-603, then sync.

---

## S-601: the game asks the speech checker again

Status: ready
Prewritten code: yes ([studio-code/S-601](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-601); tested on Studio e997567)
Goes with: [Test 282](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), problem 1

PASTE INTO AI STUDIO:

```
Task S-601: a slow speech checker no longer takes the mic away. Do only this task. Files: src/lib/speech.ts, src/App.tsx, docs/SESSION-LOG.md.

This is prewritten code in the director's repo (jimmaoscott-lang/rift-runners, main): studio-code/S-601/. Read its README.md first.

1. Apply speech.ts.edits.txt (1 edit) to src/lib/speech.ts and App.tsx.edits.txt (2 edits) to src/App.tsx. Copy them exactly, in order. Each FIND text appears once. If a FIND text is not there, stop and tell Mr. Scott.
   What they do: when the speech checker is slow or asleep, the game asks again until it answers, and SAY IT comes back by itself.

Leave alone: speech scoring, the mic, Tap only mode, the Sheet's Mic on rule, every look.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-601: the game asks the speech checker again until it answers (studio-code/S-601)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. SAY IT shows as before. Go on to S-602 before you sync.

CLAUDE TESTS AFTER:
`apply_edits_check.py`; `s602/s602_play.py` slow 3 of 3.

---

## S-602: voice fits that only stretch one sound

Status: ready (after S-601)
Prewritten code: yes ([studio-code/S-602](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-602); tested on Studio e997567 with S-601)
Goes with: Mr. Scott's decision, December 31

PASTE INTO AI STUDIO:

```
Task S-602: new rules for voice fits. Do only this task. The Studio must have S-601. Files: src/lib/voiceFits.ts (new), src/components/QuickVoiceCheckModal.tsx, src/lib/speech.ts, src/lib/metrics.ts, src/components/SettingsModal.tsx, src/components/RuneForgePanel.tsx, src/components/ResultsScreen.tsx, src/components/RiftScanScreen.tsx, src/App.tsx, BUILD.md, docs/SESSION-LOG.md.

This is prewritten code in the director's repo (jimmaoscott-lang/rift-runners, main): studio-code/S-602/. Read its README.md first.

1. Copy studio-code/S-602/voiceFits.ts to src/lib/voiceFits.ts, whole and unchanged.
2. Replace src/components/QuickVoiceCheckModal.tsx with studio-code/S-602/QuickVoiceCheckModal.tsx, whole and unchanged.
3. Apply the seven .edits.txt files, each to the file with the same name: speech.ts (18 edits), SettingsModal.tsx (11), RuneForgePanel.tsx (4), metrics.ts (3), App.tsx (2), ResultsScreen.tsx (1), RiftScanScreen.tsx (1). Copy them exactly, in order. Each FIND text appears once. If a FIND text is not there, stop and tell Mr. Scott.
   Many edits take old code out. That is right: do not put it back and do not keep a copy.
4. In BUILD.md, "Mr. Scott's decisions", replace the two lines that begin "Voice Check and voice fits stay on." and "A word voice fit never accepts the target word's own text" with this one line:
- Voice fits (Mr. Scott, Dec 31, S-602; replaces the Nov 29 and Nov 30 lines): a student may save a fit only when one sound is off, the two sounds are close (the CLOSE list), every other sound is right, and it was read the same way three times in a row. A wrong word can never be saved, a fit never makes a rude word, and only one fit counts in a reading. Fits belong to the student code. The Rift Scan counts only fits a teacher approved. The screen never says it heard a word it was told to expect. All rules are in src/lib/voiceFits.ts; change them only through Claude.
5. In BUILD.md, section "D. Adaptive Quick Voice Check and Personal Voice Profiles", take out the three points "2-Step Contrast Calibration", "Explicit Speech & ELL Accommodations" (with its points 1 and 2) and "Clear Notifications & Management", and put this in their place: "- **Voice fits (S-602)**: see Mr. Scott's decisions and src/lib/voiceFits.ts." Keep the rest of the section.

You may adjust the look of the sound check screen and the teacher's list to match the game. Do not change their words, the order of steps or when a button shows.
Leave alone: the scoring numbers, the Spanish voice fit, the Sound check with two choices (tap check), made-up words, the Rift Seal and every reading card, save data.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-602: voice fits stretch one close sound only (studio-code/S-602)."
```

Done when (Mr. Scott checks):
1. Lint and build pass, and all 40 edits fit.
2. World 2 Level 1, Settings, Check ch Sound. Say a silly word for chip. It says which part did not match, and there is no Save button.
3. Say "ship" for chip three times in a row. A Save button shows: sh for ch. Save it. Now "ship" passes for chip.
4. Say "shop" for chip. It still does not pass. Then press Remove. Go on to S-603 before you sync.

CLAUDE TESTS AFTER:
`apply_edits_check.py`; `s602/s602.test.mts` 26 of 26; `s602/s602_play.py` fits 16 of 16 at three sizes, forge 3 of 3.

---

## S-603: voice fits show in the teacher's Sheet

Status: ready (after S-602)
Prewritten code: yes ([studio-code/S-603](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-603); tested on Studio e997567 with S-601 and S-602)
Goes with: Mr. Scott's decision, December 31

PASTE INTO AI STUDIO:

```
Task S-603: a saved voice fit shows in the teacher's Sheet, and the teacher can turn it off there. Do only this task. The Studio must have S-602. Files: src/lib/teacherReport.ts, src/lib/voiceFits.ts, src/lib/micPermission.ts, BUILD.md, docs/SESSION-LOG.md.

This is prewritten code in the director's repo (jimmaoscott-lang/rift-runners, main): studio-code/S-603/. Read its README.md first.

1. Apply teacherReport.ts.edits.txt (4 edits), voiceFits.ts.edits.txt (3 edits) and micPermission.ts.edits.txt (3 edits), each to the file with the same name. Copy them exactly, in order. Each FIND text appears once. If a FIND text is not there, stop and tell Mr. Scott.
2. Add this line to "Mr. Scott's decisions" in BUILD.md, copied exactly:
- A saved or removed voice fit sends one small record to the teacher's Sheet: the code, the fit in plain words (sh for ch), the game word and the date. Never audio or what the checker heard. The Voice fits tab has a box to turn a fit off and a box to approve it for the Rift Scan; the game follows them the next time it opens. (Mr. Scott, Dec 31, S-603)

Leave alone: level and scan records, the sender, the Mic on rule, every look.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-603: voice fits show in the teacher's Sheet (studio-code/S-603)."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Sync, and wait two minutes.
2. With your playtest code, save "sh for ch" again (World 2 Level 1, three times "ship" for chip). Your Sheet's Voice fits tab gets a row.
3. Tick Turn off beside it and reload the game. "Ship" for chip is a miss again, and My voice fits says your teacher turned it off.

CLAUDE TESTS AFTER:
`apply_edits_check.py`; `s602/s602_play.py` fits 16 of 16; `gs_test.cjs`; then the privacy page and the approval request name the voice fits.
