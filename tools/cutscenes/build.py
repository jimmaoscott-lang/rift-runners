"""Builds studio-code/S-558/cutsceneScripts.ts, docs/CUTSCENE-SCRIPTS.md and studio-code/S-558/clips.json.
Run: python3 -I tools/cutscenes/build.py
old_beats.json holds the Studio's old beats (voice, captions, Spanish) from 7dd3418, made by extract_old_beats.py; "keep" beats are copied from it.
"""
import json, sys, re, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scripts_source as S
beats_old = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "old_beats.json")))
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

VOICE_FIX = {
 "w2-l01-open-v1-2": [("sh and ch", "s h and c h")],
 "w2-l01-vic-v1-1": [("sh and ch", "s h and c h")],
 "w2-l02-open-v1-2": [("th, wh, and ck", "t h, w h, and c k")],
 "w2-l02-vic-v1-1": [("th, wh, and ck", "t h, w h, and c k")],
 "w2-l04-open-v1-2": [("sp, st, nd, and mp", "s p, s t, n d, and m p")],
}
OPEN_MOTION = ["zoom", "pan", "lift"]
KINDS = ["opening", "victory", "defeat"]
ACC = {"opening": ["violet", "cyan"], "victory": ["cyan", "violet"], "defeat": ["crimson"]}
MOT = {"opening": ["zoom", "pan"], "victory": ["lift", "zoom"], "defeat": ["zoom"]}

def resolve(level_id, kind, i, b):
    if "keep" in b:
        o = beats_old[b["keep"]]
        v = o["voiceText"]
        if b["keep"] not in S.RECORDED:
            for a, c in VOICE_FIX.get(b["keep"], []):
                v = v.replace(a, c)
        return dict(id=o["id"], motion=o["motion"], accent=o["accent"], durationMs=o["dur"], voiceStyle=o["style"],
                    voiceText=v, captions=o["caps"], es=o["es"], status="kept", recorded=o["id"] in S.RECORDED_NOW)
    style = S.STYLE["boss"] if (kind == "opening" and level_id in S.BOSS_LEVELS) else S.STYLE[{"opening": "open", "victory": "vic", "defeat": "def"}[kind]]
    return dict(id=b["id"], motion=MOT[kind][i % len(MOT[kind])], accent=ACC[kind][i % len(ACC[kind])], durationMs=10000,
                voiceStyle=style, voiceText=" ".join(b["v"]), captions=b["c"], es=b["es"], status="new", recorded=b["id"] in S.RECORDED_NOW)

out = {}
for lid in S.ORDER:
    L = S.LEVELS[lid]
    out[lid] = {k: [resolve(lid, k, i, b) for i, b in enumerate(L[k])] for k in KINDS}

# ---- checks
errs = []
ids = set()
for lid, sc in out.items():
    for k, bs in sc.items():
        for b in bs:
            if b["id"] in ids: errs.append("dup " + b["id"])
            ids.add(b["id"])
            if not b["voiceText"] or len(b["voiceText"]) > 600: errs.append(f"voice length {b['id']} {len(b['voiceText'])}")
            if len(b["captions"]) > 1 and len(b["es"]) != len(b["captions"]): errs.append("es/caption count " + b["id"])
            if len(b["captions"]) <= 1 and not b["es"]: errs.append("no es " + b["id"])
            for t in [b["voiceText"]] + b["captions"] + b["es"]:
                if "—" in t or "–" in t: errs.append("dash " + b["id"])
                if re.search(r"\bnot [^.]{1,40}, (it'?s|it is)\b", t, re.I): errs.append("not-X " + b["id"])
        if k == "victory" and lid in S.BOSS_LEVELS and bs: errs.append("boss victory present " + lid)
if errs:
    print("\n".join(errs)); sys.exit(1)

