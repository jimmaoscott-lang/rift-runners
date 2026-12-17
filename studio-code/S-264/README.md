# S-264: only two Rift Scans (the baseline and one end scan)

Written and tested by Claude (December 17, 2026) on a scratch copy of the Studio at e9dde1c (S-261 to S-263 synced). Nothing was pushed to the Studio. Decision: Mr. Scott, Dec 17: "once during the first world split up, once at the end same test. compare those two. use the rift seals to collect whatever else we can."

## What changes
`src/lib/riftScan.ts`, `riftScan.ts.edits.txt` (3 edits): `SCAN_AFTER_BOSSES` becomes an empty list, so no boss win brings a scan. The comments say why and what to do later: when the final world's boss level is built, its id goes in this list, and winning it brings the end scan (the same 48 words and three stories, one sitting). Until then a teacher gives the end scan with "Start a Rift Scan" in Teacher settings (already built). No screen change; students see nothing new.

## Tests (scratch copy of e9dde1c)
- Lint and build pass, alone and with S-265.
- `s264.test.mts`: 8 of 8 (no boss level listed; baseline in three parts makes one record; no scan after the World 1 to 4 bosses; teacher label "No"; the teacher's end scan is the same test, whole; its record is scan 2 with 12 groups and 3 stories; nothing due after it).
- `../S-261/s261.test.mts`: 78 of 79; the one miss is the planned change (it expected a re-scan after W2-L5).
