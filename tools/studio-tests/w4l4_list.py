"""W4-L4 Barnacle Wreck word list (Claude, Dec 12, prompt S-186). oo with both sounds (moon, book), ew and ue
(locks), and ea saying short e (head) taught with no lock. Adds it to the Studio dump after w4-l3, adds every planned
level after it (so a rune that is a real word later in the game is caught), runs word_check.py on the result, lists the
clips missing from the word manifest, and writes the sound spelling of every new clip. Pool from docs/WORD-PLAN.md
(tiles from word-plan.json; health, wealth and meant split into single-sound tiles, as S-177 did).

Run:
  tsx dump_words.ts   (from the Studio folder; writes studio_words.json)
  python3 -I tools/studio-tests/w4l4_list.py [--prompt] [--ts] [--ipa FILE]
  --prompt  prints the word block and the clip lists for the prompt text.
  --ts      writes the level's word arrays as TypeScript to studio-code/S-186/w4l4-words.ts.
Paths: RR_WORK (default /home/claude/tests), RR_STUDIO (default /home/claude/jimmaoscott-lang/rift-runners-studio).
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
WORK = os.environ.get("RR_WORK", "/home/claude/tests")
STUDIO = os.environ.get("RR_STUDIO", "/home/claude/jimmaoscott-lang/rift-runners-studio")
sys.path.insert(0, HERE)

LEVEL_ID = "w4-l4"
LEVEL_NUM = 4
LEVEL_NAME = "Barnacle Wreck"
LOCKS = ["oo", "ew", "ue"]
OUT_TS = os.path.join("studio-code", "S-186", "w4l4-words.ts")
IPA_OUT = "w4l4-word-ipa.json"
# vowelSound: every word names the sound its team tile plays (the clip), as u_e did in World 3:
#   u_e_oo  the moon sound /u/ (existing clip snd:u_e_oo): moon-sound oo words, most ew and ue words, every oo rune
#   oo_book the book sound /U/ (new clip snd:oo_book): good, look, took, book, foot, wood, cook, stood, hood, wool, shook
#   u_e     the yoo sound /ju/ (existing clip snd:u_e): few, cue, hue
#   e       short e (existing clip snd:e): the ea-as-in-head review words
BOOK = {"good", "look", "took", "book", "foot", "wood", "cook", "stood", "hood", "wool", "shook"}
YOO = {"few", "cue", "hue"}

# word, pattern, tiles, target tile index, [near choice, far choice], Spanish, flags (c = cognate)
# Near choice: the likely misreading in the same frame. oo, ew and ue read as long o (spelled oa, o_e, ow or oe; never
# a second oo spelling, since both oo sounds are accepted); ea in head read as long e (spelled ee). Far choice: another
# vowel. No short i and short e pair before m or n (meant: mant). Required Spanish swap sets (WORD-PLAN.md): chew (sh/ch);
# book, boot, bloom, booth, blew (b/v).
REAL = [
    # oo, the moon sound
    ("food", "oo", ["f", "oo", "d"], 1, ["fode", "feed"], "comida", ""),
    ("room", "oo", ["r", "oo", "m"], 1, ["roam", "ream"], "cuarto o espacio", ""),
    ("soon", "oo", ["s", "oo", "n"], 1, ["soan", "seen"], "pronto", ""),
    ("cool", "oo", ["c", "oo", "l"], 1, ["coal", "keel"], "fresco", ""),
    ("moon", "oo", ["m", "oo", "n"], 1, ["mon", "mean"], "luna", ""),
    ("proof", "oo", ["pr", "oo", "f"], 1, ["proaf", "preef"], "prueba", ""),
    ("pool", "oo", ["p", "oo", "l"], 1, ["pole", "peel"], "piscina o charco", ""),
    ("tool", "oo", ["t", "oo", "l"], 1, ["toal", "teal"], "herramienta", ""),
    ("roof", "oo", ["r", "oo", "f"], 1, ["roaf", "reef"], "techo", ""),
    ("tooth", "oo", ["t", "oo", "th"], 1, ["toath", "teeth"], "diente", ""),
    ("spoon", "oo", ["sp", "oo", "n"], 1, ["spone", "spin"], "cuchara", ""),
    ("scoop", "oo", ["sc", "oo", "p"], 1, ["scope", "scape"], "cucharón o recoger", ""),
    ("boot", "oo", ["b", "oo", "t"], 1, ["voot", "beet"], "bota", ""),
    ("bloom", "oo", ["bl", "oo", "m"], 1, ["vloom", "bleem"], "florecer", ""),
    ("booth", "oo", ["b", "oo", "th"], 1, ["vooth", "beeth"], "cabina o puesto", ""),
    ("smooth", "oo", ["sm", "oo", "th"], 1, ["smoath", "smeeth"], "liso o suave", ""),
    ("groove", "oo", ["gr", "oo", "ve"], 1, ["grove", "grave"], "ranura o ritmo", ""),
    # oo, the book sound
    ("good", "oo", ["g", "oo", "d"], 1, ["goad", "gad"], "bueno", ""),
    ("look", "oo", ["l", "oo", "k"], 1, ["loak", "lake"], "mirar", ""),
    ("took", "oo", ["t", "oo", "k"], 1, ["tock", "take"], "tomó o llevó", ""),
    ("book", "oo", ["b", "oo", "k"], 1, ["vook", "beek"], "libro", ""),
    ("foot", "oo", ["f", "oo", "t"], 1, ["fote", "feet"], "pie", ""),
    ("wood", "oo", ["w", "oo", "d"], 1, ["wode", "wade"], "madera", ""),
    ("cook", "oo", ["c", "oo", "k"], 1, ["cake", "keek"], "cocinar o cocinero", ""),
    ("stood", "oo", ["st", "oo", "d"], 1, ["stode", "steed"], "se paró o estuvo de pie", ""),
    ("hood", "oo", ["h", "oo", "d"], 1, ["hoad", "heed"], "capucha", ""),
    ("wool", "oo", ["w", "oo", "l"], 1, ["wole", "wail"], "lana", ""),
    ("shook", "oo", ["sh", "oo", "k"], 1, ["shoke", "shake"], "sacudió o tembló", ""),
    # ew
    ("new", "ew", ["n", "ew"], 1, ["now", "nay"], "nuevo", ""),
    ("few", "ew", ["f", "ew"], 1, ["fow", "fee"], "pocos", ""),
    ("news", "ew", ["n", "ew", "s"], 1, ["nows", "nays"], "noticias", ""),
    ("knew", "ew", ["kn", "ew"], 1, ["know", "knee"], "sabía o conocía", ""),
    ("crew", "ew", ["cr", "ew"], 1, ["crow", "cray"], "tripulación o equipo", ""),
    ("grew", "ew", ["gr", "ew"], 1, ["grow", "gray"], "creció", ""),
    ("drew", "ew", ["dr", "ew"], 1, ["drow", "dray"], "dibujó", ""),
    ("threw", "ew", ["thr", "ew"], 1, ["throw", "three"], "lanzó o tiró", ""),
    ("flew", "ew", ["fl", "ew"], 1, ["flow", "flee"], "voló", ""),
    ("blew", "ew", ["bl", "ew"], 1, ["vlew", "blee"], "sopló", ""),
    ("chew", "ew", ["ch", "ew"], 1, ["shew", "chee"], "masticar", ""),
    ("stew", "ew", ["st", "ew"], 1, ["stow", "stay"], "guiso o estofado", ""),
    ("dew", "ew", ["d", "ew"], 1, ["dow", "day"], "rocío", ""),
    # ue
    ("true", "ue", ["tr", "ue"], 1, ["troe", "tree"], "verdadero o cierto", ""),
    ("due", "ue", ["d", "ue"], 1, ["doe", "day"], "para entregar o pendiente", ""),
    ("blue", "ue", ["bl", "ue"], 1, ["bloe", "blay"], "azul", ""),
    ("clue", "ue", ["cl", "ue"], 1, ["cloe", "clay"], "pista", ""),
    ("glue", "ue", ["gl", "ue"], 1, ["gloe", "glee"], "pegamento", ""),
    ("cue", "ue", ["c", "ue"], 1, ["coe", "key"], "señal", ""),
    ("hue", "ue", ["h", "ue"], 1, ["how", "hay"], "tono o matiz", ""),
    # review: ea says short e (head); taught with no lock
    ("head", "ea_short", ["h", "ea", "d"], 1, ["heed", "had"], "cabeza", ""),
    ("bread", "ea_short", ["br", "ea", "d"], 1, ["breed", "brad"], "pan", ""),
    ("spread", "ea_short", ["spr", "ea", "d"], 1, ["spreed", "sprad"], "esparcir o untar", ""),
    ("thread", "ea_short", ["thr", "ea", "d"], 1, ["threed", "thrad"], "hilo", ""),
    ("breath", "ea_short", ["br", "ea", "th"], 1, ["breeth", "brath"], "aliento", ""),
    ("health", "ea_short", ["h", "ea", "l", "th"], 1, ["heelth", "hilth"], "salud", ""),
    ("wealth", "ea_short", ["w", "ea", "l", "th"], 1, ["weelth", "wilth"], "riqueza", ""),
    ("sweat", "ea_short", ["sw", "ea", "t"], 1, ["sweet", "swat"], "sudor o sudar", ""),
    ("meant", "ea_short", ["m", "ea", "n", "t"], 1, ["mant", "mount"], "quiso decir", ""),
    ("threat", "ea_short", ["thr", "ea", "t"], 1, ["threet", "throat"], "amenaza", ""),
    ("deaf", "ea_short", ["d", "ea", "f"], 1, ["deef", "daf"], "sordo", ""),
    ("dread", "ea_short", ["dr", "ea", "d"], 1, ["dreed", "drad"], "miedo o temor", ""),
]
# rune, pattern, tiles, target tile index, [near, far]. oo runes use the moon sound. No ea runes (two sounds).
RUNES = [
    ("hoosh", "oo", ["h", "oo", "sh"], 1, ["hoash", "haish"]),
    ("groob", "oo", ["gr", "oo", "b"], 1, ["grobe", "grabe"]),
    ("glooch", "oo", ["gl", "oo", "ch"], 1, ["gloach", "glaich"]),
    ("smoon", "oo", ["sm", "oo", "n"], 1, ["smone", "smane"]),
    ("cloof", "oo", ["cl", "oo", "f"], 1, ["clofe", "clafe"]),
    ("croob", "oo", ["cr", "oo", "b"], 1, ["crobe", "crabe"]),
    ("troof", "oo", ["tr", "oo", "f"], 1, ["trofe", "trafe"]),
    ("snew", "ew", ["sn", "ew"], 1, ["snow", "snay"]),
    ("twew", "ew", ["tw", "ew"], 1, ["twow", "tway"]),
    ("frue", "ue", ["fr", "ue"], 1, ["froe", "fray"]),
    ("smue", "ue", ["sm", "ue"], 1, ["smoe", "smay"]),
    ("strue", "ue", ["str", "ue"], 1, ["stroe", "stray"]),
    # review runes: oa, ai, oi
    ("snoak", "oa", ["sn", "oa", "k"], 1, ["snock", "snack"]),
    ("thoab", "oa", ["th", "oa", "b"], 1, ["thob", "thab"]),
    ("stoab", "oa", ["st", "oa", "b"], 1, ["stob", "steb"]),
    ("boach", "oa", ["b", "oa", "ch"], 1, ["botch", "batch"]),
    ("thaid", "ai", ["th", "ai", "d"], 1, ["thad", "thed"]),
    ("glaim", "ai", ["gl", "ai", "m"], 1, ["glam", "glom"]),
    ("paif", "ai", ["p", "ai", "f"], 1, ["paf", "pef"]),
    ("praif", "ai", ["pr", "ai", "f"], 1, ["praf", "pref"]),
    ("thoist", "oi", ["th", "oi", "st"], 1, ["thost", "thaist"]),
    ("gloik", "oi", ["gl", "oi", "k"], 1, ["gloke", "glake"]),
    ("doip", "oi", ["d", "oi", "p"], 1, ["doap", "dape"]),
    ("gloin", "oi", ["gl", "oi", "n"], 1, ["glone", "glane"]),
]
# Sound spellings for made-up words and choices (and choices whose spelling a voice might misread).
OVERRIDE = {
    "fode": "foʊd", "soan": "soʊn", "proaf": "pɹoʊf", "preef": "pɹif", "toal": "toʊl", "roaf": "ɹoʊf",
    "toath": "toʊθ", "spone": "spoʊn", "scape": "skeɪp", "voot": "vut", "vloom": "vlum", "bleem": "blim",
    "vooth": "vuθ", "beeth": "biθ", "smoath": "smoʊð", "smeeth": "smið", "goad": "goʊd", "loak": "loʊk",
    "tock": "tɑk", "vook": "vʊk", "beek": "bik", "fote": "foʊt", "wode": "woʊd", "keek": "kik", "stode": "stoʊd",
    "hoad": "hoʊd", "wole": "woʊl", "shoke": "ʃoʊk", "now": "naʊ", "fow": "faʊ", "nows": "naʊz", "nays": "neɪz",
    "drow": "dɹoʊ", "mon": "mɑn", "vlew": "vlu", "blee": "bli", "shew": "ʃu", "chee": "tʃi", "stow": "stoʊ", "dow": "daʊ",
    "troe": "tɹoʊ", "bloe": "bloʊ", "blay": "bleɪ", "cloe": "kloʊ", "gloe": "gloʊ", "coe": "koʊ",
    "spreed": "spɹid", "sprad": "spɹæd", "threed": "θɹid", "thrad": "θɹæd", "breeth": "bɹiθ", "brath": "bɹæθ",
    "heelth": "hilθ", "hilth": "hɪlθ", "weelth": "wilθ", "wilth": "wɪlθ", "mant": "mænt",
    "threet": "θɹit", "deef": "dif", "daf": "dæf", "dreed": "dɹid", "drad": "dɹæd", "brad": "bɹæd",
    "hoosh": "huʃ", "hoash": "hoʊʃ", "haish": "heɪʃ", "groob": "gɹub", "grobe": "gɹoʊb", "grabe": "gɹeɪb",
    "glooch": "glutʃ", "gloach": "gloʊtʃ", "glaich": "gleɪtʃ", "smoon": "smun", "smone": "smoʊn", "smane": "smeɪn",
    "cloof": "kluf", "clofe": "kloʊf", "clafe": "kleɪf", "croob": "kɹub", "crobe": "kɹoʊb", "crabe": "kɹeɪb",
    "troof": "tɹuf", "trofe": "tɹoʊf", "trafe": "tɹeɪf", "snew": "snu", "snay": "sneɪ", "twew": "twu", "twow": "twoʊ",
    "tway": "tweɪ", "frue": "fɹu", "froe": "fɹoʊ", "smue": "smu", "smoe": "smoʊ", "smay": "smeɪ", "strue": "stɹu",
    "stroe": "stɹoʊ", "snoak": "snoʊk", "snock": "snɑk", "thoab": "θoʊb", "thob": "θɑb", "thab": "θæb",
    "stoab": "stoʊb", "stob": "stɑb", "steb": "stɛb", "boach": "boʊtʃ", "thaid": "θeɪd", "thad": "θæd",
    "thed": "θɛd", "glaim": "gleɪm", "glom": "glɑm", "paif": "peɪf", "paf": "pæf", "pef": "pɛf", "praif": "pɹeɪf",
    "praf": "pɹæf", "pref": "pɹɛf", "thoist": "θɔɪst", "thost": "θɑst", "thaist": "θeɪst", "gloik": "glɔɪk",
    "gloke": "gloʊk", "glake": "gleɪk", "doip": "dɔɪp", "doap": "doʊp", "dape": "deɪp", "gloin": "glɔɪn",
    "glone": "gloʊn", "glane": "gleɪn",
}


def vowel_sound(w, p):
    if p == "ea_short":
        return "e"
    if w in BOOK:
        return "oo_book"
    if w in YOO:
        return "u_e"
    return "u_e_oo"


def build(studio_dump):
    d = json.load(open(studio_dump, encoding="utf-8"))
    plan = json.load(open(os.path.join(ROOT, "docs", "word-plan.json"), encoding="utf-8"))
    real, runes = [], []
    for (w, p, t, idx, o, es, fl) in REAL:
        e = dict(w=w, kind="real", pattern=p, tiles=t, targetTileIdx=idx, options=o, es=es)
        if "c" in fl.split():
            e["cognate"] = True
        e["vowelSound"] = vowel_sound(w, p)
        real.append(e)
    for (w, p, t, idx, o) in RUNES:
        r = dict(w=w, kind="rune", pattern=p, tiles=t, targetTileIdx=idx, options=o, azureRef=w)
        if p in ("oo", "ew", "ue"):
            r["vowelSound"] = "u_e_oo"
        if p in ("oa", "ai", "oi"):
            r["review"] = True
        runes.append(r)
    plan_lv = {lv["id"]: lv for lv in plan["levels"]}
    for lid in ("w3-l4", "w3-l5", "w3-l6", "w4-l1", "w4-l2", "w4-l3"):
        d["levels"][lid]["plan"] = True
        d["levels"][lid]["world"] = 3
        d["levels"][lid]["teaches"] = []
    d["levels"]["w3-l5"]["teaches"] = ["blend2", "emark", "br", "cr", "dr", "tr", "pr", "gl", "pl", "sl", "sm", "sn",
                                       "sw", "sk", "sc", "fl", "tw", "qu"]
    d["levels"]["w3-l4"]["teaches"] = ["blendF", "lp", "ft", "xt", "sk_end", "st_end"]
    for lid in ("w4-l1", "w4-l2", "w4-l3"):
        d["levels"][lid]["world"] = 4
        d["levels"][lid]["teaches"] = plan_lv[lid]["teaches"]
    swaps = [dict(w=e["w"], options=e["options"]) for e in real + runes]
    d["levels"][LEVEL_ID] = dict(worldId="w4", num=LEVEL_NUM, name=LEVEL_NAME, vowels=LOCKS,
                                 teaches=plan_lv[LEVEL_ID]["teaches"], plan=True, world=4, realWords=real,
                                 runes=runes, swapSets=swaps)
    if LEVEL_ID not in d["order"]:
        d["order"].append(LEVEL_ID)
    for lv in plan["levels"]:
        if lv["id"] in ("w3-l4", "w3-l5", "w3-boss", "w4-l1", "w4-l2", "w4-l3", LEVEL_ID):
            continue
        d["levels"][lv["id"]] = dict(worldId=f"w{lv['world']}", num=0, name=lv["name"], vowels=lv["locks"],
                                     teaches=lv["teaches"], plan=True, world=lv["world"], realWords=lv["realWords"],
                                     runes=lv["runes"], swapSets=lv["swapSets"])
        d["order"].append(lv["id"])
    d["heart"] = plan["heart"]
    return d, real, runes


def sound_spelling(w, cmu):
    import w3l4_list as L4
    if w in OVERRIDE:
        return OVERRIDE[w]
    return L4.cmu_ipa(w, cmu) or L4.letters_ipa(w)


def ts_rows(real, runes):
    def row(e):
        parts = ["w: '%s'" % e["w"], "kind: '%s'" % e["kind"], "pattern: '%s'" % e["pattern"],
                 "tiles: [%s]" % ", ".join("'%s'" % t for t in e["tiles"]), "targetTileIdx: %d" % e["targetTileIdx"],
                 "options: [%s]" % ", ".join("'%s'" % o for o in e["options"])]
        if e["kind"] == "real":
            parts.append("es: %s" % json.dumps(e["es"], ensure_ascii=False).replace('"', "'"))
            if e.get("cognate"):
                parts.append("cognate: true")
        else:
            parts.append("azureRef: '%s'" % e["w"])
        if e.get("vowelSound"):
            parts.append("vowelSound: '%s'" % e["vowelSound"])
        return "  { " + ", ".join(parts) + " },"
    out = ["// Written by tools/studio-tests/w4l4_list.py --ts. Copy exactly; do not retype, reorder or fix any row.",
           "export const W4_L4_REAL_WORDS: WordEntry[] = ["]
    out += [row(e) for e in real]
    out += ["];", "", "export const W4_L4_RUNES: WordEntry[] = ["]
    out += [row(e) for e in runes]
    out += ["];", ""]
    return "\n".join(out)


def main():
    d, real, runes = build(os.path.join(WORK, "studio_words.json"))
    out = os.path.join(WORK, "studio_words_w4l4.json")
    json.dump(d, open(out, "w", encoding="utf-8"), indent=1)
    man = json.load(open(os.path.join(STUDIO, "public/assets/audio/words/manifest.json")))["en"]
    import cmudict
    cmu = cmudict.dict()
    new_words = [e["w"] for e in real if e["w"] not in man]
    seen = set(new_words)
    choices = []
    for e in real:
        for x in e["options"]:
            if x not in man and x not in seen:
                seen.add(x)
                choices.append(x)
    rn = [e["w"] for e in runes if e["w"] not in man]
    seen |= set(rn)
    rch = []
    for e in runes:
        for x in e["options"]:
            if x not in man and x not in seen:
                seen.add(x)
                rch.append(x)
    need = new_words + choices + rn + rch
    print("Real words: %d. Runes: %d." % (len(real), len(runes)))
    print("New clips: %d (words %d, choices %d, runes %d, rune choices %d)" %
          (len(need), len(new_words), len(choices), len(rn), len(rch)))
    ipa_path = os.path.join(ROOT, "docs", "drafts", IPA_OUT)
    if "--ipa" in sys.argv:
        ipa_path = sys.argv[sys.argv.index("--ipa") + 1]
    existing = json.load(open(os.path.join(ROOT, "docs", "word-ipa.json"), encoding="utf-8"))
    add = {x: sound_spelling(x, cmu) for x in need if x not in existing}
    os.makedirs(os.path.dirname(ipa_path), exist_ok=True)
    body = ",\n".join("%s: %s" % (json.dumps(k, ensure_ascii=False), json.dumps(v, ensure_ascii=False))
                      for k, v in add.items())
    open(ipa_path, "w", encoding="utf-8").write("{\n" + body + "\n}\n")
    print("Sound spellings written to", ipa_path, "(%d entries)" % len(add))
    if "--ts" in sys.argv:
        p = os.path.join(ROOT, OUT_TS)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w", encoding="utf-8").write(ts_rows(real, runes))
        print("Wrote", p)
    if "--prompt" in sys.argv:
        print("\nWORDS:", ", ".join(new_words), "(%d)" % len(new_words))
        print("CHOICES:", ", ".join(choices), "(%d)" % len(choices))
        print("RUNES:", ", ".join(rn), "(%d)" % len(rn))
        print("RUNE CHOICES:", ", ".join(rch), "(%d)" % len(rch))
        return 0
    return subprocess.call([sys.executable, "-I", os.path.join(HERE, "word_check.py"), out])


if __name__ == "__main__":
    sys.exit(main())
