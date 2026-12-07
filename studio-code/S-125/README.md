# S-125: speech fixes from Mr. Scott's Dec 6 mic test (prewritten and tested code)

Made and tested against **Studio commit 82d82d1**. It also applies cleanly after every waiting prompt (S-112, S-113, S-119, S-120, S-121, S-122, S-124), so it can run in any order with them.

If a FIND text in an edits file is not in the current file, stop and tell Mr. Scott.

## What it does, in plain words

1. **The first sound of a word.** When the mic clips the start of a word, Azure scores the first sound low and guesses a neighbor (peg heard as "heg", bike as "mike", vodge as "lodge"), and the game called it a wrong sound. The first consonant of a word now counts as a swap only when it scores under 45 (was 60). Real first-sound misreads in every saved test scored 0 to 3 (wag for tag, mob for cob, mess for zess), so they are still caught. Last sounds and words that start with a vowel keep 60.
2. **ch, sh and tch.** When Azure's own first guess is the right sound at 90 or more, the word passes even if the sound's score is low. Mr. Scott's correct jetch scored tch 66 and 46, with tch as Azure's first guess at 92 to 100, and failed every time. A ch read as sh, or sh read as ch, still misses (Azure's first guess is the other sound then).
3. **x needs its k.** x says two sounds, k and s. When the k scores under 70 and Azure did not guess k or g at all, the word misses as a wrong consonant. This catches "nest" for "next", which passed twice. It is a consonant miss, so it does not count toward Voice Check (same as other consonant misses).
4. **veng and freng become tap only** (data, `noSpeak: true`), like theng. Azure hears the ng after a short e as n (veng read right: ng 22 and 3, heard n 96 to 99; theng the same). In Gulf Coast speech short e before ng moves toward short i, the same reason for the pin and pen rule. sping, grong and frung stay spoken.

## Files

| File here | Goes to (in the Studio) | What it is |
|---|---|---|
| `speech.ts.edits.txt` | `src/lib/speech.ts` | 4 edits, in order: four new limits at the top; the ch and sh own-sound check; the x check; the first-sound limit and the x miss in the consonant swap loop. Only `scoreAzureWord` and the constants above it change. |
| `level1.ts.edits.txt` | `src/data/level1.ts` | 2 edits: `noSpeak: true` on freng and veng in `W3_L4_RUNES`. |
| `S-125.patch` | (reference only) | The same change as one diff. `git apply` works on a clean 82d82d1. |

## What was tested (on a scratch copy of 82d82d1)

- `npm run lint` and the build pass.
- **Every marked mic try** (`tools/studio-tests/mic_eval.mts`, 483 tries in the four fixtures, tap-only words left out): plain mode 454 right before, 462 after; correct readings missed 16 to 9; misreads passed 13 to 12. Grace and Spanish modes improve the same way. What changed: peg, bike, vodge and four jetch now pass when read right; both "nest" for "next" now miss. One new pass: "jitch" for jetch (see below).
- **The three older fixtures** (150 readings, `mic_replay.mts`, plain, grace and Spanish): every outcome identical. Two miss notes change wording only (mit for mix now says the k is missing; wid for win now names the n).
- **AI Studio's 92 start-blend readings** (`s103_table.mts`): 90 of 92 right, 0 dropped-letter passes, in all three modes, same as before.
- **Made-up and logged cases** (`tools/studio-tests/s125_speech.mts`, 37 cases, three modes): 0 problems. It covers real first-sound swaps, last-sound swaps, words starting with a vowel, ch and sh swaps, tch with a very low score, mix, box and next.
- `s101_speech.mts`, `s64_speech.mts`, `s103b_trial.mts`, `s117_long_closed.mts`: unchanged results.
- The Balance Lab does not read `noSpeak` or call the speech checker, so no Lab number can change.

## Known limits (not changed here)

- **jitch for jetch passes** once the tch fix is in. The vowel after j is exempt from the vowel swap check (Claude's Nov 30 rule, because Azure mishears vowels after j, ch, sh and y). The same exemption lets "job" pass for "jab". On the saved data the exemption saves one correct reading (jut) and lets three misreads through, too little to change a recorded rule. Mr. Scott is asked for more j, ch and sh tries.
- **zess passes when read "sess".** s and z count as the same sound (recorded decision).
- Not changed, watch: grip (g swallowed into the r, 50 under the 92 start-blend limit), moth (th heard as t, 49), chib (last b heard as m), chot (Azure looks up "chott" as "shott"), thab (first sound heard as a vowel), one pin with a broken capture.
