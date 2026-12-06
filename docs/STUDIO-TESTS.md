# Studio Build Test Reports

Claude's tests of `jimmaoscott-lang/rift-runners-studio`. Newest at the top. Each report ranks problems by how much they hurt students or the project.

---

## Test 59: S-117 tested (December 6, 2026, Sonnet)

Studio 1ebcb62. Lint and build pass. The only source change is the one line in `scoreAzureWord`, exactly as written. Claude's scratch table gives the same results as before the change for every correct reading and flips "odd for old", "kihnd" and "cot for cold" to miss. All 150 saved mic readings (plain, grace, Spanish) score the same, and the 92 start-blend readings give the same 90 of 92. AI Studio's live benchmark: 56 of 56 correct long vowel readings pass (14 words, 4 voices) and 28 of 28 swaps miss, including "odd" for "old" on all 4. **Passed.** Not tested: real mic by ear.

S-118 (music off) is on hold by Mr. Scott; the drone from S-114 stays for now.

---

## Test 58: S-115, S-116 passed; S-117 not built; S-114 music made it worse (December 6, 2026, Sonnet)

Studio 0a93ae9 (S-115 and S-116 in one commit; S-114 is e5f5c41; S-108 to S-110 are 9e5f352 and were tested separately in Test 57). Lint and build pass. Played in Chrome at 1366 x 768 and 1093 x 614; clip keys captured (headless Chrome cannot hear audio).

**Passed**
- **S-115 (rule card and hint):** missing "place" shows "When c comes before e, i or y, it says s, like in ice and fence", a c tile, /s/, key word ice with the c lit, and plays rule.softc.v1. "kind" shows "Before ld, nd, st and lt, the vowels i and o often say their names", an i tile, /ī/, key word kind, and plays rule.longclosed.v1 (it showed the silent e rule before). The hint reads "Look at the soft c", "soft g", "long vowel" or the blend tile in quotes (code).
- **S-116 (tile sounds):** all 13 words give exactly the clip keys the prompt listed, for Slow blend and for the tile taps: place pl, a_e, s; ice i_e, s; age a_e, j; huge h, u_e, j; judge j, u, j; kind k, i_e, nd; old o_e, ld; most m, o_e, st; troll tr, o_e, l; strike str, i_e, k (tap now long too); brave br, a_e, v. W3-L1, W3-L2 and W3-L4 sample words (cake, bike, home, rope, sing and others) give the same keys as before.
- **S-108 to S-110:** another session tested them (Test 57, on main): identical Lab numbers, 1.7 times faster. Not repeated here.

**Ranked problems**
1. **Background music is worse (Mr. Scott heard it).** S-114 built what the prompt said; the louder, higher steady chord hummed more on a laptop. AI Studio logged a backlog item for real music. A made-up chord has now failed twice. Fix: S-118 turns the drone off and hides the Music slider until real music exists. Mr. Scott can change this decision.
2. **S-117 (odd must not pass for old) is not in the Studio.** speech.ts still has the old line. Not run or not synced. The prompt is unchanged and ready.
3. Watch (unchanged): scrape clip tail is 1 dB over the limit on Claude's computer.

Not tested: audio by ear, real mic, Voice Check and Spanish tips in the browser, W3-L3 and W3-L4 old-build comparison for every word (only L1, L2 and sample L4 words compared).

---

## Test 57: S-108 to S-110 tested, Lab speed Batch A (December 6, 2026, Sonnet)

Studio 9e5f352 (one commit, all three prompts). Lint and build pass. Read only; nothing in the Studio changed.

**Verdict: passed.** Same inputs give the same numbers, and the Lab is faster.

| Check | Result |
|---|---|
| sim.ts against the prompts | 21 `within(` and 2 `withinStrict(` calls, helper text exact, `getDefenderStats` returns the data's own object, creatures carry `cfg`, `segDx/segDy/segTx/segTy` and the two step helpers are methods. Compared with the scratch patch (`fast_patch.py` A to E): the only differences are speedup F (left out on purpose) and one blank line. |
| Lab, every built cell (60 cells, W1-L1 to W3-L5), seeds 101 and 202 | Old and new output files identical, line for line, including each cell's `sha` of every plan and battle result. |
| Golden plans (104, saved at 9fe0712) | Old code and new code give identical logs. Two plans differ from the saved file (W3-L2 Expert best 16/20 to 15/20, W3-L3 Expert best 99% to 87% Anchor); both move the same way on the old code, so they come from S-89, not from S-108 to S-110. Save a new golden set before the next retune. |
| Tune to ramp, W4-L1 Expert and W8-L1 Hard (4 seeds) | Identical lines (scale 0.448, ramp 81.5 on W8-L1 Hard). |
| Speed (4 jobs sharing 4 cores) | Full Lab 1.7 times faster (about 880 s down to 520 s per seed); Tune to ramp 1.5 times (W4-L1 Expert 134 s to 89 s, W8-L1 Hard 68 s to 48 s). Earlier scratch estimate was 1.9 times. |

Not done: no browser run of the Lab or Power Plan tabs in Chrome (Node only), no worker pool (Batch B not built yet), no real Chromebook timing.

