"""W5-L1 Cinder Gate word list (Claude, Dec 15, prompt S-233). The first level of World 5. Locks ar and or, the first
r-controlled vowels. Pool from docs/word-plan.json (level w5-l1, the same rows as docs/WORD-PLAN.md): 60 real words
(30 ar, 30 or) and 20 runes (10 a side), rune share 0.25. Every row here is new; the tiles and target tile come from the
word plan, the tap choices and Spanish from the tables below.

Tap choices (Claude's call, docs/DESIGN.md section 22):
- Near choice: the same frame with the other r-controlled vowel (part: port, form: farm), so the tap check tests the
  ar against or contrast the level teaches. Where that word is rude, is a rune of this level or sounds the same as
  the word, the near choice is a sh/ch or b/v swap or the ur frame.
- Far choice: the same frame with ur (the next level's sound), or a short vowel.
- Six of the word plan's seven Spanish swap sets are used as written (march, charge, sharp, charm, bar, born). The
  seventh (chart) is not: its swap choice is a rude slang word, so chart gets chort and churt.
- for is never offered against four or fore, or is never offered against oar or ore, and no choice sounds the same
  as its word.

Adds the level to the Studio dump after w4-l5, adds every planned level after it, runs word_check.py on the result,
lists the clips missing from the word manifest, and writes the sound spelling of every new clip.

Run:
  tsx dump_words.ts   (from the Studio folder; writes studio_words.json)
  python3 -I tools/studio-tests/w5l1_list.py [--prompt] [--ts] [--ipa FILE]
  --prompt  prints the clip lists for the prompt text.
  --ts      writes the level's word arrays as TypeScript to studio-code/S-233/w5l1-words.ts.
Paths: RR_WORK (default /home/claude/tests), RR_STUDIO (default /home/claude/jimmaoscott-lang/rift-runners-studio).
"""
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
WORK = os.environ.get("RR_WORK", "/home/claude/tests")
STUDIO = os.environ.get("RR_STUDIO", "/home/claude/jimmaoscott-lang/rift-runners-studio")
sys.path.insert(0, HERE)

LEVEL_ID = "w5-l1"
LEVEL_NAME = "Cinder Gate"
LOCKS = ["ar", "or"]
OUT_TS = os.path.join("studio-code", "S-233", "w5l1-words.ts")
IPA_OUT = "w5l1-word-ipa.json"
COGNATES = {"art", "form", "force", "port", "sport", "fort", "norm", "north", "march"}
# The word plan's swap sets used as written (word: [swap choice, far choice]).
PLAN_SWAPS = {"march", "charge", "sharp", "charm", "bar", "born"}

