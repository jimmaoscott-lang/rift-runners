# S-192: health on the final tower ground (Lab after side)

Written and tested by Claude (December 12, 2026) on a scratch copy of the Studio at db7252d (S-191 and S-188B synced). Nothing was pushed to the Studio.

## What it changes
Only the `balance` health numbers in `src/data/level1.ts`, 16 lines, 39 of the 76 tuned cells. Everything else (waves, speeds, towers, words, the ground maps) stays.

Method: the Lab robot (4 Lab seeds, 20 random plans win share plus half the good plan's win and Anchor share) scored every level and difficulty before the ground fix (Studio da28daf) and again on today's ground (db7252d). Health was moved until each cell scores as hard as it did before. Cells that already scored within 0.06 of the old score stay as they are (37 cells). Six steep cells were refined by hand (`tools/placement/retune/`). W4-L4 has no tuned health yet.

## The new numbers (old to **new**)

| Level | Easy | Normal | Hard | Expert |
|---|---|---|---|---|
| W1 L1 | 0.507 | 0.966 | 0.773 | 1.05 |
| W1 L2 | 0.6 | 0.804 to **0.694** | 0.67 | 0.9 |
| W1 L3 | 0.363 | 0.686 to **0.708** | 0.55 | 0.696 |
| W1 L4 | 0.399 | 0.625 | 0.615 | 0.569 to **0.587** |
| W1 L5 | 0.435 to **0.316** | 0.596 to **0.555** | 0.417 to **0.395** | 0.483 |
| W2 L1 | 0.363 | 0.477 | 0.357 | 0.459 |
| W2 L2 | 0.2 | 0.282 | 0.303 | 0.41 to **0.431** |
| W2 L3 | 0.245 to **0.178** | 0.414 to **0.357** | 0.371 to **0.359** | 0.407 to **0.38** |
| W2 L4 | 0.157 | 0.305 to **0.284** | 0.197 to **0.184** | 0.213 to **0.192** |
| W2 L5 | 0.18 to **0.131** | 0.323 to **0.234** | 0.211 to **0.167** | 0.22 to **0.175** |
| W3 L1 | 0.13 | 0.255 | 0.153 to **0.143** | 0.196 to **0.183** |
| W3 L2 | 0.118 | 0.269 to **0.247** | 0.172 to **0.16** | 0.193 to **0.186** |
| W3 L3 | 0.2 | 0.322 | 0.194 | 0.219 |
| W3 L4 | 0.166 to **0.187** | 0.275 to **0.302** | 0.207 to **0.22** | 0.213 |
| W3 L5 | 0.235 to **0.239** | 0.41 | 0.275 to **0.284** | 0.265 |
| W3 L6 | 0.156 | 0.3 to **0.269** | 0.247 to **0.263** | 0.22 |
| W4 L1 | 0.11 | 0.245 | 0.285 | 0.265 to **0.282** |
| W4 L2 | 0.25 to **0.114** | 0.33 to **0.218** | 0.285 to **0.256** | 0.29 to **0.241** |
| W4 L3 | 0.24 to **0.174** | 0.32 to **0.262** | 0.285 to **0.262** | 0.285 to **0.265** |

## Notes
- W4-L2 The Mirror Shoals: Easy and Normal drop a lot (0.25 to 0.114, 0.33 to 0.218). Closing the deep water (Mr. Scott's Dec 12 placement decision) took away 43% of the old spots, so the robot lost its easy wins. Claude's call: keep the water closed and cut health; the Easy number now matches Saltglass Shore's (0.11). Mr. Scott's play check decides if it feels too soft.
- W2-L5 The Furnace Core: down 20 to 28% on every difficulty (the rune pads on the trail stay buildable, but the rest of the ground got smaller).
- W3-L4 Mistveil Gorge: up 6 to 13% on Easy, Normal and Hard (the ledge above the top road opened).
- Cells that move less than 5% are mostly steep Hard and Expert cells where a small health change moves the score a lot.

## Files
| File | What to do |
|---|---|
| `level1.ts.edits.txt` | 16 edits to `src/data/level1.ts` (health lines only) |
| `S-192.patch` | reference diff |

## Tests (scratch copy)
- Lint and build pass. All 76 health numbers read back from `LEVELS[...]` equal the table (`tools/placement/retune/final_s192.json`).
- Edits apply cleanly to db7252d and give the tested file exactly.
- Lab scores at the chosen health are in `tools/placement/retune/summary_db7252d.txt` (columns: today's health, old score, new score at today's health, chosen health, change, chosen score) and `retune_db7252d.jsonl`.