Next: Mr. Scott runs S-111 to S-113 (Batch B) after the S-115 to S-117 and S-114 batch.

---

## Test 56: S-106 and S-107 tested, W3-L5 The Silver Crown (December 6, 2026, Sonnet)

Studio e34f25e (S-106 is 11e7dcc, S-107 is e34f25e). Lint and build pass. Tested on a built copy served at /rift-runners-studio/ in Chrome at 1366 x 768 and 1093 x 614, plus code reading and scratch copies of speech.ts. Headless Chrome cannot hear audio, use a real mic or reach the speech worker, so every sound result below is the list of clip keys the game asked for.

**What passed**
- The built level matches Claude's list word for word: 60 real words, 25 runes, every tile, tap choice, Spanish line, vowelSound and cognate flag (`tools/studio-tests/s107_compare.py`, 0 problems). Every word, choice, rune, 22 new sounds, 3 aliases and 4 rule clips are in the manifests. `word_check.py` on the Studio dump plus the plan: 2872 words, 0 flags.
- Level settings match S-107 (id, name, headline, description, four locks, runeRate 0.33, W3-L4 map, waves and defenders copied, W3-L4 now leads to W3-L5, world subtitle). Cutscene text is the text in the prompt. Lock bar shows four locks at both sizes with no overlap.
- Speech changes from S-106: `inferWordPatterns` gives soft_c for face, ice and cell, soft_g for page, edge and huge, blend3 for strike, string and squid, and nothing new for lost, cost, cube, cape or any word in an older level (0 changed keys across every word in the game outside W3-L5). All 150 saved mic readings score the same in plain, grace and Spanish modes (9 of 9 identical). The 92 start-blend readings give the same 90 of 92 as before, 0 dropped-letter passes.
- No file under src/balance changed since 7c7dc69, so the Lab and golden plans cannot have moved. Not rerun.
- AI Studio's benchmark (session log): 240 of 240 real word readings pass on four voice profiles; 95 of 96 spoken rune readings pass; 75 of 76 swap readings miss.

**Ranked problems**

1. **The Sound Rule card is wrong for soft c, soft g and long vowels (high confidence, seen in the browser).** After a miss, the card looks up its rule by the word's vowelSound instead of its pattern. Soft c (place) shows only an "s" tile, "Key word: s" and the generic line "Listen to each sound tile and blend the word together", read by the computer voice. Soft g (judge) shows only "j", the same way. Long vowel (kind) shows the silent e rule ("When a silent e sits at the end...", key word bike), and kind has no silent e. The Forge hint under the tiles reads 'Look at the "soft_c" sound' (also soft_g, blend3 and long_closed). The three-letter blend card works. This is the first thing a student meets after a miss in all four locks, so it matters a lot. Cause: S-106 told AI Studio that S-64's handling of vowelSound was enough. It is not; Claude's prompt was wrong, and AI Studio built what it was told. Fix: S-115.
2. **Tile sounds are wrong (high confidence, clip keys captured).** Slow blend for place plays pl, s, c, place: the vowel tile says /s/ and the c says /k/. Tapping the c plays the hard c. Tapping the i in kind plays short i, and Slow blend for kind plays short i. Tapping the vowel in strike plays short i (Slow blend gets it right). Silent e soft c and soft g words (14 real words, 2 runes) are the worst. This teaches the opposite of the lesson. Same cause as problem 1. Fix: S-116.
3. **A short vowel reading can pass for a long vowel word (medium confidence).** AI Studio's own benchmark shows "odd" for "old" passing on the male test voice (1 of 4). S-106 made the speech check trust Azure's listed vowel for these words. Claude tested a one-line fix on a scratch copy: the logged reading now misses, every correct reading and every other swap scores the same. Fix: S-117.
4. **Watch: the scrape clip is 1 dB over the tail limit on Claude's computer.** `npm run check:audio` fails "scrape: end not quiet (-39.0 dB, limit -40)" here every run; AI Studio reported 0 problem clips. A 1 dB tail on a p release is not audible in practice. No prompt. If Mr. Scott hears a click on "scrape", re-record only that clip.
5. **Watch: prace and thace.** prace passes 3 of 4 voices (male miss on the first sound); thace is tap only (passes 1 of 4). Spoken runes pass 95 of 96. Fine for now; recheck with real mic tries.
6. **Console:** the same 404 and tunnel errors appear in W3-L4 and W3-L5 (speech worker and font addresses are blocked here). Nothing new.

**Not tested:** audio by ear, the real mic, the four new Voice Check profiles and the new Spanish tips in the browser (code matches the prompt), a full play-through (W3-L5 borrows the W3-L4 map and waves; only the Forge was exercised), a Chromebook.

**For Mr. Scott to check by hand after S-115 to S-117 are in:** open W3-L5 and miss "place", "judge" and "kind" on purpose. Each card should show a c, g or i tile with the right key word (ice, page, kind) and say the rule aloud. Press Slow on place, huge and kind and listen: place should say "pl, a, s" with a long a (the e stays quiet), kind should say a long i. Then say "old" the wrong way ("odd") with the mic and see that it does not pass.

---