# word: ([near, far], Spanish, English meaning). The meaning goes to WORD_GLOSSES (ellSpanish.ts).
REAL = {
    "part": (["port", "purt"], "parte", "A piece of something."),
    "start": (["stort", "sturt"], "empezar o comienzo", "To begin."),
    "hard": (["hord", "hurd"], "duro o difícil", "Not soft, or not easy."),
    "far": (["for", "fur"], "lejos", "A long way off."),
    "car": (["cor", "cur"], "carro o coche", "A thing with four wheels that you drive."),
    "large": (["lorge", "lurge"], "grande", "Big."),
    "art": (["ort", "urt"], "arte", "Things people make to be looked at, like a painting."),
    "march": (["marsh", "murch"], "marchar", "To walk in step, like soldiers."),
    "star": (["stor", "stur"], "estrella", "A point of light in the night sky."),
    "park": (["pork", "purk"], "parque o estacionar", "A green place to play, or to stop a car and leave it."),
    "mark": (["mork", "murk"], "marca o marcar", "A spot or line on something."),
    "card": (["cord", "curd"], "tarjeta o carta", "A small stiff piece of paper."),
    "dark": (["durk", "dack"], "oscuro", "With little or no light."),
    "charge": (["sharge", "churge"], "cargar o atacar", "To rush at something, or to fill with power."),
    "bar": (["var", "bur"], "barra", "A long, straight piece of metal or wood."),
    "smart": (["smort", "smurt"], "listo o inteligente", "Quick to learn and understand."),
    "farm": (["form", "furm"], "granja", "Land where food is grown or animals are kept."),
    "arm": (["orm", "urm"], "brazo", "The part of your body from shoulder to hand."),
    "yard": (["yord", "yurd"], "patio o yarda", "The ground around a house, or a length of three feet."),
    "sharp": (["charp", "shurp"], "afilado", "With an edge or point that can cut."),
    "chart": (["chort", "churt"], "gráfica o tabla", "A page that shows facts in rows or pictures."),
    "harm": (["horm", "hurm"], "daño o dañar", "To hurt."),
    "charm": (["sharm", "churm"], "encanto o amuleto", "A small thing worn for luck."),
    "shark": (["chark", "shurk"], "tiburón", "A big fish with sharp teeth."),
    "spark": (["spork", "spurk"], "chispa", "A tiny flash of light that jumps off something hot."),
    "barn": (["born", "burn"], "granero", "A big farm building for animals and hay."),
    "arch": (["orch", "urch"], "arco", "A curved shape over a door or gate."),
    "scar": (["scor", "scur"], "cicatriz", "A mark left on skin after a cut heals."),
    "scarf": (["scorf", "scurf"], "bufanda", "A long cloth you wear around your neck."),
    "carve": (["corve", "curve"], "tallar", "To cut a shape out of wood or stone."),
    "for": (["far", "fur"], "para o por", "Meant to help or go to someone or something."),
    "or": (["ar", "ur"], "o", "A word that shows a choice."),
    "north": (["narth", "nurth"], "norte", "The way toward the top of a map."),
    "short": (["chort", "shurt"], "corto o bajo", "Not long, or not tall."),
    "form": (["farm", "furm"], "forma o formar", "A shape, or to make a shape."),
    "force": (["farce", "furce"], "fuerza", "Power, or a strong push."),
    "sort": (["sart", "surt"], "clasificar o tipo", "To put things in groups, or a kind of thing."),
    "born": (["vorn", "burn"], "nacido", "Brought into life."),
    "port": (["part", "purt"], "puerto", "A place where ships stop."),
    "sport": (["spart", "spurt"], "deporte", "A game with rules, like soccer."),
    "storm": (["starm", "sturm"], "tormenta", "Bad weather with strong wind and rain."),
    "fort": (["furt", "fot"], "fuerte o fortaleza", "A strong building made to keep enemies out."),
    "forth": (["farth", "furth"], "adelante", "Forward, or out."),
    "corn": (["carn", "curn"], "maíz", "A tall plant with yellow seeds you can eat."),
    "horn": (["harn", "hurn"], "cuerno o bocina", "A hard point on an animal's head, or a thing that makes a loud sound."),
    "torn": (["tarn", "turn"], "roto o rasgado", "Ripped."),
    "fork": (["vork", "foke"], "tenedor", "A tool with points for eating."),
    "cord": (["card", "curd"], "cuerda o cable", "A thick string or a wire."),
    "porch": (["parch", "purch"], "porche o portal", "A covered place by the door of a house."),
    "horse": (["house", "hurse"], "caballo", "A big animal people ride."),
    "forge": (["farge", "furge"], "forja o forjar", "A place where metal is heated and shaped."),
    "torch": (["tarch", "turch"], "antorcha", "A stick with a flame on top, used for light."),
    "cork": (["cark", "curk"], "corcho", "A light plug for the top of a bottle."),
    "thorn": (["tharn", "thurn"], "espina", "A sharp point on a plant stem."),
    "scorn": (["scarn", "scurn"], "desprecio", "A feeling that someone or something is not worth respect."),
    "snort": (["snart", "snurt"], "resoplar", "To push air out of your nose with a loud sound."),
    "orb": (["arb", "urb"], "orbe o esfera", "A ball shape."),
    "norm": (["narm", "nurm"], "norma", "The usual way things are done."),
    "stork": (["stark", "sturk"], "cigüeña", "A tall bird with long legs and a long beak."),
    "lord": (["lard", "lurd"], "señor", "A man with power over land and people, long ago."),
}
# rune: [near, far]. Near: the other r-controlled vowel (or a sh/ch swap where that is another rune or a real word of
# this level). Far: the ur frame.
RUNES = {
    "larm": ["lorm", "lurm"], "blorsh": ["blarsh", "blursh"], "jarth": ["jorth", "jurth"],
    "brorf": ["brarf", "brurf"], "crart": ["crort", "crurt"], "grorch": ["grorsh", "grurch"],
    "drarp": ["drorp", "drurp"], "prorl": ["prarl", "prurl"], "grarch": ["grarsh", "grurch"],
    "shork": ["chork", "shurk"], "plarth": ["plorth", "plurth"], "clorb": ["clarb", "clurb"],
    "slarb": ["slorb", "slurb"], "thorch": ["tharch", "thurch"], "slarsh": ["slorsh", "slursh"],
    "grort": ["grart", "grurt"], "drarf": ["drorf", "drurf"], "thorth": ["tharth", "thurth"],
    "flark": ["flork", "flurk"], "thord": ["thard", "thurd"],
}
# Pairs that sound the same and must never be word and choice (brief section 10).
SAME_SOUND = [("for", "four"), ("for", "fore"), ("or", "oar"), ("or", "ore"), ("born", "borne"), ("horse", "hoarse"),
              ("forth", "fourth"), ("cord", "chord"), ("port", "poured"), ("sort", "sought")]

