# S-541: new wrong choices for gly and fradmulesh

Written and tested by Claude (Dec 29, 2026) on a scratch copy of Studio 412fd10.

| Word | Was | Now | Clip |
|---|---|---|---|
| gly (Hangar Nine) | glee, gry | glee, sly | sly is recorded already |
| fradmulesh (Storm Gantry) | fredmulesh, fradnulesh | fredmulesh, gradmulesh | gradmulesh comes with S-538 |

Why: Mr. Scott missed both by ear in his World 6 play (Dec 28). gry changed a sound inside a cluster and fradnulesh changed m to n in the middle of the word. Each new choice changes the first sound of the word (DESIGN 42).

File: `level1.ts.edits.txt`, src/data/level1.ts, 2 blocks. Edit 1 is gly, Edit 2 is fradmulesh. If gradmulesh has no clip in words3, apply Edit 1 only and say so.
