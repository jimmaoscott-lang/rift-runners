# Robot voice test for Shifting Sands (run Dec 24, Test 185)

Five robot voices read the Shifting Sands words right and wrong. `replies-w7l4.jsonl` holds the saved answers (485), so a rule change replays for free: from a scratch Studio with S-415 run `tsx score.mts replies-w7l4.jsonl`.

With S-415: right readings 168 pass, 8 Sound check, 4 miss (of 180). Wrong readings 6 pass of 290. Spanish voice fit on (ES=1): right 171 pass, 5 Sound check, 4 miss; wrong 6 pass, 161 miss, 123 Sound check.

Weak spots, accepted: "stricture" for structure and "pitcher" for picture pass in 2 of 5 voices.

`locate.mts` (S-430, Dec 24): where the mic says each miss sits (the card, the first part, or a tile). The run for it is in `../w7l4-first-part/`.
