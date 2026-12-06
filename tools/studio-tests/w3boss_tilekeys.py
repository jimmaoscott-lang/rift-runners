"""Runs the Studio's own tileSoundKey (copied out of src/lib/audio.ts, nothing is built or changed in the Studio) over
every word and rune of the World 3 boss list in w3boss_list.py, and compares the clip keys with what S-119 says.
Needs bun. Run:  python3 -I tools/studio-tests/w3boss_tilekeys.py
Paths (override with environment variables):
  RR_WORK    scratch folder for the copied function (default /home/claude/tests)
  RR_STUDIO  the Studio folder, read only (default /home/claude/jimmaoscott-lang/rift-runners-studio)
Before S-119 is built the s in rise, rose, chose and use plays s (4 differences). After it, 0 differences.
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.environ.get("RR_WORK", "/home/claude/tests")
STUDIO = os.environ.get("RR_STUDIO", "/home/claude/jimmaoscott-lang/rift-runners-studio")
sys.path.insert(0, HERE)
import w3boss_list as G  # noqa: E402

src = open(os.path.join(STUDIO, "src/lib/audio.ts"), encoding="utf-8").read()
a = src.index("const TILE_START_BLENDS")
b = src.index("class SoundManager")
open(os.path.join(WORK, "tsk.ts"), "w").write(src[a:b].replace("const TILE_START_BLENDS", "export const TILE_START_BLENDS"))
entries = [dict(w=w, kind="real", pattern=p, tiles=t, targetTileIdx=i, vowelSound=(U if U else None))
           for (w, p, t, i, o, es, U) in [(r[0], r[1], r[2], r[3], r[4], r[5], "u_e_oo" if "u_e_oo" in r[6] else "") for r in G.REAL]]
entries += [dict(w=r[0], kind="rune", pattern=r[1], tiles=r[2], targetTileIdx=r[3], vowelSound=(r[5] or None)) for r in G.RUNES]
json.dump(entries, open(os.path.join(WORK, "tsk_in.json"), "w"))
open(os.path.join(WORK, "tsk_run.ts"), "w").write("""import { tileSoundKey, isSilentETile } from './tsk';
import { readFileSync } from 'fs';
const L = JSON.parse(readFileSync('%s/tsk_in.json', 'utf8'));
const out: Record<string, string[]> = {};
for (const e of L) {
  out[e.w] = e.tiles.map((t: string, i: number) => {
    const k = tileSoundKey(e.tiles, i, { pattern: e.pattern, vowelSound: e.vowelSound || undefined, targetTileIdx: e.targetTileIdx });
    return isSilentETile(e.tiles, i, e.pattern) ? '(' + k + ')' : k;
  });
}
console.log(JSON.stringify(out));
""" % WORK)
res = subprocess.run(["bun", os.path.join(WORK, "tsk_run.ts")], capture_output=True, text=True)
keys = json.loads(res.stdout)
VOICED = {"use", "fuse", "these", "chose", "rise", "rose"}
diffs = 0
for e in entries:
    t = e["tiles"]
    pat = e["pattern"]
    want = []
    for i, tile in enumerate(t):
        if pat.endswith("_e") and (i == e["targetTileIdx"]):
            k = e["vowelSound"] or pat
        elif i == len(t) - 1 and tile == "e":
            k = "(" + (e["vowelSound"] or pat) + ")"
        elif tile == "s" and i == len(t) - 2 and "".join(t) in VOICED:
            k = "z"
        else:
            k = tile
        want.append(k)
    if keys[e["w"]] != want:
        diffs += 1
        print("DIFF", e["w"], keys[e["w"]], "wanted", want)
print(len(entries), "entries,", diffs, "differences")
