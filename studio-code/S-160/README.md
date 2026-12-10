# S-160: Saltglass Shore's battle orders (code part)

Written and tested by Claude (December 10, 2026) on a scratch copy of the Studio at e11ea87 plus S-159. Nothing was pushed to the Studio. The clips in the same prompt are AI Studio's work.

## What it adds
- `W4_L1_BATTLE_ORDERS`: the 48 orders from `docs/W4-L1-ORDERS.md`, each with the word hidden in the check and two wrong choices. The Reef Crab is "the beast" in every order (crab fails the classroom-safe check) and the rifts are east and west.
- `BATTLE_ORDER_BANKS['w4-l1']`. World 4 has four cards a battle (the Dec 6 schedule, already in `readingExtras.ts`): on a 7-wave level, before Waves 3, 4, 6 and 7. Pay follows `battleOrderPay` with the World 4 scale (x1.15), as before.

## Files
| File | Edits |
|---|---|
| `battleOrders.ts.edits.txt` | 1 (the bank and its line in BATTLE_ORDER_BANKS) |
| `S-160.patch` | reference diff |
| `s160.test.ts` | Claude's test, not copied into the Studio |

## Tests
- Lint passes; applying the edit to e11ea87 plus S-159 gives the tested file byte for byte.
- `tools/word_plan/check_passages.py` on the orders: 0 flags (109 distinct words). On the 60 hidden words and choices together: 0 flags.
- `s160.test.ts`: 4 of 4 (48 orders equal the doc in order with unique ids; each key is in its order and neither choice is; no order says crab; Saltglass Shore uses the bank and gets cards before Waves 3, 4, 6 and 7; the World 3 banks are unchanged).

## Clips the prompt asks for (AI Studio)
- 172 word-list clips (S-159's words, choices, runes and rune choices; IPA in `docs/drafts/w4l1-word-ipa.json`).
- 27 order words not in any list: aim, beach, beam, beast, bring, close, do, drain, eel, feed, freeze, gull, heal, if, lead, meet, reef, seal, soft, squid, stand, till, toss, trust, west, you, your.
- 4 rule clips: rule.ee.v1, rule.ea.v1, rule.ai.v1, rule.ay.v1.
- 1 line for the second rift: hud.riftOpen, "A second rift is open!" (UI sprite; Mr. Scott: a recorded human-sounding voice, never the computer voice). S-161 plays it.