# Sound spellings. Real words come from the CMU dictionary; made-up words from the letters (rc_ipa).
TOK = [("ch", "tʃ"), ("sh", "ʃ"), ("th", "θ"), ("ck", "k"), ("ar", "ɑɹ"), ("or", "ɔɹ"), ("ur", "ɝ"),
       ("c", "k"), ("j", "dʒ"), ("y", "j"), ("r", "ɹ"), ("a", "æ"), ("o", "ɑ"), ("e", "ɛ"), ("i", "ɪ"), ("u", "ʌ")]
OVERRIDE = {"foke": "foʊk", "fot": "fɑt", "dack": "dæk", "ar": "ɑɹ", "ur": "ɝ", "curve": "kɝv", "farce": "fɑɹs",
            "murch": "mɝtʃ", "read": "ɹiːd", "cor": "kɔɹ", "stor": "stɔɹ", "scor": "skɔɹ", "var": "vɑɹ"}


def rc_ipa(w):
    end = ""
    for tail, p in (("ge", "dʒ"), ("ce", "s"), ("se", "s"), ("ve", "v")):
        if w.endswith(tail):
            w, end = w[:-2], p
            break
    out, i = "", 0
    while i < len(w):
        for g, p in TOK:
            if w.startswith(g, i):
                out += p
                i += len(g)
                break
        else:
            out += w[i]
            i += 1
    return out + end