def js(x): return json.dumps(x, ensure_ascii=False)
ts = ["""// S-228 (Claude, Dec 13, 2026): every cutscene's words. Source: tools/cutscenes/scripts_source.py in the director's repo.
// Do not edit the text here. The Studio keeps the pictures: each beat takes the picture of the beat at the same place in
// the level's own cutscene in level1.ts (the last picture if there are more beats than pictures).
// A level with no victory beats (the boss levels) has no victory cutscene: its video plays instead. S-496 added World 5. S-558 added Worlds 6 to 8.
import type { CutsceneId, CutsceneScript, LevelConfig } from './level1';

export interface ScriptBeat {
  id: string;
  motion: 'zoom' | 'pan' | 'lift';
  accent: 'violet' | 'cyan' | 'crimson';
  durationMs: number;
  voiceStyle: string | null;
  voiceText: string;
  captions: string[];
  es: string[];
}
export interface LevelScript {
  opening: ScriptBeat[];
  victory: ScriptBeat[];
  defeat: ScriptBeat[];
}

export const CUTSCENE_SCRIPTS: Record<string, LevelScript> = {"""]
for lid in S.ORDER:
    ts.append(f"  {js(lid)}: {{")
    for k in KINDS:
        ts.append(f"    {k}: [")
        for b in out[lid][k]:
            ts.append("      {")
            for f in ["id", "motion", "accent", "durationMs", "voiceStyle", "voiceText", "captions", "es"]:
                ts.append(f"        {f}: {js(b[f])},")
            ts.append("      },")
        ts.append("    ],")
    ts.append("  },")
ts.append("};")
ts.append("""
const scriptCache = new Map<string, CutsceneScript>();

/** The words for one cutscene of one level, with the pictures from the level's own cutscene. Cached, so the object
 *  stays the same between renders (the player restarts when its script object changes). */
export function getCutsceneScript(level: LevelConfig, id: CutsceneId): CutsceneScript {
  const base = level.cutscenes[id];
  const text = CUTSCENE_SCRIPTS[level.id]?.[id];
  if (!text) return base;
  const key = `${level.id}:${id}`;
  const hit = scriptCache.get(key);
  if (hit) return hit;
  const fallbackImage = level.cutscenes.opening.beats[0]?.image ?? '';
  const made: CutsceneScript = {
    ...base,
    beats: text.map((b, i) => ({
      id: b.id,
      image: base.beats[Math.min(i, base.beats.length - 1)]?.image ?? fallbackImage,
      motion: b.motion,
      durationMs: b.durationMs,
      speaker: 'The Rift Warden',
      voiceText: b.voiceText,
      captions: b.captions,
      accent: b.accent,
      ...(b.voiceStyle ? { voiceStyle: b.voiceStyle } : {}),
    })),
  };
  scriptCache.set(key, made);
  return made;
}

let esMap: Map<string, string[]> | null = null;
/** The Spanish caption for a beat of these scripts, or null when the beat is not one of them. */
export function getScriptSpanishCaption(beatId: string, captionIndex: number): string | null {
  if (!esMap) {
    esMap = new Map();
    for (const sc of Object.values(CUTSCENE_SCRIPTS)) {
      for (const bs of [sc.opening, sc.victory, sc.defeat]) for (const b of bs) esMap.set(b.id, b.es);
    }
  }
  const lines = esMap.get(beatId);
  if (!lines || lines.length === 0) return null;
  return lines[Math.min(captionIndex, lines.length - 1)] || lines[0] || null;
}

/** Every beat id in these scripts (for the audio check). */
export function allScriptBeats(): ScriptBeat[] {
  return Object.values(CUTSCENE_SCRIPTS).flatMap((sc) => [...sc.opening, ...sc.victory, ...sc.defeat]);
}
""")
d = os.path.join(ROOT, "studio-code", "S-558"); os.makedirs(d, exist_ok=True)
open(os.path.join(d, "cutsceneScripts.ts"), "w").write("\n".join(ts) + "\n")

# clips list by world
clips = {}
for lid in S.ORDER:
    w = lid[:2]
    for k in KINDS:
        for b in out[lid][k]:
            clips.setdefault(w, []).append(dict(id=b["id"], level=lid, text=b["voiceText"], style=b["voiceStyle"], recorded=b["recorded"]))
json.dump(clips, open(os.path.join(d, "clips.json"), "w"), indent=1, ensure_ascii=False)
tot = sum(len(v) for v in clips.values()); need = sum(1 for v in clips.values() for c in v if not c["recorded"])
print("beats", tot, "to record", need, {w: (len(v), sum(1 for c in v if not c["recorded"])) for w, v in clips.items()})
words = {w: sum(len(c["text"].split()) for c in v if not c["recorded"]) for w, v in clips.items()}
print("words to record", words)

