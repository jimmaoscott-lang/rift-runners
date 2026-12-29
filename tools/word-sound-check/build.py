"""Rebuilds word-sound-check.html (the listening page) from the Studio's word lists.

Usage:
  python3 -I tools/word-sound-check/build.py STUDIO_WORDS_JSON STUDIO_FOLDER [EXTRA_WORDS_JSON ...]
Several EXTRA_WORDS_JSON files may be given (Dec 11); each may carry an "id" (the level it belongs to; default w3-l6).
Make battle order sections with tools/studio-tests/orderwords.mts.
Set RECHECK_LEVELS=w4-l1,... to take those levels' words out of BASELINE too, so they show under "Changed only"
(Dec 11: Saltglass Shore's level words had never been on the page).
EXTRA_WORDS_JSON (optional, Dec 10): {"title": "...", "words": [...]} for words that are in no level list
(battle order and Rift Seal words; make it with tools/studio-tests/keepwords.mts). They get their own section at the top.
An extra file may carry "shown" (Dec 27): {clip name: text to show}, for sentence cards with their marks (const SHOWN).
An extra file may carry "tags" (Dec 20), e.g. ["word parts"] for a section of syl: part clips.
Set CHANGED_SINCE=OLD_MANIFEST.json (Dec 20; since S-337 give a merged file whose words2 clips carry the third item 2, as man does) to show every clip whose start or length moved since that build.
Set NEW_AS_CHANGED=1 to keep the page's old BASELINE as it is (new clips stay out of it), so brand-new clips
and earlier re-cuts not yet checked show under "Changed only" (use it right after a prompt that records new words).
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
# Dec 21 (S-337): Storm Gantry and later clips are in a second sound file, words2. A words2 clip carries a third item, 2.
# Dec 29 (S-525): and a third one, words3, with the item 3. A later file wins.
for _n in (2, 3):
    _p = os.path.join(studio, f"public/assets/audio/words{_n}/manifest.json")
    if os.path.exists(_p):
        man.update({k: [v[0], v[1], _n] for k, v in json.load(open(_p, encoding="utf-8"))["en"].items()})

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

shown = {}
for xp in sys.argv[3:]:
    extra = json.load(open(xp, encoding="utf-8"))
    shown.update(extra.get("shown") or {})
    have = {x for l in levels for r in l[2] for x in [r[0]] + r[1]}
    rows = [[w, [], "real"] for w in sorted(set(extra["words"])) if w not in have]
    if rows:
        xid = extra.get("id", "w3-l6")
        tags = extra.get("tags") or (["Rift Scan"] if xid == "scan" else ["battle orders"] + (["Rift Seal"] if xid == "w3-l6" else []))
        levels.append([xid, tags, rows, extra["title"]])

levels.reverse()  # newest first
baseline = {k: round(v[1], 3) for k, v in sorted(man.items())}
if os.environ.get("NEW_AS_CHANGED") == "1":
    old_page = open(os.path.join(root, "word-sound-check.html"), encoding="utf-8").read()
    a = old_page.index("const BASELINE=") + len("const BASELINE="); b = old_page.index("};", a) + 1
    old_base = json.loads(old_page[a:b])
    fresh = [k for k in baseline if k not in old_base]
    baseline = {k: old_base[k] for k in baseline if k in old_base}  # older lengths stay too, so earlier re-cuts not yet checked still show
    print("left out of BASELINE (show as changed):", fresh)
if os.environ.get("ONLY_NEW_SINCE"):
    # Dec 13 (W4-L5 stage 4): path to the Studio manifest.json of the last checked build. Everything in it counts as checked
    # (even clips the page's old BASELINE never held), so Changed only shows just the clips added since.
    prev = json.load(open(os.environ["ONLY_NEW_SINCE"], encoding="utf-8"))["en"]
    baseline = {k: round(v[1], 3) for k, v in sorted(man.items()) if k in prev}
    print("ONLY_NEW_SINCE:", len([k for k in man if k not in prev]), "clips show as changed")
if os.environ.get("CHANGED_SINCE"):
    # Dec 20 (W6-L3 stage 7): path to the Studio manifest.json of the last checked build. Any clip whose start or
    # length moved since (or that is new) is left out of BASELINE, so it shows under "Changed only" even when a
    # re-take happens to have nearly the same length (meetal 0.716 to 0.714, beacon 1.027 to 1.0265).
    prev = json.load(open(os.environ["CHANGED_SINCE"], encoding="utf-8"))["en"]
    moved = sorted(k for k, v in man.items() if prev.get(k) != v)
    baseline = {k: v for k, v in baseline.items() if k not in moved}
    print("CHANGED_SINCE:", len(moved), "clips show as changed:", moved)
recheck = [x for x in os.environ.get("RECHECK_LEVELS", "").split(",") if x]
if recheck:
    rw = {x for l in levels if l[0] in recheck for r in l[2] for x in [r[0]] + r[1]}
    baseline = {k: v for k, v in baseline.items() if k not in rw}
    print("RECHECK_LEVELS", recheck, len(rw), "words and choices left out of BASELINE")

# Dec 21 (Test 159): clips the game no longer uses (in no section and not a word anywhere in the Studio's src/, such as
# kagdeb and cruntifesp after S-356) are listed in UNUSED; the page hides them from every section, count and Copy my list.
import glob, re
_src = ""
for _f in glob.glob(os.path.join(studio, "src", "**", "*.*"), recursive=True):
    if _f.endswith((".ts", ".tsx", ".json")):
        _src += open(_f, encoding="utf-8", errors="ignore").read().lower() + "\n"
_srcwords = set(re.findall(r"[a-z]+(?:'[a-z]+)?", _src))
_rowwords = {x for l in levels for r in l[2] for x in [r[0]] + r[1]}
unused = sorted(k for k in man if not k.startswith(("snd:", "syl:")) and k not in _rowwords and k.lower() not in _srcwords)
print("UNUSED (hidden on the page):", unused)

p = os.path.join(root, "word-sound-check.html")
s = open(p, encoding="utf-8").read()
if "const UNUSED=" not in s:
    s = s.replace("const LEVELS=[", "const UNUSED=[];\nconst LEVELS=[", 1)
_u = s.index("const UNUSED="); s = s[:_u] + "const UNUSED=" + json.dumps(unused) + ";" + s[s.index("\n", _u):]
if "const SHOWN=" not in s:
    s = s.replace("const LEVELS=[", "const SHOWN={};\nconst LEVELS=[", 1)
_h = s.index("const SHOWN="); s = s[:_h] + "const SHOWN=" + json.dumps(shown, ensure_ascii=False).replace("</", "<\\/") + ";" + s[s.index("\n", _h):]
BASE = "const BASE='https://jimmaoscott-lang.github.io/rift-runners-studio/assets/audio/words/';\n"
i = s.index("const LEVELS=["); j = s.index("const BASELINE=", i); k = s.index("};", j) + 2
s = s[:i] + "const LEVELS=" + json.dumps(levels, ensure_ascii=False) + ";\n" + BASE + \
    "const BASELINE=" + json.dumps(baseline, ensure_ascii=False, separators=(",", ":")) + ";" + s[k:]
assert s.count("const BASE=") == 1
old = "h+='<h2>'+lid.toUpperCase()+' &middot; '+pats.join(', ')+'</h2>';"
new = "h+='<h2>'+lid.toUpperCase()+(name?' '+name:'')+' &middot; '+pats.join(', ')+'</h2>';"
if old in s:
    s = s.replace(old, new).replace("for(const [lid,pats,rows] of LEVELS){", "for(const [lid,pats,rows,name] of LEVELS){")
assert "(name?' '+name:'')" in s and "for(const [lid,pats,rows,name] of LEVELS){" in s
open(p, "w", encoding="utf-8").write(s)
words = {x for l in levels for r in l[2] for x in [r[0]] + r[1]}
print(len(levels), "levels,", sum(len(l[2]) for l in levels), "rows,", len(words), "different words and choices,",
      len([w for w in words if w not in man]), "with no clip yet")
