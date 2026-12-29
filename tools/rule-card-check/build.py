"""Builds learning-card-check.html (the learning card page) from the Studio's rule cards.

Usage:
  1. From a read-only clone of rift-runners-studio (after npm install --legacy-peer-deps):
       STUDIO=$PWD node_modules/.bin/tsx <this folder>/dump_rules.mts /home/claude/tests/rules.json
  2. NEED=rule.x.v1,rule.y.v1 python3 -I tools/rule-card-check/build.py /home/claude/tests/rules.json STUDIO_FOLDER
     NEED = only the new or re-recorded cards since his last check. The page opens on those.

What it bakes into the page (from page.html in this folder):
  CARDS     one entry per recorded rule line (cards that share a clip and the same text are one entry,
            so a mark covers every card that plays it), grouped by world in teaching order.
  BASELINE  each rule clip's length today, so the page can say "re-recorded since this page was built".
The page itself loads the live game's ui sound pack and every word pack (words, words2: PACKS), so clip lengths, silence checks and
Play always use what students hear today. Rebuild after a sync that adds or changes rule cards.
"""
import datetime, json, os, re, sys

here = os.path.dirname(os.path.abspath(__file__))
root = os.path.normpath(os.path.join(here, "..", ".."))
dump = json.load(open(sys.argv[1], encoding="utf-8"))
studio = sys.argv[2]
# The cards Mr. Scott still has to hear (env NEED=id,id). The page opens on these only (Dec 27). Without NEED it says that nothing needs a check.
NEED = [x for x in os.environ.get('NEED', '').split(',') if x]
ui = json.load(open(os.path.join(studio, "public/assets/audio/ui/manifest.json"), encoding="utf-8"))["en"]
cache = set(os.listdir(os.path.join(studio, "public/assets/audio/tts-cache")))
modal = open(os.path.join(studio, "src/components/SoundRuleModal.tsx"), encoding="utf-8").read()
commit = os.popen(f"git -C '{studio}' log -1 --format=%h").read().strip()

# Two cards show a second example row picked by the word's vowel sound (SoundRuleModal.tsx, longClosedRow).
EXTRA_ROWS = {
    "long_closed": [("i", "/ī/", "kind", "i_e"), ("o", "/ō/", "old", "o_e")],
    "ow": [("ow", "/ō/", "snow", "o_e"), ("ow", "/ow/", "down", "ow_cow")],
}
if "word: 'wrap'" in modal:  # S-181: the kn_wr card picks kn /n/ knot or wr /r/ wrap from the word
    EXTRA_ROWS["kn_wr"] = [("kn", "/n/", "knot", "n"), ("wr", "/r/", "wrap", "r")]
for k, rows in EXTRA_ROWS.items():
    for _, _, w, _ in rows:
        assert f"word: '{w}'" in modal, f"SoundRuleModal.tsx no longer shows {w} for {k}: update EXTRA_ROWS"


def syllables(text):
    n = 0
    for w in re.findall(r"[a-z']+", text.lower()):
        g = len(re.findall(r"[aeiouy]+", w))
        if w.endswith("e") and g > 1 and not w.endswith("le"):
            g -= 1
        n += max(1, g)
    return n


def cache_file(audio_id):
    # audio.ts: rule clips not in the sound pack play tts-cache/Leda_rule-<id>.mp3 (or .wav) when it exists
    safe = re.sub(r"[^a-zA-Z0-9_-]", "_", "rule-" + re.sub(r"[^a-z0-9_-]", "-", audio_id.lower()))[:64]
    for ext in ("mp3", "wav"):
        if f"Leda_{safe}.{ext}" in cache:
            return f"Leda_{safe}.{ext}"
    return None


def card_pauses():
    """Pauses (ms) the game puts after the rule line, after the sound and after "as in" (SoundRuleModal.tsx, full card)."""
    a = modal.index("if (fullRule) {")
    block = modal[a:modal.index("soundTiles.forEach", a)]
    steps = re.findall(r"steps\.push\(\{\s*(id: rule\.ruleAudioId|snd:|id: 'rule\.asIn'|word:|pause: (\d+))", block)
    kinds = ["line" if k.startswith("id: rule") else "snd" if k == "snd:" else "asIn" if "asIn" in k else "word" if k == "word:" else int(n)
             for k, n in steps]
    assert [k for k in kinds if not isinstance(k, int)] == ["line", "snd", "asIn", "word"], kinds
    out = {"line": 0, "snd": 0, "asIn": 0}
    for i, k in enumerate(kinds):
        if isinstance(k, int) and isinstance(kinds[i - 1], str) and kinds[i - 1] in out:
            out[kinds[i - 1]] = k
    return [out["line"], out["snd"], out["asIn"]]


