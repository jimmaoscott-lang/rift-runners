# S-477: the AI Studio preview takes long words on the mic

Written and tested by Claude (Dec 27, 2026) on a scratch copy of the Studio. Base: Studio 770787c. It does not matter whether S-476 is on yet.

## What it changes
- One number in `server.ts`: the preview server's word rule takes words up to 20 letters (12 before). The live speech checker has taken 20 since Dec 25.

## Files (copy exactly; each FIND appears once)
| File | What to do |
|---|---|
| `server.ts.edits.txt` | server.ts (in the project root), 1 block |

## Tests (scratch copy)
- The preview server run for real with a sound clip: photoelectric, autobiography and misunderstand get 400 before and a real score after. microbiology (12 letters) works before and after.
- `word_gate.mts`: every game word passes both rules. Lint and build pass, with S-476 on too.
