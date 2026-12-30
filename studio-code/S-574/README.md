# S-574: four more things in the teacher record

Written and tested by Claude (December 30, 2026) on a scratch copy of the Studio at 1edd2d5. Nothing was pushed to the Studio. Approved by Mr. Scott December 29. Students see no change.

| File | What it does |
|---|---|
| `teacherReport.ts.edits.txt` | 15 edits in `src/lib/teacherReport.ts`: the new record fields and the notes kept on the device |
| `CanvasBattleEngine.ts.edits.txt` | 3 edits in `src/game/CanvasBattleEngine.ts`: counts the towers standing at the end. No rule or number changes |
| `ResultsScreen.tsx.edits.txt` | 1 edit in `src/components/ResultsScreen.tsx`: the type of that count |
| `App.tsx.edits.txt` | 1 edit in `src/App.tsx`: hands both counts to the record |
| `BattleOrderCard.tsx.edits.txt` | 3 edits in `src/components/BattleOrderCard.tsx`: tells the record how an order was answered |
| `s574.test.mts` | The unit check, 19 of 19 |

**The new fields, all optional, record format still 1:**

- `left`: battles that stopped before the end after at least one word (Stop, restart, or a closed tab), by level and difficulty. Sent with the next finished battle, once.
- `past`: creatures that reached the Anchor, up to 5. `towers`: towers standing at the end, up to 12.
- `fixed`: words missed in an earlier battle and right on the first try in this one. Up to 400 missed words wait on the device.
- `orders`: Battle Orders answered (`n`) and right on the first pick (`first`).

A new or removed student code clears the notes, so one student's words never reach another's record. The teacher's Sheet needs nothing: script version 2 already keeps the whole record in its Data column (checked).

Also checked: a real battle in the browser, 9 of 9 at 1366 x 768 and 1093 x 614 (`tools/studio-tests/s574_record.py`); S-572 and the older record tests the same as before; lint and build.
