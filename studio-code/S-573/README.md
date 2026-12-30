# S-573: the first spoken word of a scan part gets one free redo

Written and tested by Claude (December 29, 2026) on a scratch copy of the Studio at d1d4f74. Nothing was pushed to the Studio.

**Why:** in Mr. Scott's two scans on his main computer, the only words marked wrong were cab (first word of part 1, once) and notch (first word of part 2, twice). Three of the six first words were marked wrong, and none of the other 90 words. He reads notch right 6 of 6 times on the mic test page. The mic is cold for the first word, or he began a moment before it opened. Either way the scan counted a right reading as wrong, and each pattern has only two real words.

| File | What it does |
|---|---|
| `RiftScanScreen.tsx.edits.txt` | Two edits. If the first spoken word of a part does not match, the screen says "I did not catch that. Say the word again." and the word stays. A second miss counts. Every later word counts at once, as today |

Checked: `tools/studio-tests/s573_first_word.py`, 5 of 5 at 1366 x 768 and 1093 x 614 (today's build fails the first check); lint; build.
