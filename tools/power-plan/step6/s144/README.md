# S-144 working scripts (Dec 10, 2026)

`patch_level1.py`, `patch_sim.py`, `patch_engine.py`, `patch_ui.py` (each takes ROOT) made most of the S-144 scratch copy. A few
edits were made by hand after them (engine import of specOpensLabel and the flak shell height; `BUILT_AT_PLAN_LOCK` in
plannedLevels.ts and sizeCheck.ts). The complete, tested change is `studio-code/S-144/S-144.patch` and the edits files there.
`pp_w5_s144.json`, `pp_w6_s144.json`: Power Plan control runs after S-144 (see studio-code/S-144/README.md).
