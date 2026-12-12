# S-181: the silent k and w card says the right sound and key word

Written and tested by Claude (December 12, 2026) on a scratch copy of the Studio at f3daa41 (S-177 to S-179 synced). Nothing was pushed to the Studio.

## The problem (Mr. Scott's learning card check, Dec 12)
The kn_wr card's key word row shows "kn wr /n/ and /r/ knot" for every word. When the full card plays, its sound step asks for a sound named "kn wr", which has no clip, so the game falls back to the computer voice, then says "as in knot". A student who missed write or wrap hears "knot" as the key word.

## The fix
The card picks its key word row from the word, the same way the long_closed and ow cards already do:
- words that start with wr (wrap, wreck, write, wrong, wrist): **wr /r/ as in wrap**, sound snd:r
- words that start with kn (know, knot, knock, knee, kneel, knight): **kn /n/ as in knot**, sound snd:n

snd:n, snd:r, knot and wrap are already recorded. The rule line, its clip, the Spanish tip and the tiles are unchanged.

## Files
| File | Edits |
|---|---|
| `SoundRuleModal.tsx.edits.txt` | 1 |
| `S-181.patch` | reference diff |

## Tests
- Lint and build pass on the scratch copy.
- `tools/rule-card-check/build.py` shows the two rows on the learning card page once this is in the Studio.
