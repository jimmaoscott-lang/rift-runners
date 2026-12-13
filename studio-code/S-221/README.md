# S-221: Mr. Scott's Sheet address in the game

Written and tested by Claude (December 13, 2026) on a scratch copy of the Studio at f879013 plus S-219. One line in `src/lib/teacherReport.ts`: teacher tag RR sends to the work account Sheet "Rift Runners Teacher Data" (deployed with access "Anyone"; proven from an incognito window on Dec 13).

FIND (exactly once):
```
  RR: { address: '' },
```
REPLACE WITH:
```
  RR: { address: 'https://script.google.com/macros/s/AKfycbz-6jxW7hroMZRFMZGjFjvOFujPArOnvjd-UWV_DE1EwrAf7WW_ohhXwepj4P9AiYBe/exec' },
```

The address is in the game's public code by design (`docs/TEACHER-REPORT.md`, "How it works" 4): it can only add rows, and the Sheet puts codes that are not on its Roster on the Holding tab.

## Tests
- `s221.test.mts`: 10 of 10 (the address passes the game's own check; an RR code sends there; a test address still overrides; Clear goes back; no code sends nothing).
- `s217.test.mts` then reports 49 of 50: its "no address waits" case expects S-217's empty address. Expected.
- Lint and build pass.
- Not tested: a real send to script.google.com (Claude's computer cannot reach it). Mr. Scott's Done when list covers it.
