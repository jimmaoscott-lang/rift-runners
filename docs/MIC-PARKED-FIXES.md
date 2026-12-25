# Parked Mic Fixes

Written December 25, 2026 (Studio c9fefcf). Nothing here is built. Mr. Scott's decision, Dec 25: record these and make no changes yet.

**When to open this page:** Mr. Scott comes back after the site is unblocked at school and says students are having trouble with the voice or the mic. Claude then reminds him of this list, asks what the trouble looks like, and picks from it. Every fix here is code with no graphics, so Claude prewrites and tests it.

**Where it came from:** Mr. Scott asked AI Studio for ideas about the mic. Claude checked each claim against the Studio code. About a third is worth doing.

## Worth doing, in Claude's order

| # | Fix | What Claude found in the code | Helps when students say |
|---|---|---|---|
| 1 | The Rift Seal uses the Spanish voice fit | True. `sealReading.ts` never reads the Spanish voice fit or the saved voice fits, so a student who has the fit in the Forge is marked down for the same sounds in the Seal passage. | "The Seal marks my words wrong but the Forge takes them." |
| 2 | The loudness step before the checker | Partly true. The boost is capped, so AI Studio overstated it. Claude found a real flaw in `encodeWav`: a sample above 0.85 is squashed and one just below is left alone, which puts a kink in loud peaks. A pause before the word makes the boost larger and the kink more likely. Bundle with it: skip silence when measuring loudness, and give `trimSilence` the learned room noise level in place of the fixed 0.009. | "It misses me when I wait, or when I am loud." |
| 3 | Seal reading speed from the checker's word times | True. Reading time is first loud sound to last loud sound, so a cough or chair scrape after the sentence lowers words per minute. The speech worker would pass along each word's start and length. | Teacher sees speeds that look too low in a noisy room. |
| 4 | A teacher-only list of the last 20 mic results | A new idea that fits the rules: no audio, no names, gone on reload, behind the teacher lock. Shows the word, the scores, the rule that failed and the room noise. | Any mic complaint: it tells mic trouble from rule trouble. |
| 5 | Robot voice tests with classroom noise and higher pitch | Test method only, no game change. Answers the fair worry that the cutoffs are tuned to clean adult voices. | Run before changing any cutoff for student voices. |

## Needs Mr. Scott's answer first

- **Voice fits stay on the Chromebook for the next student.** True: the Spanish voice fit, Mic Grace and saved voice fits are stored per device and are not tied to the student code. Question for him: do students share Chromebooks across periods?

## Wait, or only if a matching problem shows up

| Idea | Why it waits |
|---|---|
| Move recording to the newer audio method (AudioWorklet) | A big change to the most fragile part. Do it only if words get cut off mid-word on Chromebooks while the battle is busy. |
| Longer pre-roll (80 ms now) | It was set short on purpose to keep mouse clicks out. Try it only if first sounds (p, t, h, f) are clipped on a real mic. |
| Smoother sample-rate conversion | Low value. Chromebooks usually record at 48,000, where today's method is even. |
| New sentence matching in the Seal | The Seal reads one sentence at a time and the checker already marks skipped words. Test a repeated phrase before spending a prompt. |
| Go easier on "the, to, of" in the Seal | Plausible. Needs data from real readings first. |
| End-of-speech wait by word length | Small. Try it only if long words get cut off or short words feel slow. |
| Two or three samples for a voice fit; voice checks for World 6 and 7 patterns | Small gains. The World 6 and 7 mic rules are kept by word on purpose. |

## Skip

- **Rewrite the checker around score margins and one big sound table.** It would replace 3,800 lines that pass more than 10,000 saved answers, with no gain a student would see. Real student trials answer that worry.
- **Use the checker's "what it heard" to catch wrong words.** The Dec 25 trial showed it is weak (a right "explorer" came back exact 4 times in 10) and it doubles the cost.
- **A teacher gate on "Count this for that".** Already decided by Mr. Scott on Nov 29 (the benefit is worth the risk), and the save tools went behind Teacher Mode in S-409.
