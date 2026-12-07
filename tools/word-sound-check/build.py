"""Rebuilds word-sound-check.html (the listening page) from the Studio's word lists.

Usage:
  python3 -I tools/word-sound-check/build.py STUDIO_WORDS_JSON STUDIO_FOLDER
STUDIO_WORDS_JSON is the dump made by tools/studio-tests/dump_words.ts.
STUDIO_FOLDER is a read-only clone of rift-runners-studio (for the clip manifest).

It replaces two things in the page: LEVELS (every built level, newest first, plus the planned
World 3 boss level from tools/studio-tests/w3boss_list.py until the Studio has built it) and
BASELINE (clip lengths today, so "Changed only" shows whatever is recorded after this build).
The page itself plays the live game's sounds, so new clips appear as soon as the Studio syncs.
"""
import importlib.util, json, os, re, sys

here = os.path.dirname(os.path.abspath(__file__))
root = os.path.normpath(os.path.join(here, "..", ".."))
dump = json.load(open(sys.argv[1], encoding="utf-8"))
studio = sys.argv[2]
man = json.load(open(os.path.join(studio, "public/assets/audio/words/manifest.json"), encoding="utf-8"))["en"]

levels = []
for lid in dump["order"]:
    lv = dump["levels"].get(lid)
    if not lv or lv.get("comingSoon") or lv.get("isPlacement"):
        continue
    rows = [[w["w"], list(w.get("options") or []), "rune" if w.get("kind") == "rune" else "real"]
            for w in lv["realWords"] + lv["runes"]]
    levels.append([lid, lv["vowels"], rows, lv["name"]])

if "w3-l6" not in dump["levels"]:
    spec = importlib.util.spec_from_file_location("w3boss", os.path.join(root, "tools/studio-tests/w3boss_list.py"))
    boss = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(boss)
    rows = [[r[0], list(r[4]), "real"] for r in boss.REAL] + [[r[0], list(r[4]), "rune"] for r in boss.RUNES]
    levels.append(["w3-l6", ["a_e", "i_e", "o_e", "u_e"], rows,
                   boss.LEVEL_NAME + " (not built yet: new clips arrive with S-120)"])

levels.reverse()  # newest first
baseline = {k: round(v[1], 3) for k, v in sorted(man.items())}

p = os.path.join(root, "word-sound-check.html")
s = open(p, encoding="utf-8").read()
BASE = "const BASE='https://jimmaoscott-lang.github.io/rift-runners-studio/assets/audio/words/';\n"
i = s.index("const LEVELS=["); j = s.index("const BASELINE=", i); k = s.index("};", j) + 2
s = s[:i] + "const LEVELS=" + json.dumps(levels, ensure_ascii=False) + ";\n" + BASE + \
    "const BASELINE=" + json.dumps(baseline, ensure_ascii=False, separators=(",", ":")) + ";" + s[k:]
assert s.count("const BASE=") == 1
old = "h+='<h2>'+lid.toUpperCase()+' &middot; '+pats.join(', ')+'</h2>';"
new = "h+='<h2>'+lid.toUpperCase()+(name?' '+name:'')+' &middot; '+pats.join(', ')+'</h2>';"
if old in s:
    s = s.replace(old, new).replace("for(const [lid,pats,rows] of LEVELS){", "for(const [lid,pats,rows,name] of LEVELS){")
assert new in s and "for(const [lid,pats,rows,name] of LEVELS){" in s
open(p, "w", encoding="utf-8").write(s)
words = {x for l in levels for r in l[2] for x in [r[0]] + r[1]}
print(len(levels), "levels,", sum(len(l[2]) for l in levels), "rows,", len(words), "different words and choices,",
      len([w for w in words if w not in man]), "with no clip yet")