# ---- readable doc
md = ["# Cutscene scripts", "",
 "Written December 13, 2026 (Claude, Sonnet). Source: `tools/cutscenes/scripts_source.py`; run `tools/cutscenes/build.py` to rebuild this page and `studio-code/S-558/cutsceneScripts.ts` (World 5 added Dec 27, Worlds 6 to 8 added Dec 29). Mr. Scott reads and approves the words here; the Studio keeps the pictures.", "",
 "## How these scenes work", "",
 "- The Rift Warden speaks every line (the Leda recording). Each beat has one voice line and two captions that follow the voice. The Spanish line under a caption comes from the same beat.",
 "- Every level has an opening (two beats), a victory (two beats) and a defeat (one beat). **The eight boss levels (the last level of each world) have no victory scene.** A short video plays after a boss win.",
 "- Each victory points to the next level's place and the one creature or tower to watch for. The opening of the next level opens with its own new tower and creatures. World openings (the first level of Worlds 2 to 8) welcome the student to the world, because the boss victory before them is now the animated scene.",
 "- Defeat lines give one real fix for what likely beat the student. **A defeat never says the locks are saved:** the game clears a level's locks at the start of every attempt.",
 "- Letters a voice reads badly are spelled with spaces in the voice line (s h, c k, w r). The captions use plain letters.",
 "- Level 1's spotlight tutorial has its own voice. Its opening here plays before it.", "",
 "## What was checked and changed", "",
 "I checked every scene against the game as it is now (the creatures, towers, locks and rules in the Studio code at 7dd3418). Findings:", "",
 "1. **Nine levels had no voice at all** (W3-L2 to W4-L5): one caption each and an empty voice line, so the player showed the voice message. All written new. W3-L1 to W4-L1 and the missing W1 and W2 clips are recorded in the audio prompts.",
 "2. **Frost Totems cannot hit fliers**, but the W1-L3 opening and defeat, and the W2-L3 defeat, told students to use them against bats and Shriekers. Fixed.",
 "3. **The Bramble Stalker resists frost**, but the W1-L2 defeat said to pair Frost Totems with the Ember Cannon. Fixed.",
 "4. **Three defeat lines said the locks are saved** (W1-L1, W2-L4, W2-L5). The game clears them on every attempt. Fixed; W1-L1's clip was already recorded and is replaced.",
 "5. **Old map details I could not confirm** (the center hairpin, center pads, the central island, the rune circle, the center viaduct bend) are gone. The traced maps changed since those lines were written.",
 "6. W1-L4's second victory line did not mention the Tesla Spire it unlocks. Added. W2-L4's opening called Forge Weavers cloaked. Removed. W3-L1's victory praised a custom tower layout instead of the silent e reads. Fixed.",
 "7. **The repeat.** Not a script problem. The scene player restarted its voice line whenever the app redrew (for example when the voice picker opens). S-227 fixes it.", "",
 "Beats marked **kept** are copied from the Studio unchanged. Beats marked **new** are written here. A recorded mark means the clip already exists in the Studio's `tts-cache` folder.", ""]
for lid in S.ORDER:
    L = S.LEVELS[lid]
    md += [f"## {lid.upper().replace('-L', '-L')} {L['name']}", "", f"**Level facts.** {L['facts']}", "", f"**Check.** {L['audit']}", ""]
    for k, title in [("opening", "Opening"), ("victory", "Victory"), ("defeat", "Defeat")]:
        bs = out[lid][k]
        if not bs:
            md += [f"**{title}.** None. A boss win plays its video.", ""]
            continue
        md.append(f"**{title}**"); md.append("")
        for i, b in enumerate(bs):
            tag = ("kept" if b["status"] == "kept" else "new") + (", recorded" if b["recorded"] else "")
            md.append(f"- `{b['id']}` ({tag})")
            md.append(f"  - Voice: {b['voiceText']}")
            caps = b["captions"] or ["(the voice line is shown in full)"]
            md.append(f"  - Captions: " + " | ".join(caps))
            md.append(f"  - Spanish: " + " | ".join(b["es"]))
        md.append("")
md += ["## Old boss victory text (for the animated scenes later)", ""]
for lid, v in S.OLD_BOSS_VICTORY.items():
    md.append(f"- **{lid}:** " + " ".join(v))
md.append("")
open(os.path.join(ROOT, "docs", "CUTSCENE-SCRIPTS.md"), "w").write("\n".join(md))
