# Lone mark check (S-366, Dec 22)

Finds any . , ! ? ; : that sits on a line without the word before it, on every Battle Order, scout report and Rift Seal, and checks that the text and the word buttons are unchanged.

1. Work on a scratch copy of the Studio (src, tsconfig.json, vite.config.ts, node_modules linked). Never the Studio itself.
2. Copy `marks.tsx` to `SCRATCH/src/`. For the `old` comparison, copy BattleOrderCard, ScoutReportCard and RiftSealScreen from Studio 9e35815 to `SCRATCH/src/components_old/`.
3. `SCRATCH/marks.html`: `<!doctype html><div id="root"></div><script type="module" src="/src/marks.tsx"></script>`
4. In SCRATCH: `npx vite --port 5199`
5. `python3 -I marks.py 5199 314 548 1093 614 w6-l5` and `python3 -I marks.py 5199 342 697 1366 768 w6-l5` (panel size, then window size; several levels with commas). Add `old` to see the fault found.
