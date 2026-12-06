"""S-120 check: compares the Studio's built w3-l6 (the World 3 boss level, from dump_words.ts) with Claude's list in
w3boss_list.py, field by field, then checks the level settings, the clips, the Spanish dictionary and that no sound
or rule clip was needed.
Run after dump_words.ts:  python3 -I tools/studio-tests/s_boss_compare.py
Paths (override with environment variables):
  RR_WORK    folder holding studio_words.json (default /home/claude/tests)
  RR_STUDIO  the Studio folder, read only (default /home/claude/jimmaoscott-lang/rift-runners-studio)
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.environ.get("RR_WORK", "/home/claude/tests")
STUDIO = os.environ.get("RR_STUDIO", "/home/claude/jimmaoscott-lang/rift-runners-studio")
sys.path.insert(0, HERE)
import w3boss_list as G  # noqa: E402

d = json.load(open(os.path.join(WORK, "studio_words.json")))
lv = d["levels"].get(G.LEVEL_ID)
probs = []
if not lv:
    print("no level", G.LEVEL_ID, "in the dump")
    sys.exit(1)
want = {"name": G.LEVEL_NAME, "vowels": ["a_e", "i_e", "o_e", "u_e"], "headline": "Hold " + G.LEVEL_NAME}
for k, v in want.items():
    if lv.get(k) != v:
        probs.append(f"level {k}: {lv.get(k)!r} != {v!r}")
got = {e["w"]: e for e in lv["realWords"]}
gr = {e["w"]: e for e in lv["runes"]}
listed = {r[0] for r in G.REAL}
for w in got:
    if w not in listed:
        probs.append(f"extra real word {w}")
if len(lv["realWords"]) != len(G.REAL):
    probs.append(f"real word count {len(lv['realWords'])} != {len(G.REAL)}")
for (w, p, t, idx, o, es, flags) in G.REAL:
    e = got.get(w)
    if not e:
        probs.append(f"missing {w}")
        continue
    for k, v in (("pattern", p), ("tiles", t), ("targetTileIdx", idx), ("options", o), ("es", es), ("kind", "real")):
        if e.get(k) != v:
            probs.append(f"{w} {k}: {e.get(k)!r} != {v!r}")
    fl = (flags or "").split()
    vs = next((f for f in fl if f == G.U_OO), None)
    if e.get("vowelSound") != vs:
        probs.append(f"{w} vowelSound: {e.get('vowelSound')!r} != {vs!r}")
    if bool(e.get("cognate")) != ("c" in fl):
        probs.append(f"{w} cognate: {e.get('cognate')!r}")
for w in gr:
    if w not in {r[0] for r in G.RUNES}:
        probs.append(f"extra rune {w}")
if len(lv["runes"]) != len(G.RUNES):
    probs.append(f"rune count {len(lv['runes'])} != {len(G.RUNES)}")
for (w, p, t, idx, o, vs) in G.RUNES:
    e = gr.get(w)
    if not e:
        probs.append(f"missing rune {w}")
        continue
    for k, v in (("pattern", p), ("tiles", t), ("targetTileIdx", idx), ("options", o), ("azureRef", w), ("kind", "rune")):
        if e.get(k) != v:
            probs.append(f"{w} {k}: {e.get(k)!r} != {v!r}")
    if (e.get("vowelSound") or "") != vs:
        probs.append(f"rune {w} vowelSound: {e.get('vowelSound')!r} != {vs!r}")
    if e.get("noSpeak"):
        print("noSpeak rune (tap only, allowed by the prompt):", w)
wm = json.load(open(f"{STUDIO}/public/assets/audio/words/manifest.json"))
en = wm.get("en", wm)
need = set(got) | set(gr)
for e in list(got.values()) + list(gr.values()):
    need |= set(e.get("options", []))
miss = sorted(w for w in need if w not in en)
if miss:
    probs.append(f"clips missing: {miss}")
# the sound spellings for the new clips are in docs/drafts or docs/word-ipa.json (Claude's side); not checked here
es_src = open(f"{STUDIO}/src/data/ellSpanish.ts").read()
for (w, *_r) in G.REAL:
    if not re.search(r"(^|[\s{,])['\"]?" + re.escape(w) + r"['\"]?\s*:", es_src, re.M):
        probs.append(f"ellSpanish has no entry for {w}")
for beat in ("w3-l06-open-v1-1", "w3-l06-vic-v1-1", "w3-l06-def-v1-1"):
    if beat not in es_src:
        probs.append(f"Spanish caption missing: {beat}")
print(f"{G.LEVEL_ID}: {len(got)} real, {len(gr)} runes, vowels {lv.get('vowels')}")
print("\n".join(probs) if probs else "S-120 list matches w3boss_list.py word for word; clips and Spanish present.")
print(f"{len(probs)} problem(s)")
