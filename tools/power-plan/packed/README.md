# Packed balance runs

Packed December 29, 2026 (Mr. Scott said yes). These five zip files hold 6,044 raw output files from the Lab runs, every file that used to sit in a `results/` folder under `tools/power-plan/`. Every file was compared with the original before the loose copy was removed. Nothing was thrown away.

The plans, maps, waves, scripts and READMEs stay where they were. When a doc points to `tools/power-plan/<folder>/results/`, open the zip for that world.

To put a world back in place, run this from the top of the repo:

```bash
unzip -n tools/power-plan/packed/world-8-results.zip
```

Do not commit the unpacked files. New runs: pack the `results/` folder when a job is finished.
