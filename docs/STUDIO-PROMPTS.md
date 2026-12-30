# AI Studio Prompts

Claude writes each prompt. Mr. Scott copies everything inside the prompt box into Google AI Studio (the `rift-runners-studio` app), lets it build, plays the change, and syncs to GitHub after the last prompt of the batch (or right away when a prompt says "Sync now"). The next Claude chat tests it against the "Done when" list. Rules for writing prompts are in `CLAUDE.md` ("Writing AI Studio prompts").

Newest at the top.

**Ready:** S-574. S-93, S-118, S-132, S-133, S-185, S-535 to S-537 and S-570 are cancelled; never run them.

S-478 to S-508, S-510, S-511, S-515 to S-529, S-531 to S-534, S-538 to S-541, S-550 to S-569 and S-571 to S-573 are built and tested (S-487, S-509, S-512 to S-514, S-530 and S-535 to S-537 are cancelled). Do not run them again.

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

# Ready: one prompt for the teacher page

The cutscenes are finished in all eight worlds ([Test 269](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)). S-574 makes the game save the four things the teacher page still needs. Run it before the first student plays, because the game cannot fill them in later.

## S-574: Four more things in the teacher record

Status: ready
Prewritten code: yes ([studio-code/S-574](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-574); tested on Studio 1edd2d5)
Goes with: Mr. Scott's yes, December 29; the [teacher page plan](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/TEACHER-REPORT.md)

PASTE INTO AI STUDIO:

```
Task S-574: the teacher record also saves unfinished battles, what got past and the towers standing, missed words now read right, and Battle Order answers. Students see no change. Do only this task. Files: src/lib/teacherReport.ts, src/game/CanvasBattleEngine.ts, src/components/ResultsScreen.tsx, src/App.tsx, src/components/BattleOrderCard.tsx, BUILD.md, docs/SESSION-LOG.md.

This is prewritten code in the director's repo (jimmaoscott-lang/rift-runners, main): studio-code/S-574/. Read its README.md first.
1. Apply every edit in these five files exactly, in order: teacherReport.ts.edits.txt (15), CanvasBattleEngine.ts.edits.txt (3), ResultsScreen.tsx.edits.txt (1), App.tsx.edits.txt (1), BattleOrderCard.tsx.edits.txt (3).
2. In BUILD.md, next to the teacher record rules, add: "The teacher record also holds unfinished battles, the creatures that reached the Anchor, the towers standing at the end, missed words now read right, and Battle Orders right on the first pick (Mr. Scott, Dec 29, S-574). Never add names, recordings, seconds per word, or what the mic heard."

Leave alone: every rule and number of the battle, the Sheet address, speech checking, voice fits, Spanish supports, the shop, words, pictures, sounds and videos.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-574: four more things in the teacher record (studio-code/S-574)."
```

Done when (Mr. Scott checks):
1. Lint and build pass. Nothing looks different in the game.
2. Sync.

CLAUDE TESTS AFTER:
`apply_edits_check.py`; `s574.test.mts` 19 of 19; `s574_record.py` 9 of 9 at both sizes.
