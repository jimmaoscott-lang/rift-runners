"""S-369 (Claude, Dec 22): World 7 and Vault Gate (W7-L1) reading level: words, runes, locks, orders, cutscene words, on
Storm Gantry's map as a stand-in. Applies after S-368. Usage: python3 -I s369_patch.py ROOT"""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
from rep import rep
import w7l1_list as W
R = sys.argv[1]
REPO = os.path.abspath(os.path.join(HERE, '../../..'))
real, runes = W.rows()
L = 'src/data/level1.ts'

rep(R, L, "| 'w4' | 'w5' | 'w6';", "| 'w4' | 'w5' | 'w6' | 'w7';")
rep(R, L, "| 'w6-l4' | 'w6-l5' | (string & {});", "| 'w6-l4' | 'w6-l5' | 'w7-l1' | (string & {});")
rep(R, L, """  rewardSummary: 'The fortress went dark. World 6 complete',
  nextLevelId: undefined,""", """  rewardSummary: 'The fortress went dark. World 6 complete',
  nextLevelId: 'w7-l1', // S-369""")

def scene(cid, title, sub, bid, img, motion, cap, accent):
    return f"""  {cid}: {{
    id: '{cid}',
    title: '{title}',
    subtitle: 'World 7 · Level 1 {sub}',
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
// S-369 (Claude, Dec 22): World 7 · Level 1, Vault Gate. The first words with endings: -s and -es, -ed, -ing (S-368). The
// tiles are the base and the ending (jump | s, stopp | ed, hop | ing); the sounds come from src/data/endingWords.ts. Runes
// are tap only (noSpeak). Rows written by tools/studio-tests/w7l1_list.py in the director's repo: do not add, drop or
// change a row without Claude. Until the World batch it borrows Storm Gantry's map, towers, waves and health (stand-in).
// ---------------------------------------------------------------------------
{W.ts(real, runes)}
export const W7_L1_CUTSCENES: Record<CutsceneId, CutsceneScript> = {{
{scene('opening', 'Vault Gate', 'Opening', 'w7-l01-open-v1-1', 'cutscene_w3_l1_opening_1795720712774.jpg', 'zoom', 'The vault gate has opened, and stone giants are marching out. Now words have endings: -s, -ed and -ing. Read the base word, then its ending, and hold the camp.', 'cyan')}{scene('victory', 'Vault Gate Held', 'Victory', 'w7-l01-vic-v1-1', 'cutscene_w3_l1_victory_1795720712044.jpg', 'lift', 'The gate is held. The camp is safe.', 'cyan')}{scene('defeat', 'The Camp Fell', 'Defeat', 'w7-l01-def-v1-1', 'cutscene_defeat_breach_1795457392970.jpg', 'zoom', 'Rift creatures took the camp. Regroup and try again.', 'crimson')}}};

export const W7_LEVEL1: LevelConfig = {{
  ...W6_LEVEL4,
  id: 'w7-l1',
  worldId: 'w7',
  num: 1,
  worldName: 'World 7: The Sunken Vault',
  name: 'Vault Gate',
  headline: 'Hold Vault Gate',
  description:
    'An ancient gate has opened, and its road splits around a sunken floor. Hold the camp while you read words with endings.',
  wordsSummary: 'base words with endings: plan|s, box|es, jump|ed, hop|ing, plus runes',
  rewardSummary: 'Vault Gate held',
  nextLevelId: undefined,
  vowels: ['s_es', 'ed', 'ing'],
  runeRate: 0.15,
  realWords: W7_L1_REAL_WORDS,
  runes: W7_L1_RUNES,
  cutscenes: W7_L1_CUTSCENES,
}};

"""
rep(R, L, "// Expert Wave 1 for World 2 (Claude, S-51):", new + "// Expert Wave 1 for World 2 (Claude, S-51):")
rep(R, L, "  'w6-l5': W6_LEVEL5,\n};", "  'w6-l5': W6_LEVEL5,\n  'w7-l1': W7_LEVEL1,\n};")
rep(R, L, "  'w6-l5',\n];", "  'w6-l5',\n  'w7-l1',\n];")
rep(R, L, """    levelIds: ['w6-l1', 'w6-l2', 'w6-l3', 'w6-l4', 'w6-l5'],
  },
};
export const WORLD_ORDER: WorldId[] = ['w1', 'w2', 'w3', 'w4', 'w5', 'w6'];""", """    levelIds: ['w6-l1', 'w6-l2', 'w6-l3', 'w6-l4', 'w6-l5'],
  },
  // S-369: World 7. More levels join levelIds as they are built.
  w7: {
    id: 'w7',
    num: 7,
    name: 'World 7: The Sunken Vault',
    subtitle: 'Words with Endings (-s, -ed, -ing and more) · The Old Vault',
    levelIds: ['w7-l1'],
  },
};
export const WORLD_ORDER: WorldId[] = ['w1', 'w2', 'w3', 'w4', 'w5', 'w6', 'w7'];""")

