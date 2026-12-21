# S-355: Storm Gantry swaps two made-up words the voice could not say

Tested Dec 21 on a scratch copy of Studio 18fda22 (S-353 in): the 2 edits apply, each FIND once, and only these two rows of `src/data/level1.ts` change; `npm run lint` and `npm run build` pass; `tools/studio-tests/w6l4/s327.test.mts` with `WORDS_TS=studio-code/S-355/w6l4-words.ts` passes every word check (its "older levels unchanged" line differs only by these two rows, as expected with BASE at 18fda22); `w6l4/choice_check.py` 0 flags on 152 choices and 157 parts; the word plan check (`tools/check_decodable.py --plan`) has the same 7 older flags and none in Storm Gantry; `w6l4/w6l4_play.py` 31 of 31 at 1366 x 768 and at 1093 x 614.

- `edits.txt`: the 2 edits for AI Studio, in order (src/data/level1.ts).
- `w6l4-words.ts`: the whole Storm Gantry word list as it should read after the edits (made by `tools/studio-tests/w6l4_list.py`). For checking only; do not paste it in.

What it does:
- The rune cruntifesp (crun | ti | fesp) becomes crundofesp (crun | do | fesp), with tap choices crandofesp and crunlofesp. The voice kept saying "tee" for the open part ti. An open o says its name in every voice we have heard, and crun, do and fesp all have part clips already, so no new part clip is needed.
- The energy choice anergy becomes onergy. The voice read anergy as energy every time. onergy changes the strong first part (en to on), so it stays a near choice and is easy to hear apart.

Clips: crundofesp, crandofesp, crunlofesp and onergy are recorded first by S-354. The old clips stay in words2, unused.