rules = dump["rules"]
tips = dump["tips"]
seen_in = {}  # rule key -> [(level id, level name, world id, world name, spanish tip keys)]
order_pos = {}
pos = 0
for lid in dump["order"]:
    lv = dump["levels"].get(lid)
    if not lv or lv.get("comingSoon") or lv.get("isPlacement"):
        continue
    by_rule = {}
    for w in lv["words"]:
        by_rule.setdefault(w["rule"], set()).add(w["pattern"])
    # the level's own patterns first, in the order the level lists them, then review cards
    keys = [k for k in lv["vowels"] if k in by_rule] + sorted(k for k in by_rule if k not in lv["vowels"])
    extra = [k for k in by_rule if k not in keys]
    for k in keys + extra:
        seen_in.setdefault(k, []).append({"id": lid, "name": lv["name"], "world": lv["worldId"],
                                          "worldName": lv["worldName"], "tipKeys": sorted(by_rule[k])})
        if k not in order_pos:
            order_pos[k] = pos
            pos += 1

missing_rule = [k for k in seen_in if k not in rules]

entries = {}
for k, r in rules.items():
    gid = (r.get("ruleAudioId") or "", r["ruleLine"])
    entries.setdefault(gid, []).append(k)
for k in missing_rule:  # a word whose card falls back to the default text (getPatternRule)
    entries.setdefault(("", "Listen to each sound tile and blend the word together."), []).append(k)

cards = []
for (aid, line), keys in entries.items():
    keys.sort(key=lambda k: order_pos.get(k, 10**6))
    pats = []
    for k in keys:
        r = rules.get(k, {"label": k.upper(), "shortLabel": k, "show": f"/{k}/", "word": k})
        tipkeys = sorted({t for s in seen_in.get(k, []) for t in s["tipKeys"]} or {k})
        tl = []
        for t in tipkeys:
            tip = tips.get(re.sub(r"^short\s+", "", t.lower()))
            if tip and tip not in tl:
                tl.append(tip)
        rows = EXTRA_ROWS.get(k) or [(r.get("shortLabel") or k, r["show"], r["word"], r.get("sound") or r.get("shortLabel") or k)]
        line_only = k == "phrase" or k.startswith(("mark_", "passage_", "story_", "gauge_"))  # Dec 27: the game plays only the line on a phrase or sentence card, so no example word
        if line_only:
            rows = []
        pats.append({"key": k, "label": r["label"], "rows": [list(x) for x in rows],
                     "levels": [[s["id"].upper(), s["name"]] for s in seen_in.get(k, [])],
                     "tips": tl, "noRule": k in missing_rule, "parts": k in dump.get("syllable", []) and not line_only})
    first = min((order_pos.get(k, 10**6) for k in keys))
    world = None
    for k in keys:
        if k in seen_in:
            s = seen_in[k][0]
            if world is None or order_pos[k] == first:
                world = [s["world"], s["worldName"]]
    if keys[0].startswith("gauge_"):  # Dec 29 (Test 255): lines the battle says, not learning cards: their own section, last
        first, world = 10**6, ["ui", "Battle messages"]
    cards.append({"id": aid or "(no clip) " + keys[0], "audioId": aid, "line": line, "syl": syllables(line),
                  "cache": cache_file(aid) if aid and aid not in ui else None,
                  "world": world, "first": first, "pats": pats})
cards.sort(key=lambda c: c["first"])

baseline = {c["audioId"]: round(ui[c["audioId"]][1], 3) for c in cards if c["audioId"] in ui}
page = open(os.path.join(here, "page.html"), encoding="utf-8").read()
data = ("const CARDS=" + json.dumps(cards, ensure_ascii=False) + ";\n"
        "const BASELINE=" + json.dumps(baseline, separators=(",", ":")) + ";\n"
        "const PAUSES=" + json.dumps(card_pauses()) + ";\n"
        "const NEED=" + json.dumps(NEED) + ";\n"
        "const PACKS=" + json.dumps(dump.get("packs", ["words"])) + ";\n"
        "const BUILT=" + json.dumps(f"{datetime.date.today():%B} {datetime.date.today().day}, {datetime.date.today().year}, Studio build {commit}") + ";\n")
assert all(any(c['id'] == n for c in cards) for n in NEED), NEED
assert page.count("/*DATA*/") == 1
open(os.path.join(root, "learning-card-check.html"), "w", encoding="utf-8").write(page.replace("/*DATA*/", data))

shown = [c for c in cards if c["world"]]
print(f"{len(cards)} recorded rule lines ({len(shown)} shown in built levels) covering {len(rules)} rule cards; Studio {commit}")
print("no clip in the sound pack:", [(c["audioId"], c["cache"]) for c in cards if c["audioId"] not in ui])
print("cards a word needs but the game has no rule for:", missing_rule)
print("card pauses after line, sound, as in (ms):", card_pauses())