rep(R, 'src/components/TitleScreen.tsx', "                              ? 'bg-violet-300 text-slate-950'\n",
    "                              ? 'bg-violet-300 text-slate-950'\n                              : wid === 'w7'\n                              ? 'bg-yellow-200 text-slate-950'\n")
rep(R, 'src/data/buildGround.ts', "// Painted build pads, centre in px", """// S-369: Vault Gate (W7-L1) stands in on Storm Gantry's map until the World batch, so it shares that ground.
BUILD_GROUND['w7-l1'] = BUILD_GROUND['w6-l4'];

// Painted build pads, centre in px""")
s = open(f'{R}/src/game/sprites.ts', encoding='utf8').read()
line = next(l for l in s.split('\n') if l.startswith("  'w6-l5': '/src/assets"))
rep(R, 'src/game/sprites.ts', line + '\n', line + "\n  'w7-l1': '/src/assets/images/map_w6_l4_storm_gantry_1797795462228.jpg', // S-369: stand-in until the World batch\n")

ES = 'src/data/ellSpanish.ts'
rep(R, ES, "  // S-327: World 6 Level 4, Storm Gantry (Claude, Dec 20).\n",
    "  // S-369: World 7 Level 1, Vault Gate (Claude, Dec 22). New lines for the Spanish teacher review.\n" + W.gloss() + "\n  // S-327: World 6 Level 4, Storm Gantry (Claude, Dec 20).\n")
rep(R, ES, """  'w6-l05-def-v1-1': [
    'Las criaturas del rift tomaron el faro. Reagrúpate e inténtalo de nuevo.',
  ],
""", """  'w6-l05-def-v1-1': [
    'Las criaturas del rift tomaron el faro. Reagrúpate e inténtalo de nuevo.',
  ],
  // S-369 (Claude). New lines for the Spanish teacher review.
  'w7-l01-open-v1-1': [
    'La puerta de la bóveda se abrió y salen gigantes de piedra. Ahora las palabras tienen terminaciones: -s, -ed e -ing. Lee la palabra base, luego su terminación, y defiende el campamento.',
  ],
  'w7-l01-vic-v1-1': [
    'La puerta está a salvo. El campamento también.',
  ],
  'w7-l01-def-v1-1': [
    'Las criaturas del rift tomaron el campamento. Reagrúpate e inténtalo de nuevo.',
  ],
""")

bank = subprocess.run([sys.executable, '-I', f'{REPO}/tools/battle-orders/w7l1_orders.py', '--ts'], capture_output=True, text=True, check=True).stdout
B = 'src/data/battleOrders.ts'
rep(R, B, "export const BATTLE_ORDER_BANKS: Partial<Record<LevelId, BattleOrder[]>> = {",
    "// S-369 (Claude, Dec 22): Vault Gate battle orders, from docs/W7-L1-ORDERS.md (48, checked decodable for W7-L1 with\n"
    "// tools/word_plan/check_passages.py; keys from tools/battle-orders/w7l1_orders.py). The Vault Guardian is \"the stone\n"
    "// giant\", the Tomb Swarm \"the swarm\", the Chrono Tower \"the clock\", the Rift Anchor \"the camp\". Do not change an\n"
    "// order, key or choice without Claude.\n"
    + bank + "\nexport const BATTLE_ORDER_BANKS: Partial<Record<LevelId, BattleOrder[]>> = {")
rep(R, B, "  'w6-l5': W6_L5_BATTLE_ORDERS,\n};", "  'w6-l5': W6_L5_BATTLE_ORDERS,\n  'w7-l1': W7_L1_BATTLE_ORDERS,\n};")
print('S-369 applied')
