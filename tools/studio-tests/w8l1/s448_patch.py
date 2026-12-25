"""S-448 (Claude, Dec 25): Rift Edge (W8-L1) reading level and World 8: words, made-up words, four locks, battle orders, scene captions,
on Shifting Sands' map as a stand-in. Applies after S-447. Usage: python3 s448_patch.py ROOT"""
import os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
from rep import rep
import w8l1_list as W
R = sys.argv[1]
REPO = os.path.abspath(os.path.join(HERE, '../../..'))
real, runes = W.rows()
L = 'src/data/level1.ts'
HAVE_GLOSS = ('connect', 'complete', 'inspect', 'invisible', 'impact', 'explode', 'export', 'subtract', 'internet', 'intercept', 'interrupt', 'transmit')

rep(R, L, "| 'w5' | 'w6' | 'w7';", "| 'w5' | 'w6' | 'w7' | 'w8';")
rep(R, L, "| 'w7-l4' | 'w7-l5' | (string & {});", "| 'w7-l4' | 'w7-l5' | 'w8-l1' | (string & {});")
rep(R, L, "  rewardSummary: 'The vault is quiet. World 7 complete',\n  nextLevelId: undefined,", "  rewardSummary: 'The vault is quiet. World 7 complete',\n  nextLevelId: 'w8-l1', // S-448")

def scene(cid, title, sub, bid, img, motion, cap, accent):
    return f"""  {cid}: {{
    id: '{cid}',
    title: '{title}',
    subtitle: 'World 8 · Level 1 {sub}',
    beats: [
      {{
        id: '{bid}',
        image: '/src/assets/images/{img}',
        motion: '{motion}',
        durationMs: 8000,
        speaker: 'The Rift Warden',
        voiceText: '',
        captions: [
          '{cap}',
        ],
        accent: '{accent}',
      }},
    ],
  }},
"""
new = f"""// ---------------------------------------------------------------------------
// S-448 (Claude, Dec 25): World 8 · Level 1, Rift Edge. Latin prefixes: con- and com-, in- and im-, ex- and sub-, inter- and trans-
// (S-447). The prefix is always the first tile, and inter- is one tile; a longer base is split into its beats (sub | ma | rine).
// The sounds come from src/data/latinWords.ts. Runes are tap only (noSpeak). Rows written by tools/studio-tests/w8l1_list.py in the
// director's repo: do not add, drop or change a row without Claude. Until the World batch it borrows Shifting Sands' map, towers,
// waves and health (stand-in).
// ---------------------------------------------------------------------------
{W.ts(real, runes)}
export const W8_L1_CUTSCENES: Record<CutsceneId, CutsceneScript> = {{
{scene('opening', 'Rift Edge', 'Opening', 'w8-l01-open-v1-1', 'cutscene_w3_l1_opening_1795720712774.jpg', 'zoom', 'This is where the rifts begin. The ground is cracked open, and two roads run past the gap to our camp. The words here start with old Latin parts: con-, in-, ex-, sub-, inter- and trans-. Learn the part, and you can read a hundred words. Hold the camp.', 'violet')}{scene('victory', 'Rift Edge Held', 'Victory', 'w8-l01-vic-v1-1', 'cutscene_w3_l1_victory_1795720712044.jpg', 'lift', 'The edge is quiet, and the camp is safe. The rift goes deeper from here.', 'cyan')}{scene('defeat', 'The Camp Fell', 'Defeat', 'w8-l01-def-v1-1', 'cutscene_defeat_breach_1795457392970.jpg', 'zoom', 'Rift creatures took the camp. Regroup and try again.', 'crimson')}}};

export const W8_LEVEL1: LevelConfig = {{
  ...W7_LEVEL4,
  id: 'w8-l1',
  worldId: 'w8',
  num: 1,
  worldName: 'World 8: The Rift Core',
  name: 'Rift Edge',
  headline: 'Hold Rift Edge',
  description:
    'Two rifts, two roads and a glowing crack between them. Hold the camp while you read words that start with Latin prefixes.',
  wordsSummary: 'words with Latin prefixes: con|nect, im|port, sub|ma|rine, trans|port, plus runes',
  rewardSummary: 'Rift Edge held',
  nextLevelId: undefined,
  vowels: ['con_com', 'in_im', 'ex_sub', 'inter_trans'],
  runeRate: 0.15,
  realWords: W8_L1_REAL_WORDS,
  runes: W8_L1_RUNES,
  cutscenes: W8_L1_CUTSCENES,
}};

"""
rep(R, L, "// Expert Wave 1 for World 2 (Claude, S-51):", new + "// Expert Wave 1 for World 2 (Claude, S-51):")
rep(R, L, "  'w7-l5': W7_LEVEL5,\n", "  'w7-l5': W7_LEVEL5,\n  'w8-l1': W8_LEVEL1,\n")
rep(R, L, "  'w7-l5',\n];", "  'w7-l5',\n  'w8-l1',\n];")
rep(R, L, """    levelIds: ['w7-l1', 'w7-l2', 'w7-l3', 'w7-l4', 'w7-l5'],
  },
};
export const WORLD_ORDER: WorldId[] = ['w1', 'w2', 'w3', 'w4', 'w5', 'w6', 'w7'];""", """    levelIds: ['w7-l1', 'w7-l2', 'w7-l3', 'w7-l4', 'w7-l5'],
  },
  // S-448: World 8. More levels join levelIds as they are built.
  w8: {
    id: 'w8',
    num: 8,
    name: 'World 8: The Rift Core',
    subtitle: 'Word Parts and Phrases (con-, in-, sub-, trans- and more) · The Last Rift',
    levelIds: ['w8-l1'],
  },
};
export const WORLD_ORDER: WorldId[] = ['w1', 'w2', 'w3', 'w4', 'w5', 'w6', 'w7', 'w8'];""")
rep(R, 'src/components/TitleScreen.tsx', """                              ? 'bg-yellow-200 text-slate-950'
                              : 'bg-cyan-400 text-slate-950'""", """                              ? 'bg-yellow-200 text-slate-950'
                              : wid === 'w8'
                              ? 'bg-fuchsia-300 text-slate-950'
                              : 'bg-cyan-400 text-slate-950'""")
