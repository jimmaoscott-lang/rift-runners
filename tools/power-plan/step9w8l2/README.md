# W8-L2 Null Field: stage 1 Lab tools (Dec 26, 2026)

Everything the brief (`docs/BRIEF-W8-L2.md`) ran. The Studio repo is never changed; all runs use a scratch copy. Copied from `../step9w8l1/` and changed for this level.

## Set up

1. Clone the Studio (7c82bbf), run `npm install --legacy-peer-deps`. Copy its `src` to a scratch folder and link `node_modules`.
2. Run `./patch_scratch.sh <scratch>`. It makes four small edits to the scratch copy only (they are listed at the top of that file): the Photon Spire's chain may aim at every creature; the level's `trapPower` row `gammaray` scales the Gamma Ray's glow; two Intel lines for the Test Plans (`nullswarm: ['photonspire', 'prism', 'chrono']`, `mirrorknight: ['photonspire', 'arclance', 'phasesniper']`); and one what-if switch that the brief did not keep (`glowProof`). Stage 2 writes the first three for the game.
3. Set `ROOT=<scratch> TSX=<Studio>/node_modules/.bin/tsx` and a `TMPDIR`. `MAP` defaults to `./map.json`.

## Files

| File | What it is |
|---|---|
| `setup.mts` | Builds the scratch w8-l2 from the built w8-l1 with the planned Photon Spire, Null Swarm and Mirror Knight. Env: MAP, EXCLUDE, SPIRE_JSON, SWARM_JSON, KNIGHT_JSON, SPIRE_LIM, LIMS, BUILT |
| `mkmaps.py`, `m1.json`, `m2.json`, `mapcand.mts`, `runc.sh` | Road sketches and their scores. X3 of `m2.json` was picked (1.02) |
| `map.json`, `draw.py` | Sketch X3 with the null glass, and the picture `docs/W8-L2-map-sketch.png` |
| `mkwaves.py`, `waves_draft.json`, `waves_draft.txt` | **The draft waves in the brief** (mix v5, `MIX=v5 EASY=0.5 EASYDROP=riftwraith EASYLAST=riftwraith XC=1.1 CHRONO=0.4 GAMMA=0.5 H=0.16,0.36,0.46,0.52`). `tries/` holds the earlier ones (v1 to v4, and v5 with the Gamma Ray at full power) |
| `mkplans.py`, `fixp.sh`, `planopt.mts` | Hand start plans (they lost on Expert and were dropped), moving towers to legal ground, the plan search |
| `diag.mts`, `count.mts`, `solo.mts` | One robot seed in detail (what gets through, the best plan, `PLANOUT`); how often the robot uses each tower; one tower alone and its harm per crystal |
| `sw.sh`, `r3.sh`, `p40.sh`, `plan.mts`, `tp_one.mts`, `tp_plan.mts`, `plandump.mts` | Robot sweeps, Rule 3 rows, one plan on 40 fresh rolls, one plan on the 8 report rolls, Test Plans |
| `mkwalls.py`, `wrap.mts` | The 30 wall plans; `tsx wrap.mts groundhold w8-l2 smart/A_draft.json results/gh/walls/*.json`. `wrap.mts` also runs the headroom tool: `N=40 tsx wrap.mts ../../difficulty/headroom/headroom.mts w8-l2 hard smart/A_draft.json` |
| `mkzap.py`, `zapcheck.mts` | The "is zap a trap on Easy" check: three hand plans (`smart/zap_only.json`, `beam_only.json`, `zap_beam.json`) and the robot's random plans split by how many zap and beam towers they hold |
| `chain2.sh`, `chain3.sh` | The order the plan work was run in: first pass (Hard 0.42, Expert 0.50, Easy 0.50 with no wraith), then the final draft numbers |
| `r3q.sh` | Rule 3 rows that can be stopped and gone on with; prints every tower against control on the same seeds |
| `spots.mts` | How much of the road one spot sees, and in how many passes |
| `smart/` | `A_draft` (with the Photon Spire), `C_draft` (no Photon Spire), `E_draft` (no Gamma Ray), `B_draft` (careless), `A_nospire` and `A_nogamma` (plan A with that tower taken out). `smart/tries/` holds the search steps |
| `results/` | **Final numbers:** `easyw.txt` (Easy), `final_normal.txt` (Normal), `r3.txt` and `r3/` (Hard control on 8 seeds and Rule 3, at 0.46), `plans40.txt` (Expert), `smart_enh.txt`, `headroom.txt`, `gh/gh.txt`, `gh/gh_search.txt`, `tp_final.txt` and `tp.txt` (Normal row), `zapcheck_easy.txt`, `solo.txt`. **First pass:** `r3_h042.txt`, `headroom_h042.txt`, `plans40_firstpass.txt`, `smart_enh_firstpass.txt`, `zapcheck_easy050.txt`, `gh/gh_x050.txt`, `s3.txt` (robot on the same Normal and Hard waves). **Earlier mixes:** `c1` to `c6`, `s1`, `s2`. `opt/` plan search logs, `robot/` robot best plans |

A robot cell takes about 45 seconds for one seed and uses more than one core; run three side by side at most. One battle of a saved plan takes about 0.05 seconds.
