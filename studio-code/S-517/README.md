# S-517: 29 new wrong choices for made-up words of Worlds 6 and 7

Written and tested by Claude (Dec 28, 2026) on a scratch copy of Studio b586a85. Changed Dec 28 after S-516: the voice could not make mistivun and fridmulesh in 5 tries, so those two swaps wait for a later prompt. mostivun keeps mastivun for now and fradmulesh keeps fradnulesh. Every other new choice has its clip (Studio 5dd4ae0).

## Why
Mr. Scott listened to every made-up word of Worlds 5 to 8 with its two wrong choices (the sound-alike page, Dec 28). In Worlds 6 and 7, 31 wrong choices sounded the same as the right word to him. These words are tap only, so a choice nobody can hear apart is a coin flip.

## What it changes (src/data/level1.ts only)
Only `options` on 23 made-up words. The word, its tiles and its clip stay. Each new choice changes the vowel of the loud beat to a far-off vowel, or the first consonant of the word.

| Word | Was | Now |
|---|---|---|
| jundig | jondig | jindig |
| bibvig | bibdig | sibvig |
| natfop | notfop, natpop | nitfop, satfop |
| dopshob | dapshob, dopchob | depshob, kopshob |
| leddond | laddond, legdond | loddond, beddond |
| chetchen | chatchen, chetjen | chotchen, metchen |
| fitsheg | fatsheg, fitseg | futsheg, mitsheg |
| prufeg | profeg | prifeg |
| plirimp | plilimp | plorimp |
| vidramp | vibramp | vadramp |
| zumep | zunep | zamep |
| plapple | plabble | plupple |
| blibble | bliddle | blubble (clip exists) |
| temfrop | tamfrop | tumfrop |
| blinfatep | blinpatep | slinfatep |
| mostivun | mospivun | dostivun (mastivun stays for now) |
| trelbazom | trolbazom | trulbazom |
| skentivap | skantivap | skontivap |
| plomperist | plamperist, plomkerist | plimperist, slomperist |
| jeshed | jashed | jushed |
| chibbed | chibid | chib (clip exists) |
| cluggest | cloggest | cliggest |
| blapful | blopful | blipful |

## Files
| File | What to do |
|---|---|
| `level1.ts.edits.txt` | src/data/level1.ts, 14 blocks. Each FIND appears once. |

Tested: the edit file gives exactly the tested file; lint and build pass; no new choice is a real word, a blocked word or another word of the game. Not tested by ear: the clips do not exist yet. Mr. Scott checks them on the sound-alike page.
