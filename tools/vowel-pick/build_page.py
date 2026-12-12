"""Builds vowel-sound-pick.html: Mr. Scott picks the replacement for each sung vowel sound (S-180).

Usage: python3 -I tools/vowel-pick/build_page.py CANDIDATES_FOLDER
CANDIDATES_FOLDER is the output of make.py. Every clip is embedded in the page, so it needs no other files.
"""
import base64, json, os, sys

here = os.path.dirname(os.path.abspath(__file__))
root = os.path.normpath(os.path.join(here, "..", ".."))
cand = sys.argv[1]
info = json.load(open(os.path.join(cand, "candidates.json"), encoding="utf-8"))
clips = {}
for f in sorted(os.listdir(cand)):
    if f.endswith(".mp3"):
        clips[f[:-4]] = "data:audio/mpeg;base64," + base64.b64encode(open(os.path.join(cand, f), "rb").read()).decode()

SOUNDS = [  # key, title, key word line, blend (tiles before and after the vowel, whole word)
    ("snd:a", "Short a", "the vowel in at, map, apple", ["c_m"], ["c_p"], "w_map", "m, a, p, map"),
    ("snd:o", "Short o", "the vowel in on, top, hot", ["c_t"], ["c_p"], "w_top", "t, o, p, top"),
    ("snd:a_e", "Long a", "the name of the letter A, as in ape, cake", ["c_c"], ["c_k"], "w_cake", "c, a, k, cake"),
    ("snd:o_e", "Long o", "the name of the letter O, as in open, home", ["c_h"], ["c_m"], "w_home", "h, o, m, home"),
]
sounds = []
for key, title, line, pre, post, whole, blend_text in SOUNDS:
    now = next(i for i in info if i["key"] == key and i["id"].startswith("now_"))
    cs = [i for i in info if i["key"] == key and not i["id"].startswith("now_")]
    sounds.append({"key": key, "title": title, "line": line, "pre": pre, "post": post, "whole": whole,
                   "blend": blend_text, "now": now, "cands": cs})

page = open(os.path.join(here, "page.html"), encoding="utf-8").read()
data = "const CLIPS=" + json.dumps(clips) + ";\nconst SOUNDS=" + json.dumps(sounds, ensure_ascii=False) + ";\n"
assert page.count("/*DATA*/") == 1
open(os.path.join(root, "vowel-sound-pick.html"), "w", encoding="utf-8").write(page.replace("/*DATA*/", data))
print(len(clips), "clips,", sum(len(s["cands"]) for s in sounds), "candidates")
