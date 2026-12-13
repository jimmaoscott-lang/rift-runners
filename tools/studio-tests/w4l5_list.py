"""W4-L5 The Leviathan Deep word list (Claude, Dec 13, prompt S-201). The World 4 boss level. Locks ea, ow, oo (the
teams with two sounds); the ea lock counts both ea sounds (head words carry pattern ea_short and count toward lock
ea). Pool from docs/WORD-PLAN.md section W4-BOSS: 69 real words, 23 runes. Words the Studio already has keep their
rows exactly (tiles, choices, Spanish, sound), except where the plan's Spanish swap sets need other choices (breath,
dream, heat). 21 words and all 23 runes are new rows. Adds the level to the Studio dump after w4-l4, adds every planned
level after it, runs word_check.py on the result, lists the clips missing from the word manifest, and writes the sound
spelling of every new clip.

Run:
  tsx dump_words.ts   (from the Studio folder; writes studio_words.json)
  python3 -I tools/studio-tests/w4l5_list.py [--prompt] [--ts] [--ipa FILE]
  --prompt  prints the word block and the clip lists for the prompt text.
  --ts      writes the level's word arrays as TypeScript to studio-code/S-201/w4l5-words.ts.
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

LEVEL_ID = "w4-l5"
LEVEL_NUM = 5
LEVEL_NAME = "The Leviathan Deep"
PLAN_ID = "w4-boss"
LOCKS = ["ea", "ow", "oo"]
OUT_TS = os.path.join("studio-code", "S-201", "w4l5-words.ts")
IPA_OUT = "w4l5-word-ipa.json"
BOOK = {"hook", "crook", "brook", "shook", "stood", "wool", "hood"}
COW = {"owl", "growl", "howl", "frown", "crowd", "brown", "cloud", "sound", "shout", "south"}
SOUND_BY_PATTERN = {"ea": "e_e", "ea_short": "e", "ow": "o_e", "oo": "u_e_oo", "ee": "e_e", "ai": "a_e", "ay": "a_e",
                    "igh": "i_e", "oa": "o_e", "ou": "ow_cow", "oi": "oi", "aw": "aw", "au": "aw", "ew": "u_e_oo",
                    "ue": "u_e_oo"}
# Rows the plan's Spanish swap sets change (the Studio's older row has other choices). word: [swap choice, far choice]
SWAP_OVERRIDE = {
    "breath": ["vreath", "broath"],
    "dream": ["drim", "droam"],
    "heat": ["hit", "hoot"],
}
# New real words: word: ([near, far], Spanish). Near: the likely misreading in the same frame; far: another vowel.
# Required Spanish swap sets (WORD-PLAN.md): shout (sh/ch, kept from World 4 Level 2), beast, breath, brown, blown, brook
# (b/v), beast, stream, dream, heat, seal (long e / short i).
NEW_REAL = {
    "beast": (["veast", "boast"], "bestia"),
    "stream": (["strim", "stroam"], "arroyo o corriente"),
    "seal": (["sil", "soal"], "foca o sello"),
    "leak": (["lake", "lock"], "gotear o fuga"),
    "glow": (["glou", "glay"], "brillar o brillo"),
    "flow": (["flou", "flay"], "fluir o corriente"),
    "grown": (["groun", "grin"], "crecido"),
    "owl": (["ole", "ill"], "búho"),
    "growl": (["grole", "grill"], "gruñir o gruñido"),
    "howl": (["hole", "hill"], "aullar o aullido"),
    "frown": (["frone", "freen"], "fruncir el ceño"),
    "blown": (["vlown", "blain"], "soplado"),
    "gloom": (["gloam", "gleem"], "penumbra o tristeza"),
    "doom": (["dome", "deem"], "perdición o destino"),
    "boom": (["boam", "beem"], "estruendo o auge"),
    "loom": (["loam", "lame"], "asomarse"),
    "hook": (["hoke", "hake"], "gancho"),
    "crook": (["croke", "crake"], "gancho o ladrón"),
    "brook": (["vrook", "breek"], "arroyo"),
    "reef": (["rif", "rafe"], "arrecife"),
    "foam": (["fom", "fame"], "espuma"),
}
# New runes: rune: [near, far] (short vowels, as the World 4 rune sets do; oo runes use the moon sound).
NEW_RUNES = {
    "cheel": ["chil", "chol"], "taist": ["tast", "tist"], "poaf": ["pof", "paf"], "shoid": ["shode", "shade"],
    "vight": ["vit", "vat"], "croist": ["crote", "crate"], "snaif": ["snaf", "snif"], "sloam": ["slom", "slam"],
    "floik": ["floke", "flake"], "smaid": ["smad", "smid"], "smouch": ["smoach", "smatch"],
    "droash": ["drosh", "drash"], "spawk": ["spouk", "spake"], "sleen": ["slin", "slan"], "joat": ["jot", "jat"],
    "leem": ["lim", "lam"], "snigh": ["snig", "snag"], "dreesh": ["drish", "drosh"],
    "ploon": ["plone", "plane"], "sloof": ["slofe", "slafe"], "throom": ["throme", "thrame"],
    "spoom": ["spome", "spame"], "gloof": ["glofe", "glafe"],
}
# Sound spellings for made-up words and choices whose spelling a voice might misread.
OVERRIDE = {
    "veast": "vist", "boast": "boʊst", "strim": "stɹɪm", "stroam": "stɹoʊm", "sil": "sɪl", "soal": "soʊl",
    "lake": "leɪk", "glou": "glaʊ", "glay": "gleɪ", "flou": "flaʊ", "flay": "fleɪ", "groun": "gɹaʊn", "grin": "gɹɪn",
    "ole": "oʊl", "grole": "gɹoʊl", "grill": "gɹɪl", "frone": "fɹoʊn", "freen": "fɹin", "vlown": "vloʊn",
    "blain": "bleɪn", "gloam": "gloʊm", "gleem": "glim", "dome": "doʊm", "deem": "dim", "boam": "boʊm", "beem": "bim",
    "loam": "loʊm", "hoke": "hoʊk", "hake": "heɪk", "croke": "kɹoʊk", "crake": "kɹeɪk", "vrook": "vɹʊk",
    "breek": "bɹik", "rif": "ɹɪf", "rafe": "ɹeɪf", "fom": "fɑm", "vreath": "vɹɛθ", "broath": "bɹoʊθ",
    "drim": "dɹɪm", "droam": "dɹoʊm", "hoot": "hut",
    "chil": "tʃɪl", "chol": "tʃɑl", "tast": "teɪst", "tist": "tɪst", "pof": "pɑf", "paf": "pæf", "shode": "ʃoʊd",
    "shade": "ʃeɪd", "vit": "vɪt", "vat": "væt", "crote": "kɹoʊt", "crate": "kɹeɪt", "snaf": "snæf", "snif": "snɪf",
    "slom": "slɑm", "slam": "slæm", "floke": "floʊk", "flake": "fleɪk", "smad": "smæd", "smid": "smɪd",
    "smoach": "smoʊtʃ", "smatch": "smætʃ", "drosh": "dɹɑʃ", "drash": "dɹæʃ", "spouk": "spaʊk", "spake": "speɪk",
    "slin": "slɪn", "slan": "slæn", "jot": "dʒɑt", "jat": "dʒæt", "lim": "lɪm", "lam": "læm", "snig": "snɪg",
    "snag": "snæg", "drish": "dɹɪʃ", "plone": "ploʊn", "plane": "pleɪn", "slofe": "sloʊf", "slafe": "sleɪf",
    "throme": "θɹoʊm", "thrame": "θɹeɪm", "spome": "spoʊm", "spame": "speɪm", "glofe": "gloʊf", "glafe": "gleɪf",
    "cheel": "tʃil", "taist": "teɪst", "poaf": "poʊf", "shoid": "ʃɔɪd", "vight": "vaɪt", "croist": "kɹɔɪst",
    "snaif": "sneɪf", "sloam": "sloʊm", "floik": "flɔɪk", "smaid": "smeɪd", "smouch": "smaʊtʃ", "droash": "dɹoʊʃ",
    "spawk": "spɔk", "sleen": "slin", "joat": "dʒoʊt", "leem": "lim", "snigh": "snaɪ", "dreesh": "dɹiʃ",
    "ploon": "plun", "sloof": "sluf", "throom": "θɹum", "spoom": "spum", "gloof": "gluf",
}


def vowel_sound(w, p):
    if p == "ea_short":
        return "e"
    if p == "oo":
        return "oo_book" if w in BOOK else "u_e_oo"
    if p in ("ou", "ow"):
        return "ow_cow" if w in COW else SOUND_BY_PATTERN[p]
    return SOUND_BY_PATTERN[p]


def build(studio_dump):
    d = json.load(open(studio_dump, encoding="utf-8"))
    plan = json.load(open(os.path.join(ROOT, "docs", "word-plan.json"), encoding="utf-8"))
    plan_lv = {lv["id"]: lv for lv in plan["levels"]}
    boss = plan_lv[PLAN_ID]
    old = {}
    for lid in d["order"]:
        for e in d["levels"][lid]["realWords"]:
            old[e["w"]] = e
    real, runes = [], []
    for pe in boss["realWords"]:
        w = pe["w"]
        if w in NEW_REAL:
            opts, es = NEW_REAL[w]
            e = dict(w=w, kind="real", pattern=pe["pattern"], tiles=pe["tiles"], targetTileIdx=pe["targetTileIdx"],
                     options=opts, es=es)
        else:
            o = old[w]
            e = dict(w=w, kind="real", pattern=o["pattern"], tiles=o["tiles"], targetTileIdx=o["targetTileIdx"],
                     options=SWAP_OVERRIDE.get(w, o["options"]), es=o["es"])
            if o.get("cognate"):
                e["cognate"] = True
            assert "".join(e["tiles"]) == w and e["pattern"] == pe["pattern"], w
        e["vowelSound"] = vowel_sound(w, e["pattern"])
        if "sayAlso" in old.get(w, {}):
            e["sayAlso"] = old[w]["sayAlso"]
        real.append(e)
    for pe in boss["runes"]:
        w = pe["w"]
        r = dict(w=w, kind="rune", pattern=pe["pattern"], tiles=pe["tiles"], targetTileIdx=pe["targetTileIdx"],
                 options=NEW_RUNES[w], azureRef=w, vowelSound=vowel_sound(w, pe["pattern"]))
        runes.append(r)
    for lid in ("w3-l4", "w3-l5", "w3-l6", "w4-l1", "w4-l2", "w4-l3", "w4-l4"):
        d["levels"][lid]["plan"] = True
        d["levels"][lid]["world"] = 3
        d["levels"][lid]["teaches"] = []
    d["levels"]["w3-l5"]["teaches"] = ["blend2", "emark", "br", "cr", "dr", "tr", "pr", "gl", "pl", "sl", "sm", "sn",
                                       "sw", "sk", "sc", "fl", "tw", "qu"]
    d["levels"]["w3-l4"]["teaches"] = ["blendF", "lp", "ft", "xt", "sk_end", "st_end"]
    for lid in ("w4-l1", "w4-l2", "w4-l3", "w4-l4"):
        d["levels"][lid]["world"] = 4
        d["levels"][lid]["teaches"] = plan_lv[lid]["teaches"]
    swaps = [dict(w=e["w"], options=e["options"]) for e in real + runes]
    d["levels"][LEVEL_ID] = dict(worldId="w4", num=LEVEL_NUM, name=LEVEL_NAME, vowels=LOCKS,
                                 teaches=boss["teaches"], plan=True, world=4, realWords=real,
                                 runes=runes, swapSets=swaps)
    if LEVEL_ID not in d["order"]:
        d["order"].append(LEVEL_ID)
    for lv in plan["levels"]:
        if lv["id"] in ("w3-l4", "w3-l5", "w3-boss", "w4-l1", "w4-l2", "w4-l3", "w4-l4", PLAN_ID):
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
        if e.get("sayAlso"):
            parts.append("sayAlso: [%s]" % ", ".join("'%s'" % a for a in e["sayAlso"]))
        if e.get("vowelSound"):
            parts.append("vowelSound: '%s'" % e["vowelSound"])
        return "  { " + ", ".join(parts) + " },"
    out = ["// Written by tools/studio-tests/w4l5_list.py --ts. Copy exactly; do not retype, reorder or fix any row.",
           "export const W4_L5_REAL_WORDS: WordEntry[] = ["]
    out += [row(e) for e in real]
    out += ["];", "", "export const W4_L5_RUNES: WordEntry[] = ["]
    out += [row(e) for e in runes]
    out += ["];", ""]
    return "\n".join(out)


def main():
    d, real, runes = build(os.path.join(WORK, "studio_words.json"))
    out = os.path.join(WORK, "studio_words_w4l5.json")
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
