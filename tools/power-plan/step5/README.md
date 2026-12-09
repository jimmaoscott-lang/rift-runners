# Power Plan step 5 tools (December 9, 2026, Opus)

- `fixd_patch.py ROOT`: puts fix D and Piercing Rail pierce 3 into a scratch copy's `level1.ts`, and makes `buildPowerPlanDefenders` copy built towers as they are.
- `health_patch.py ROOT HEALTH_JSON`: writes a World 1 to 3 health table into a scratch copy (every level has its own balance line since S-139).
- `diffD.mts` (env ROOT): prints every number where the Power Plan's built towers differ from the game's DEFENDERS. Empty after `fixd_patch.py`.
- `ppdiff.mts`: compares the Power Plan towers of two copies (paths inside the file).
- `score_at.mts`: `BASE=... NEW=... HS=0.25,0.3 tsx score_at.mts LEVEL DIFF` scores fixed healths with the retune score.
- Retune: `../round4/retune_cell.mts` with `LABSEEDS=101,202,303,404`; runner `results/run.sh` over `results/cells.txt` (xargs -P4).
- Results: `results/retune4.jsonl` (every try), `results/final_health.json` (shipped; W2-L3 Easy set by hand to 0.245).
- Report: `docs/balance-sweeps/2026-12-09-step5-retune.md`.
