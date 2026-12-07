# S-128: tap check for the Spanish voice fit (prewritten and tested code)

Made and tested on **Studio commit f9aa406**. If a FIND text in an edits file is not in the current file, stop and tell Mr. Scott.

## What it does, in plain words

With the Spanish voice fit on, the speech checker cannot always tell an accent from a decoding slip. Today it passes "chip" for "ship" in the very level that teaches sh and ch. Now, in two cases, the game asks the student to tap one of two sound choices in place of passing or missing:

1. **The sound this level teaches.** The level has a lock for sh, ch, tch or th, the word uses that sound, and the Spanish fit was the only reason the word passed (Azure heard ch for sh, sh for ch, or t, s, f, d or z for th). Choices: the word and the word with the swap (ship / chip, thin / tin).
2. **Short a and o, short i and e, in any level.** The word missed only because Azure heard the other vowel of the pair. Choices: the word and the word with the other vowel (sit / set, hot / hat). Never before m or n, since pin and pen sound alike for many Gulf Coast students: those stay as they are today.

Outside these cases the fit works as before (v and b, th in a level that does not teach th, sh and ch in a review word, the extra e before s blends, seat for sit).

- **Right tap:** counts as that try read aloud. On the first try it pays like a first-try spoken read (18 crystals) and adds to the streak.
- **Wrong tap:** a normal miss. The word's own three choices come back and the Sound Rule card opens, the same as any first miss. On a second miss the word is shown.
- **The second choice is heard, never shown.** It is used only when it is on Claude's checked list (`TAP_CHECK_PARTNERS`, 134 words, each with a Leda clip, classroom safe, not a sound-alike of its word). Otherwise the word's own three choices are used, so the student still answers by sound. Claude adds to the list when a new level's words are checked.
- Only the Forge turns the tap check on (it passes the level's locks). Voice Check, the Settings mic tester and the Balance Lab are unchanged.
- The tap check line is spoken once when the check opens (`sound.speakUI('forge.tapCheck', ...)`; AI Studio records the Leda clip).
- Two new counts in the Forge stats, `tapChecks` and `tapCheckRight`, for the teacher note later.

## Files

| File here | Goes to (in the Studio) | What it is |
|---|---|---|
| `tapCheck.ts` | `src/lib/tapCheck.ts` (new file, copy whole) | The rules, the partner word, the checked partner list, the choices |
| `speech.ts.edits.txt` | `src/lib/speech.ts` | 6 edits: import; the new 'tapcheck' outcome and `tapCheck` field; `taughtPatterns` in ListenOptions; the tap check in the Azure result. `scoreAzureWord` does not change. |
| `audio.ts.edits.txt` | `src/lib/audio.ts` | 1 edit: `hasWordClip(word)` |
| `RuneForgePanel.tsx.edits.txt` | `src/components/RuneForgePanel.tsx` | 12 edits: state, stats, the `TAP_CHECK_LINE` text, the listen call, the tap check result, `handleTapCheckAnswer`, mic locked while a tap check is open. Logic only. |
| `S-128.patch` | (reference only) | The changes to the three existing files as one diff (`git apply` works on a clean f9aa406) |
| `test_tapCheck.mts` | (Claude's test) | 31 checks, run with tsx |

## What was tested (scratch copy of f9aa406)

- `npm run lint` and the build pass.
- `test_tapCheck.mts`: 31 of 31 pass (both cases, levels that do and do not teach the sound, fit off, pin and pen, silent e, vowel teams, other miss kinds, the partner list and the fallback choices).
- **Every saved mic try** (517 Azure results in `tools/studio-tests/mic-fixtures`, Spanish fit on, each level's real locks): 16 become tap checks, all on the intended pairs: Mr. Scott's deliberate "chip" for ship (W2-L1) and "ruch" for rush, "pig" for peg, "rep" for rip, and his correct "yit" that the checker scored as "yet". `scoreAzureWord` itself is unchanged, so every other result is identical.
- **In headless Chrome** (fake mic, faked speech worker reply from the saved ship/chip try): with the Spanish fit on in W2-L1, the Forge shows 2 sound buttons (ship, chip) and the tap check line; the right tap pays 18; a wrong tap brings back ship, sip, chip and opens the Sound Rule card with no crystals. With the fit off the same reply is a normal miss. W1-L3 peg/pig works the same. The only new console messages are two missing-file notes for the tap check line's Leda clip (`forge.tapCheck`), which the prompt records.
- The partner list was filtered with `tools/check_decodable.py` (blocked and sounds-like-blocked words) and the sound-alike, pin and pen, and cot and caught checks in `tools/studio-tests/word_check.py`. 14 possible partners were left out for safety.

## Known limits

- Azure only. With the Chrome backup engine there is no tap check (Chrome gives no sound scores).
- Tap checks are not yet in the teacher note. The counts are kept in the Forge stats for the teacher note prompt.
- The tap check line is English only for now. The Spanish line under miss coaching is a later prompt.
