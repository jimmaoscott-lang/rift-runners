# S-322: Cloud Deck: a new tap choice for "empty"

Written and tested by Claude (Dec 20, 2026, Test 144) on a scratch copy of Studio 331ad25. Nothing was pushed to the Studio.

Mr. Scott's listening list marked "embty" and "ampty" (the two tap choices for empty). "embty" /ˈɛmbti/ cannot be heard apart from "empty" /ˈɛmpti/ even in a perfect take: between m and t the p (or b) is barely spoken. Claude's call: replace it with "emply" /ˈɛmpli/. That also changes the part the card asks about (targetTileIdx 1, the "ty"), which embty did not.

| File | What to do |
|---|---|
| `level1.ts.edits.txt` | src/data/level1.ts, 1 block (the Cloud Deck word empty) |

Tested: lint and build pass; `tools/studio-tests/w6l3/s313.test.mts` 6 of 6 (two different choices, not in the pool, swap sets kept, older levels unchanged); `tools/studio-tests/w6l3/choice_check.py` 0 flags with emply. The clip for "emply" comes in S-324 (audio). The old "embty" clip stays in the sprite, unused.
