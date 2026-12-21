# S-358: four tap choices the voice could not say are swapped (Skyport Docks and Hangar Nine)

Tested Dec 21 on a scratch copy of Studio 98a714c (S-356 in): the 4 edits apply, each FIND once, and only these four rows of `src/data/level1.ts` change; `npm run lint` and `npm run build` pass; the rows equal what `tools/studio-tests/w6l1_list.py` and `w6l2_list.py` write; the classroom-safe and sound checks pass on the four new choices; `w6l2/choice_check.py` 0 flags on 152 choices and 109 parts; `w6l1/w6l1_play.py` 29 of 29 and `w6l2/w6l2_play.py` 42 of 42 at 1366 x 768 and at 1093 x 614.

- `edits.txt`: the 4 edits for AI Studio, in order (src/data/level1.ts).

What it does (Mr. Scott's list, Dec 21: the voice read these as the real word, and AI Studio's live voice failed 5 tries each in S-355):
- sandstorm: sangstorm becomes sankstorm (SANK-storm). Still a consonant change at the split.
- shelter: chelter becomes shelper (SHELL-per), a consonant change at the split. Choices now read sholter, shelper (near first). shelter leaves the sh/ch Spanish swap sets; spaceship, shipwreck and chapter keep that pair in Skyport Docks.
- collect: collact becomes colluct (kuh-LUKT). Still a change of the strong vowel.
- solid: soalid becomes sohlid (SOH-lid). Still the long reading of the first part, as the flex rule asks. Tap choices are sound buttons, so the key spelling is never shown.

Clips: sankstorm, shelper, colluct and sohlid are recorded first by S-357. The old clips stay in the words file, unused (the listening page hides unused clips).
