# S-265: the Rift Seal record keeps the cold read

Written and tested by Claude (December 17, 2026) on a scratch copy of the Studio at e9dde1c. Nothing was pushed to the Studio. Decision: Mr. Scott, Dec 17: fluency between the two scans comes from the Rift Seals; collect what they can give.

## Why
A level record's Seal part kept only the newest read. "Read it again" is practice, so a re-read replaced the student's cold first read, and the words-a-minute in the Sheet came out higher than the student's real cold reading.

## What changes
- `src/lib/teacherReport.ts`, `teacherReport.ts.edits.txt` (5 edits): `SealPart` gets four optional fields, and `logSealRead` keeps the battle's **first read** as the main numbers (a first read aloud replaces an earlier tap read). New fields: `reads` (Seal reads this battle), `bestWcpm` (best words a minute of any read aloud this battle), `missed` (words missed in the first read aloud, first 30), `cold` (true when this was the student's first read of this passage on this device).
- `src/components/RiftSealScreen.tsx`, `RiftSealScreen.tsx.edits.txt` (1 edit): the read-aloud path passes `missed` and `cold` (from `recordSealRead`'s `isFirst`).
- No screen change. The Sheet needs no change: its Seal column now shows the first read, and the full record (with the new fields) is in its data column.

## Tests (scratch copy of e9dde1c)
- Lint and build pass, alone and with S-264.
- `s265.test.mts`: 7 of 7 (first read kept over two re-reads, reads 3, best 71; missed words and cold kept; tap then aloud keeps the aloud read; tap only has no words a minute; missed list cut at 30; a level with no Seal stays null).
- Sheet script with a record from this code (`make_seal_record.mts`): 25 of 25; the Seal column reads "50/70 words, 48 a minute" (the first read, though a re-read made 71).
- Not tested: a real read aloud on the mic.
