# AI Studio Prompts

Claude writes each prompt. Mr. Scott copies everything inside the prompt box into Google AI Studio (the `rift-runners-studio` app), lets it build, plays the change, and syncs to GitHub after the last prompt of the batch (or right away when a prompt says "Sync now"). The next Claude chat tests it against the "Done when" list. Rules for writing prompts are in `CLAUDE.md` ("Writing AI Studio prompts").

Newest at the top.

**Ready:** S-597, then S-598, then sync once. S-588 to S-596 are built and tested. S-93, S-118, S-132, S-133, S-185, S-535 to S-537 and S-570 are cancelled; never run them.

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

# Ready: the Spanish batch (S-597, S-598). Sync once, after S-598

## S-597: Spanish corrections

Status: ready
Prewritten code: yes ([studio-code/S-597](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-597); tested on Studio a97bf68)
Goes with: CHECKLIST, Spanish; [Test 280](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)

PASTE INTO AI STUDIO:

```
Task S-597: correct 72 Spanish lines, and fix two small rules for showing Spanish. Do only this task. Files: src/data/ellSpanish.ts, src/data/cutsceneScripts.ts, src/data/scoutReports.ts, src/data/intel.ts, src/data/tutorial.ts, src/data/phrases.ts, src/App.tsx, src/components/RiftSealScreen.tsx, src/components/ScoutReportCard.tsx, src/components/BattleOrderCard.tsx, BUILD.md, docs/SESSION-LOG.md.

This is prewritten code in the director's repo (jimmaoscott-lang/rift-runners, main): studio-code/S-597/. Read its README.md first.

1. Apply each .edits.txt file to the Studio file named on its first line. Number of edits: ellSpanish.ts 35, cutsceneScripts.ts 24, scoutReports.ts 14, intel.ts 8, RiftSealScreen.tsx 5, tutorial.ts 3, ScoutReportCard.tsx 2, App.tsx 1, BattleOrderCard.tsx 1, phrases.ts 1. Copy them exactly, in order, with every accent. Each FIND text appears once. If a FIND text is not there, stop and tell Mr. Scott.
   What they do: "scale" is now "báscula o escama"; 14 other word meanings, 11 tower and sound tip lines, 9 creature cards, 23 cutscene lines and 14 other lines are corrected; bed, leg, set, beg and let get a meaning line; the "(cognate)" note shows on every word the word list marks; the 11 scenes with no English captions show their whole Spanish text.
2. In BUILD.md, in "Mr. Scott's decisions", add: "Spanish text (Mr. Scott, Dec 31, S-597): Claude checks every Spanish line against its English. The Spanish teacher reads a short list only: the doubtful lines, all sound tips, the parent letter and 50 lines picked at random; if several of the 50 are wrong, the teacher reads more from that group. Spanish lines come from Claude in a prompt. Fixed names: rift is grieta, Rift Lock is candado, Rift Seal is Sello de la Grieta, wave is oleada, Runner is Corredor. A button is called by the name on the screen."

Leave alone: every English line, the word lists in level1.ts, the look of every screen, the battle, speech checking, voice fits, the Spanish help switches, save data, every sound and picture file. Do not change any other Spanish line.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-597: 72 Spanish corrections, cognate marks, whole Spanish text in 11 scenes (studio-code/S-597)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Spanish help on. World 8 Level 2: long words such as photograph show a yellow "(cognate)" beside the Spanish.
3. World 1 Level 3 opening, first scene: the Spanish has two sentences, from "Murciélagos" to "Piedra."

CLAUDE TESTS AFTER:
`apply_edits_check.py`; `s597.test.mts` 511 of 511; `s597_game.py` 42 of 42 (needs S-598 too); rebuild the Spanish pages (no line may still say "Being corrected").

---

## S-598: the Spanish voice reads Spanish only

Status: ready. Run it after S-597, then sync
Prewritten code: yes ([studio-code/S-598](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-598); tested on Studio a97bf68 with S-597)
Goes with: CHECKLIST, Spanish; [Test 280](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)

PASTE INTO AI STUDIO:

```
Task S-598: fix what the Spanish voice says. Sound only: no text or look changes. Do only this task. Files: src/lib/spanishSpeech.ts (new), src/lib/audio.ts, src/components/SoundRuleModal.tsx, BUILD.md, docs/SESSION-LOG.md.

This is prewritten code in the director's repo (jimmaoscott-lang/rift-runners, main): studio-code/S-598/. Read its README.md first.

1. Copy studio-code/S-598/spanishSpeech.ts to src/lib/spanishSpeech.ts, whole and unchanged.
2. Apply audio.ts.edits.txt (4 edits) to src/lib/audio.ts and SoundRuleModal.tsx.edits.txt (2 edits) to src/components/SoundRuleModal.tsx. Copy them exactly, in order. Each FIND text appears once. If a FIND text is not there, stop and tell Mr. Scott.
   What they do: on a Sound Rule card, the Escuchar button plays the Spanish in the Spanish voice and each English example word in its own recorded English clip. A meaning with a slash, such as "espalda / atrás", is said with a short stop in place of the slash.
3. In BUILD.md, on the "Bilingual Sound Rule Tips" line, add: "The Spanish voice never reads an English example word (S-598): src/lib/spanishSpeech.ts cuts each tip into Spanish pieces and English clips. A new tip with a new English word needs that word on its list, from Claude."

Leave alone: every sound file, the voice settings (es-MX, speed 0.94), the English voice, the card's light, the look of the card, the text of every tip, speech checking.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-598: Spanish voice reads Spanish only; English example words play their clips; no slash is read (studio-code/S-598)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Spanish help on. Open a Sound Rule card (World 2 Level 1, sh) and press Escuchar. The Spanish voice stops, Leda says "ship" and "rush" in English.
3. Tap the Spanish meaning of a word with a slash (World 2 Level 2, back). You hear two words with a short stop.
4. Sync.

CLAUDE TESTS AFTER:
`apply_edits_check.py`; `s598.test.mts` 687 of 687; `s598_cards.py` 14 of 14.

---

The next prompts come from the Spanish teacher's answers, the student Chromebook test, or the release prompt.
