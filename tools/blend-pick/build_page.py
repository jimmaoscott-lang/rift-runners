"""Builds blend-sound-pick.html from make.py's output. Usage: python3 -I tools/blend-pick/build_page.py CANDIDATES_FOLDER"""
import base64, json, os, sys
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.normpath(os.path.join(here, "..", "..")); cand = sys.argv[1]
d = json.load(open(f"{cand}/candidates.json"))
clips = {f[:-4]: "data:audio/mpeg;base64," + base64.b64encode(open(f"{cand}/{f}", "rb").read()).decode() for f in sorted(os.listdir(cand)) if f.endswith(".mp3")}
T = {"snd:sl": ("sl", "both sounds, s then l, as in slip"), "snd:sm": ("sm", "both sounds, s then m, as in smell"), "snd:sn": ("sn", "both sounds, s then n, as in snap"),
     "snd:fl": ("fl", "both sounds, f then l, as in flag"), "snd:sk": ("sk and sc", "both sounds, s then k, as in skip and scan; one pick covers both"),
     "snd:dr": ("dr", "both sounds, d then r, as in drop"), "snd:tr": ("tr", "both sounds, t then r, as in trap"),
     "syl:zhun": ("zhun", "the ending of explosion and version"), "syl:frac": ("frac", "the first part of fracture: frak"),
     "syl:ni": ("ni", "the middle part of furniture: nih (no clip today)"), "flimption": ("flimption", "made-up word: FLIMP-shun (no clip today)")}
sounds = [{"key": k, "title": t, "line": l, "now": ("now_" + k.replace(":", "_")) if k in d["now"] else None, "word": d["words"][k],
           "cands": [c for c in d["cands"] if c["key"] == k]} for k, (t, l) in T.items()]
page = open(f"{here}/page.html", encoding="utf-8").read(); assert page.count("/*DATA*/") == 1
open(f"{root}/blend-sound-pick.html", "w", encoding="utf-8").write(page.replace("/*DATA*/", "const CLIPS=" + json.dumps(clips) + ";\nconst SOUNDS=" + json.dumps(sounds) + ";"))
print(len(clips), "clips,", sum(len(s["cands"]) for s in sounds), "choices,", len(sounds), "sounds")
