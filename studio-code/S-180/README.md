# S-180: spoken vowel sounds cut from words already in the game

Made by Claude (December 12, 2026) from Studio f3daa41, after AI Studio got stuck twice recording and appending these four clips. Nothing was pushed to the Studio.

`candidates/` holds the choices (24 kHz mono 64 kbps MP3, peak -6 dB, 0.015 s quiet before and 0.12 s after). Each is the vowel cut out of a word the game already says in Leda's voice, so the voice is speaking, not singing. `candidates.json` has each cut's source word, times and pitch. `now_*`, `c_*` and `w_*` are today's clips, consonant sounds and words, used only on the pick page.

| Sound | Choices |
|---|---|
| snd:a (short a) | a1 from "at" |
| snd:o (short o) | o1 and o2 from "odd", o3 from "on" |
| snd:a_e (long a) | ae1 from "aim", ae2 from "ate" |
| snd:o_e (long o) | oe1 from "own", oe2 from "oat" |

Made with `tools/vowel-pick/make.py`; Mr. Scott picks on `vowel-sound-pick.html` (`tools/vowel-pick/build_page.py`). The S-180 prompt is rewritten once he picks: AI Studio adds the four picked files and points the four keys at them, with no recording.
