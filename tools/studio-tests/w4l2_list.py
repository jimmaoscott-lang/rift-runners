"""W4-L2 The Mirror Shoals word list (Claude, Dec 11, prompt S-166). Long i and long o vowel teams (igh, oa), the two
sounds of ow (snow, cow) and ou (cloud). Adds it to the Studio dump after w4-l1, adds every planned level after it (so a
rune that is a real word later in the game is caught), runs word_check.py on the result, lists the clips missing from
the word manifest, and writes the sound spelling of every new clip. Pool from docs/WORD-PLAN.md (tiles from
word-plan.json).

Run:
  tsx dump_words.ts   (from the Studio folder; writes studio_words.json)
  python3 -I tools/studio-tests/w4l2_list.py [--prompt] [--ts] [--ipa FILE]
  --prompt  prints the word block and the clip lists for the prompt text.
  --ts      writes the level's word arrays as TypeScript to studio-code/S-166/w4l2-words.ts.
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

LEVEL_ID = "w4-l2"
LEVEL_NUM = 2
LEVEL_NAME = "The Mirror Shoals"
LOCKS = ["igh", "oa", "ow", "ou"]
OUT_TS = os.path.join("studio-code", "S-166", "w4l2-words.ts")
IPA_OUT = "w4l2-word-ipa.json"
# vowelSound: the sound each team says, and the clip its tile plays. igh says long i (i_e), oa long o (o_e). ow says
# long o (o_e) in snow and ow (ow_cow, a new clip) in cow; ou says ow (ow_cow).
VS = {"igh": "i_e", "oa": "o_e", "ow": "o_e", "ou": "ow_cow"}
OW_COW = {"how", "now", "down", "town", "brown", "crown", "crowd"}

# word, pattern, tiles, target tile index, [near choice, far choice], Spanish, flags (c = cognate)
# Near choice: the team's likely misreading in the same frame (short i for igh, short o for oa, the other sound of ow,
# long o for ou), so the team is what is heard. Required Spanish swap sets (WORD-PLAN.md): coach, show, shout (sh/ch);
# bright, boat, bowl, brown (b/v).
REAL = [
    # igh
    ("right", "igh", ["r", "igh", "t"], 1, ["rit", "rote"], "correcto o derecha", ""),
    ("high", "igh", ["h", "igh"], 1, ["hit", "hay"], "alto", ""),
    ("might", "igh", ["m", "igh", "t"], 1, ["mit", "moat"], "podría o fuerza", ""),
    ("night", "igh", ["n", "igh", "t"], 1, ["nit", "note"], "noche", ""),
    ("light", "igh", ["l", "igh", "t"], 1, ["lit", "late"], "luz", ""),
    ("fight", "igh", ["f", "igh", "t"], 1, ["fit", "fate"], "pelear o pelea", ""),
    ("flight", "igh", ["fl", "igh", "t"], 1, ["flit", "flute"], "vuelo", ""),
    ("bright", "igh", ["br", "igh", "t"], 1, ["vright", "broat"], "brillante", ""),
    ("tight", "igh", ["t", "igh", "t"], 1, ["tat", "tote"], "apretado", ""),
    ("sight", "igh", ["s", "igh", "t"], 1, ["sit", "soat"], "vista", ""),
    ("slight", "igh", ["sl", "igh", "t"], 1, ["slit", "slate"], "leve o pequeño", ""),
    ("sigh", "igh", ["s", "igh"], 1, ["sib", "say"], "suspiro o suspirar", ""),
    ("fright", "igh", ["fr", "igh", "t"], 1, ["frit", "frote"], "susto", ""),
    # oa
    ("road", "oa", ["r", "oa", "d"], 1, ["rod", "raid"], "camino o carretera", ""),
    ("goal", "oa", ["g", "oa", "l"], 1, ["gol", "gale"], "meta u objetivo", "c"),
    ("coach", "oa", ["c", "oa", "ch"], 1, ["coash", "ceech"], "entrenador", ""),
    ("coast", "oa", ["c", "oa", "st"], 1, ["cost", "cast"], "costa", "c"),
    ("boat", "oa", ["b", "oa", "t"], 1, ["voat", "beet"], "barco o bote", ""),
    ("load", "oa", ["l", "oa", "d"], 1, ["lod", "laid"], "carga o cargar", ""),
    ("coal", "oa", ["c", "oa", "l"], 1, ["col", "kale"], "carbón", ""),
    ("coat", "oa", ["c", "oa", "t"], 1, ["cot", "cat"], "abrigo", ""),
    ("throat", "oa", ["thr", "oa", "t"], 1, ["throt", "threat"], "garganta", ""),
    ("oak", "oa", ["oa", "k"], 0, ["ock", "ache"], "roble", ""),
    ("soap", "oa", ["s", "oa", "p"], 1, ["sop", "sap"], "jabón", ""),
    ("goat", "oa", ["g", "oa", "t"], 1, ["got", "gate"], "cabra", ""),
    ("toast", "oa", ["t", "oa", "st"], 1, ["tost", "taste"], "pan tostado", ""),
    ("float", "oa", ["fl", "oa", "t"], 1, ["flot", "flat"], "flotar", ""),
    ("roast", "oa", ["r", "oa", "st"], 1, ["rost", "rust"], "asar", ""),
    # ow (snow): long o
    ("show", "ow", ["sh", "ow"], 1, ["chow", "shai"], "mostrar o espectáculo", ""),
    ("low", "ow", ["l", "ow"], 1, ["lou", "lee"], "bajo", ""),
    ("grow", "ow", ["gr", "ow"], 1, ["grou", "gree"], "crecer", ""),
    ("slow", "ow", ["sl", "ow"], 1, ["slou", "slay"], "lento", ""),
    ("throw", "ow", ["thr", "ow"], 1, ["thray", "three"], "lanzar", ""),
    ("snow", "ow", ["sn", "ow"], 1, ["snou", "snee"], "nieve", ""),
    ("bowl", "ow", ["b", "ow", "l"], 1, ["vowl", "bail"], "tazón", ""),
    ("own", "ow", ["ow", "n"], 0, ["oun", "in"], "propio", ""),
    # ow (cow): the ow sound
    ("how", "ow", ["h", "ow"], 1, ["hoa", "hay"], "cómo", ""),
    ("now", "ow", ["n", "ow"], 1, ["noa", "nay"], "ahora", ""),
    ("down", "ow", ["d", "ow", "n"], 1, ["doan", "dean"], "abajo", ""),
    ("town", "ow", ["t", "ow", "n"], 1, ["tone", "teen"], "pueblo", ""),
    ("brown", "ow", ["br", "ow", "n"], 1, ["vrown", "breen"], "café o marrón", ""),
    ("crown", "ow", ["cr", "ow", "n"], 1, ["crone", "crane"], "corona", ""),
    ("crowd", "ow", ["cr", "ow", "d"], 1, ["crode", "creed"], "multitud", ""),
    # ou
    ("out", "ou", ["ou", "t"], 0, ["oat", "eat"], "afuera", ""),
    ("house", "ou", ["h", "ou", "se"], 1, ["hoas", "hiss"], "casa", ""),
    ("found", "ou", ["f", "ou", "nd"], 1, ["fond", "fund"], "encontró", ""),
    ("south", "ou", ["s", "ou", "th"], 1, ["soath", "seeth"], "sur", ""),
    ("ground", "ou", ["gr", "ou", "nd"], 1, ["grond", "grand"], "suelo", ""),
    ("sound", "ou", ["s", "ou", "nd"], 1, ["sond", "sand"], "sonido", ""),
    ("round", "ou", ["r", "ou", "nd"], 1, ["rond", "rand"], "redondo", ""),
    ("mouth", "ou", ["m", "ou", "th"], 1, ["moath", "math"], "boca", ""),
    ("proud", "ou", ["pr", "ou", "d"], 1, ["prode", "prod"], "orgulloso", ""),
    ("count", "ou", ["c", "ou", "n", "t"], 1, ["coant", "cant"], "contar", ""),
    ("loud", "ou", ["l", "ou", "d"], 1, ["lode", "lid"], "fuerte (sonido)", ""),
    ("cloud", "ou", ["cl", "ou", "d"], 1, ["clode", "clad"], "nube", ""),
    ("mouse", "ou", ["m", "ou", "se"], 1, ["moas", "mass"], "ratón", ""),
    ("shout", "ou", ["sh", "ou", "t"], 1, ["chout", "sheet"], "gritar", ""),
    ("scout", "ou", ["sc", "ou", "t"], 1, ["scoat", "skate"], "explorador", ""),
    ("sprout", "ou", ["spr", "ou", "t"], 1, ["sproat", "sprite"], "brote", ""),
]
# rune, pattern, tiles, target tile index, [near, far]. No ow runes: a made-up ow word has no right sound.
RUNES = [
    ("clight", "igh", ["cl", "igh", "t"], 1, ["clet", "clot"]),
    ("jight", "igh", ["j", "igh", "t"], 1, ["jit", "jot"]),
    ("thight", "igh", ["th", "igh", "t"], 1, ["thet", "thut"]),
    ("chight", "igh", ["ch", "igh", "t"], 1, ["chit", "chat"]),
    ("gright", "igh", ["gr", "igh", "t"], 1, ["grit", "grat"]),
    ("glight", "igh", ["gl", "igh", "t"], 1, ["glit", "glat"]),
    ("cligh", "igh", ["cl", "igh"], 1, ["clee", "clay"]),
    ("smigh", "igh", ["sm", "igh"], 1, ["smee", "smay"]),
    ("thoach", "oa", ["th", "oa", "ch"], 1, ["thotch", "thatch"]),
    ("smoan", "oa", ["sm", "oa", "n"], 1, ["smon", "sman"]),
    ("noaf", "oa", ["n", "oa", "f"], 1, ["nof", "naf"]),
    ("droach", "oa", ["dr", "oa", "ch"], 1, ["drotch", "dratch"]),
    ("smoal", "oa", ["sm", "oa", "l"], 1, ["smol", "smal"]),
    ("troat", "oa", ["tr", "oa", "t"], 1, ["trot", "trat"]),
    ("snoad", "oa", ["sn", "oa", "d"], 1, ["snod", "snad"]),
    ("bround", "ou", ["br", "ou", "nd"], 1, ["brond", "brand"]),
    ("houn", "ou", ["h", "ou", "n"], 1, ["hon", "han"]),
    ("snoun", "ou", ["sn", "ou", "n"], 1, ["snon", "snan"]),
    ("clouch", "ou", ["cl", "ou", "ch"], 1, ["cloach", "clatch"]),
    ("stoud", "ou", ["st", "ou", "d"], 1, ["stod", "stad"]),
    ("flound", "ou", ["fl", "ou", "nd"], 1, ["flond", "fland"]),
    ("loun", "ou", ["l", "ou", "n"], 1, ["lon", "lan"]),
]
# Sound spellings for made-up words and choices (and choices whose spelling a voice might misread).
OVERRIDE = {
    "rit": "ɹɪt", "tat": "tæt", "mit": "mɪt", "soat": "soʊt", "sib": "sɪb", "frit": "fɹɪt", "frote": "fɹoʊt",
    "vright": "vɹaɪt", "broat": "bɹoʊt", "gol": "gɑl", "coash": "koʊʃ", "ceech": "sitʃ", "voat": "voʊt", "lod": "lɑd",
    "col": "kɑl", "throt": "θɹɑt", "ock": "ɑk", "tost": "tɑst", "flot": "flɑt", "rost": "ɹɑst", "chow": "tʃaʊ",
    "shai": "ʃaɪ", "lou": "laʊ", "grou": "gɹaʊ", "gree": "gɹi", "slou": "slaʊ", "thray": "θɹeɪ", "snou": "snaʊ",
    "snee": "sni", "vowl": "voʊl", "oun": "aʊn", "hoa": "hoʊ", "noa": "noʊ", "doan": "doʊn", "vrown": "vɹaʊn",
    "breen": "bɹin", "crode": "kɹoʊd", "hoas": "hoʊs", "soath": "soʊθ", "seeth": "siθ", "grond": "gɹɑnd",
    "sond": "sɑnd", "rond": "ɹɑnd", "moath": "moʊθ", "prode": "pɹoʊd", "coant": "koʊnt", "clode": "kloʊd",
    "moas": "moʊs", "chout": "tʃaʊt", "scoat": "skoʊt", "sproat": "spɹoʊt",
    "clight": "klaɪt", "clet": "klɛt", "jight": "dʒaɪt", "jit": "dʒɪt", "jot": "dʒɑt", "thight": "θaɪt", "thet": "θɛt",
    "thut": "θʌt", "chight": "tʃaɪt", "gright": "gɹaɪt", "grat": "gɹæt", "glight": "glaɪt", "glit": "glɪt",
    "glat": "glæt", "cligh": "klaɪ", "clee": "kli", "smigh": "smaɪ", "smee": "smi", "smay": "smeɪ",
    "thoach": "θoʊtʃ", "thotch": "θɑtʃ", "smoan": "smoʊn", "smon": "smɑn", "sman": "smæn", "noaf": "noʊf",
    "nof": "nɑf", "naf": "næf", "droach": "dɹoʊtʃ", "drotch": "dɹɑtʃ", "dratch": "dɹætʃ", "smoal": "smoʊl",
    "smol": "smɑl", "smal": "smæl", "troat": "tɹoʊt", "trat": "tɹæt", "snoad": "snoʊd", "snod": "snɑd",
    "snad": "snæd", "bround": "bɹaʊnd", "brond": "bɹɑnd", "houn": "haʊn", "hon": "hɑn", "han": "hæn",
    "snoun": "snaʊn", "snon": "snɑn", "snan": "snæn", "clouch": "klaʊtʃ", "cloach": "kloʊtʃ", "clatch": "klætʃ",
    "stoud": "staʊd", "stod": "stɑd", "stad": "stæd", "flound": "flaʊnd", "flond": "flɑnd", "fland": "flænd",
    "loun": "laʊn", "lon": "lɑn", "lan": "læn",
}


def build(studio_dump):
    d = json.load(open(studio_dump, encoding="utf-8"))
    plan = json.load(open(os.path.join(ROOT, "docs", "word-plan.json"), encoding="utf-8"))
    real, runes = [], []
    for (w, p, t, idx, o, es, fl) in REAL:
        e = dict(w=w, kind="real", pattern=p, tiles=t, targetTileIdx=idx, options=o, es=es)
        if "c" in fl.split():
            e["cognate"] = True
        e["vowelSound"] = "ow_cow" if w in OW_COW else VS[p]
        real.append(e)
    for (w, p, t, idx, o) in RUNES:
        runes.append(dict(w=w, kind="rune", pattern=p, tiles=t, targetTileIdx=idx, options=o, azureRef=w,
                          vowelSound=VS[p]))
    plan_lv = {lv["id"]: lv for lv in plan["levels"]}
    for lid in ("w3-l4", "w3-l5", "w3-l6", "w4-l1"):
        d["levels"][lid]["plan"] = True
        d["levels"][lid]["world"] = 3
        d["levels"][lid]["teaches"] = []
    d["levels"]["w3-l5"]["teaches"] = ["blend2", "emark", "br", "cr", "dr", "tr", "pr", "gl", "pl", "sl", "sm", "sn",
                                       "sw", "sk", "sc", "fl", "tw", "qu"]
    d["levels"]["w3-l4"]["teaches"] = ["blendF", "lp", "ft", "xt", "sk_end", "st_end"]
    d["levels"]["w4-l1"]["world"] = 4
    d["levels"]["w4-l1"]["teaches"] = plan_lv["w4-l1"]["teaches"]
    swaps = [dict(w=e["w"], options=e["options"]) for e in real + runes]
    d["levels"][LEVEL_ID] = dict(worldId="w4", num=LEVEL_NUM, name=LEVEL_NAME, vowels=LOCKS,
                                 teaches=plan_lv[LEVEL_ID]["teaches"], plan=True, world=4, realWords=real,
                                 runes=runes, swapSets=swaps)
    if LEVEL_ID not in d["order"]:
        d["order"].append(LEVEL_ID)
    for lv in plan["levels"]:
        if lv["id"] in ("w3-l4", "w3-l5", "w3-boss", "w4-l1", LEVEL_ID):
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
        parts.append("vowelSound: '%s'" % e["vowelSound"])
        return "  { " + ", ".join(parts) + " },"
    out = ["// Written by tools/studio-tests/w4l2_list.py --ts. Copy exactly; do not retype, reorder or fix any row.",
           "export const W4_L2_REAL_WORDS: WordEntry[] = ["]
    out += [row(e) for e in real]
    out += ["];", "", "export const W4_L2_RUNES: WordEntry[] = ["]
    out += [row(e) for e in runes]
    out += ["];", ""]
    return "\n".join(out)


def main():
    d, real, runes = build(os.path.join(WORK, "studio_words.json"))
    out = os.path.join(WORK, "studio_words_w4l2.json")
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