rep(R, 'src/data/buildGround.ts', "// Painted build pads, centre in px", """// S-448: Rift Edge (W8-L1) stands in on Shifting Sands' map until the World batch, so it shares that ground.
BUILD_GROUND['w8-l1'] = BUILD_GROUND['w7-l4'];

// Painted build pads, centre in px""")
sp = open(f'{R}/src/game/sprites.ts', encoding='utf8').read()
a = re.search(r"^  'w7-l4': '([^']+)',.*\n", sp, re.M); b = re.search(r"^  'w7-l5': '([^']+)',.*\n", sp, re.M)
rep(R, 'src/game/sprites.ts', b.group(0), b.group(0) + f"  'w8-l1': '{a.group(1)}', // S-448: stand-in until the World batch\n")
ES = 'src/data/ellSpanish.ts'
A = "  // S-416: World 7 Level 4, Shifting Sands (Claude, Dec 24). New lines for the Spanish teacher review.\n"
rep(R, ES, A, "  // S-448: World 8 Level 1, Rift Edge (Claude, Dec 25). New lines for the Spanish teacher review.\n" + re.sub(r'^  import:', "  import:", W.gloss(HAVE_GLOSS)) + "\n\n" + A)
A = "  // S-434 (Claude). New lines for the Spanish teacher review.\n  'w7-l05-open-v1-1': [\n"
rep(R, ES, A, """  // S-448 (Claude). New lines for the Spanish teacher review.
  'w8-l01-open-v1-1': [
    'Aquí empiezan los rifts. El suelo está abierto y dos caminos pasan junto a la grieta hasta nuestro campamento. Aquí las palabras empiezan con partes antiguas del latín: con-, in-, ex-, sub-, inter- y trans-. Aprende la parte y podrás leer cien palabras. Defiende el campamento.',
  ],
  'w8-l01-vic-v1-1': [
    'El borde está en silencio y el campamento está a salvo. Desde aquí el rift es más profundo.',
  ],
  'w8-l01-def-v1-1': [
    'Las criaturas del rift tomaron el campamento. Reagrúpate e inténtalo de nuevo.',
  ],
""" + A)
bank = subprocess.run([sys.executable, '-I', f'{REPO}/tools/battle-orders/w8l1_orders.py', '--ts'], capture_output=True, text=True, check=True).stdout
O = 'src/data/battleOrders.ts'
s = open(f'{R}/{O}', encoding='utf8').read(); m = re.search(r"^// S-435 .*$|^// S-434 .*$", s, re.M); A = m.group(0)
rep(R, O, A, "// S-448 (Claude, Dec 25): Rift Edge battle orders, from docs/W8-L1-ORDERS.md (48, checked decodable for W8-L1 with\n"
    "// tools/word_plan/check_passages.py; keys from tools/battle-orders/w8l1_orders.py). The Photon Cannon is \"the light cannon\", the\n"
    "// Rift Wraith \"the wraith\", the Void Hulk \"the hulk\", the glowing gap \"the crack\", the Rift Anchor \"the camp\". Do not change an\n"
    "// order, key or choice without Claude.\n" + bank + "\n" + A)
rep(R, O, "  'w7-l5': W7_L5_BATTLE_ORDERS,\n", "  'w7-l5': W7_L5_BATTLE_ORDERS,\n  'w8-l1': W8_L1_BATTLE_ORDERS,\n")
print('S-448 applied')