def build(studio_dump):
    d = json.load(open(studio_dump, encoding="utf-8"))
    plan = json.load(open(os.path.join(ROOT, "docs", "word-plan.json"), encoding="utf-8"))
    plan_lv = {lv["id"]: lv for lv in plan["levels"]}
    me = plan_lv[LEVEL_ID]
    assert [e["w"] for e in me["realWords"]] == list(REAL), "REAL must list the plan's words in the plan's order"
    assert [e["w"] for e in me["runes"]] == list(RUNES), "RUNES must list the plan's runes in the plan's order"
    for st in me["swapSets"]:
        if st["w"] in PLAN_SWAPS:
            assert REAL[st["w"]][0] == st["options"], st["w"]
    real, runes = [], []
    for pe in me["realWords"]:
        w = pe["w"]
        opts, es, _ = REAL[w]
        e = dict(w=w, kind="real", pattern=pe["pattern"], tiles=pe["tiles"], targetTileIdx=pe["targetTileIdx"],
                 options=opts, es=es)
        if w in COGNATES:
            e["cognate"] = True
        e["vowelSound"] = pe["pattern"]
        assert "".join(e["tiles"]) == w and e["tiles"][e["targetTileIdx"]] == e["pattern"], w
        real.append(e)
    for pe in me["runes"]:
        w = pe["w"]
        runes.append(dict(w=w, kind="rune", pattern=pe["pattern"], tiles=pe["tiles"],
                          targetTileIdx=pe["targetTileIdx"], options=RUNES[w], azureRef=w,
                          vowelSound=pe["pattern"]))
    pool = {e["w"] for e in real + runes}
    for e in real + runes:
        for o in e["options"]:
            assert (e["w"], o) not in SAME_SOUND and (o, e["w"]) not in SAME_SOUND, (e["w"], o)
            assert o not in RUNES, "a choice is a rune of this level: %s %s" % (e["w"], o)
        if e["kind"] == "rune":
            assert not any(o in pool for o in e["options"]), e["w"]
    # The same marks w4l5_list.py puts on the built levels that use the word plan's analyzer.
    for lid in ("w3-l4", "w3-l5", "w3-l6", "w4-l1", "w4-l2", "w4-l3", "w4-l4", "w4-l5"):
        d["levels"][lid]["plan"] = True
        d["levels"][lid]["world"] = 3
        d["levels"][lid]["teaches"] = []
    d["levels"]["w3-l5"]["teaches"] = ["blend2", "emark", "br", "cr", "dr", "tr", "pr", "gl", "pl", "sl", "sm", "sn",
                                       "sw", "sk", "sc", "fl", "tw", "qu"]
    d["levels"]["w3-l4"]["teaches"] = ["blendF", "lp", "ft", "xt", "sk_end", "st_end"]
    for lid, pid in (("w4-l1", "w4-l1"), ("w4-l2", "w4-l2"), ("w4-l3", "w4-l3"), ("w4-l4", "w4-l4"),
                     ("w4-l5", "w4-boss")):
        d["levels"][lid]["world"] = 4
        d["levels"][lid]["teaches"] = plan_lv[pid]["teaches"]
    swaps = [dict(w=e["w"], options=e["options"]) for e in real + runes]
    d["levels"][LEVEL_ID] = dict(worldId="w5", num=1, name=LEVEL_NAME, vowels=LOCKS, teaches=me["teaches"],
                                 plan=True, world=5, realWords=real, runes=runes, swapSets=swaps)
    if LEVEL_ID not in d["order"]:
        d["order"].append(LEVEL_ID)
    for lv in plan["levels"]:
        if lv["id"] in ("w3-l4", "w3-l5", "w3-boss", "w4-l1", "w4-l2", "w4-l3", "w4-l4", "w4-boss", LEVEL_ID):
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
    return L4.cmu_ipa(w, cmu) or rc_ipa(w)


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
    out = ["// Written by tools/studio-tests/w5l1_list.py --ts. Copy exactly; do not retype, reorder or fix any row.",
           "export const W5_L1_REAL_WORDS: WordEntry[] = ["]
    out += [row(e) for e in real]
    out += ["];", "", "export const W5_L1_RUNES: WordEntry[] = ["]
    out += [row(e) for e in runes]
    out += ["];", ""]
    return "\n".join(out)


def gloss_rows():
    def q(s):
        return "'" + s.replace("\\", "\\\\").replace("'", "\\'") + "'"
    return "\n".join("  %s: { es: %s, enDef: %s }," % (w, q(es), q(en)) for w, (_, es, en) in REAL.items())


def main():
    d, real, runes = build(os.path.join(WORK, "studio_words.json"))
    out = os.path.join(WORK, "studio_words_w5l1.json")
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
    extra = os.environ.get("RR_EXTRA_CLIPS", "")
    for x in [w for w in extra.split(",") if w]:
        if x not in existing and x not in add:
            add[x] = sound_spelling(x, cmu)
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
    if "--gloss" in sys.argv:
        print(gloss_rows())
        return 0
    if "--prompt" in sys.argv:
        print("\nWORDS:", ", ".join(new_words), "(%d)" % len(new_words))
        print("CHOICES:", ", ".join(choices), "(%d)" % len(choices))
        print("RUNES:", ", ".join(rn), "(%d)" % len(rn))
        print("RUNE CHOICES:", ", ".join(rch), "(%d)" % len(rch))
        return 0
    return subprocess.call([sys.executable, "-I", os.path.join(HERE, "word_check.py"), out])


if __name__ == "__main__":
    sys.exit(main())
