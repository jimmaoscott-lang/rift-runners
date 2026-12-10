# W4-L1 stage 2 prewrite tools (December 10, 2026, Claude)

Applied in order to a scratch copy of the Studio at e11ea87 (never the Studio repo):
`p159.py` (needs `studio-code/S-159/w4l1-words.ts` from `tools/studio-tests/w4l1_list.py --ts` and `w4l1_glosses.json`), `p160.py`, `p161.py`, `p162_standin.py` (scratch only: the brief's sketched roads in place of AI Studio's trace, so the rest can be tested), `p163.py`, `p164.py`.
Each prompt's edit files were written from the scratch commits with `tools/power-plan/round3/make_edits.py` (each edit file proves itself: applying it to the base gives the patched file). The whole chain was also applied to a clean e11ea87 and compared byte for byte.
Tests: `studio-code/S-159/s159.test.ts`, `studio-code/S-160/s160.test.ts`, `studio-code/S-163/s161_163_164.test.ts`, `tools/studio-tests/s161_164_shore.py` (browser, both sizes).
Lab scoring of the real level: `score.mts` without the setup step (the real level equals the brief's setup result exactly at Expert 0.265).
