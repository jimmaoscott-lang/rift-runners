# S-184: Siren Reef's own waves and draft health

Written and tested by Claude (December 12, 2026) on Studio 54f782c plus S-183. One edit to `src/data/level1.ts`, placed right after the W4_LEVEL3 entry.

- Seven waves from `tools/power-plan/step8w4l3/waves_draft.json` (the brief, section 5). Every group alternates rift A and rift B from Wave 1. One Siren comes alone at the end of Wave 1, one Tide Runner alone at the end of Wave 2. Labels intro, intro, normal, test, normal, spike, spike.
- Start 580 crystals. Draft health Easy 0.24, Normal 0.32, Hard 0.285, Expert 0.285 (set on the brief's sketched roads, between the robot and the Test Plans). Claude sets final health on AI Studio's traced roads at stage 6.
- Made with `tools/studio-tests/w4l3/s184_patch.py`. Tested with `studio-code/S-183/s183_184.test.ts` (6 of 6) and the browser check in `tools/studio-tests/s183_siren.py`.
