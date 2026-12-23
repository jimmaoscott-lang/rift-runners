"""S-382 (Claude, Dec 23): Rune Hall (W7-L2) reading level: words, runes, four locks, orders, cutscene words, on Vault Gate's
map as a stand-in. Applies after S-381. Usage: python3 s382_patch.py ROOT"""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, '..', 'w7l1'), os.path.dirname(HERE)]
from rep import rep
import w7l2_list as W
R = sys.argv[1]
REPO = os.path.abspath(os.path.join(HERE, '../../..'))
real, runes = W.rows()
L = 'src/data/level1.ts'

rep(R, L, "| 'w6-l5' | 'w7-l1' | (string & {});", "| 'w6-l5' | 'w7-l1' | 'w7-l2' | (string & {});")
rep(R, L, "  rewardSummary: 'Vault Gate held',\n  nextLevelId: undefined,", "  rewardSummary: 'Vault Gate held',\n  nextLevelId: 'w7-l2', // S-382")

def scene(cid, title, sub, bid, img, motion, cap, accent):
    return f"""  {cid}: {{
    id: '{cid}',
    title: '{title}',
    subtitle: 'World 7 · Level 2 {sub}',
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
// S-382 (Claude, Dec 23): World 7 · Level 2, Rune Hall. Endings that build longer words: -er and -est, -ly, -ful and -less,
// -ness and -ment (S-381). The tiles are the base and the ending (dark | ness, bigg | er, happi | ness); the sounds come from
// src/data/endingWords.ts. Runes are tap only (noSpeak). Rows written by tools/studio-tests/w7l2_list.py in the director's
// repo: do not add, drop or change a row without Claude. Until the World batch it borrows Vault Gate's map, towers, waves
// and health (stand-in).
// ---------------------------------------------------------------------------
{W.ts(real, runes)}
export const W7_L2_CUTSCENES: Record<CutsceneId, CutsceneScript> = {{
{scene('opening', 'Rune Hall', 'Opening', 'w7-l02-open-v1-1', 'cutscene_w3_l1_opening_1795720712774.jpg', 'zoom', 'Deep in the vault, two old doors stand open, and rune golems are marching in. Now endings build longer words: -er, -est, -ly, -ful, -less, -ness and -ment. Read the base word, then its ending, and hold the camp.', 'cyan')}{scene('victory', 'Rune Hall Held', 'Victory', 'w7-l02-vic-v1-1', 'cutscene_w3_l1_victory_1795720712044.jpg', 'lift', 'The runes are dark, and both doors are shut. The camp is safe.', 'cyan')}{scene('defeat', 'The Camp Fell', 'Defeat', 'w7-l02-def-v1-1', 'cutscene_defeat_breach_1795457392970.jpg', 'zoom', 'Rift creatures took the camp. Regroup and try again.', 'crimson')}}};

export const W7_LEVEL2: LevelConfig = {{
  ...W7_LEVEL1,
  id: 'w7-l2',
  num: 2,
  name: 'Rune Hall',
  headline: 'Hold Rune Hall',
  description:
    'Two doors stand open in a hall of carved rune stones, and their roads cross. Hold the camp while you read longer words, built from a base and an ending.',
  wordsSummary: 'base words with endings: fast|er, quick|ly, care|less, dark|ness, plus runes',
  rewardSummary: 'Rune Hall held',
  nextLevelId: undefined,
  vowels: ['er_est', 'ly', 'ful_less', 'ness_ment'],
  runeRate: 0.15,
  realWords: W7_L2_REAL_WORDS,
  runes: W7_L2_RUNES,
  cutscenes: W7_L2_CUTSCENES,
}};

"""
rep(R, L, "// Expert Wave 1 for World 2 (Claude, S-51):", new + "// Expert Wave 1 for World 2 (Claude, S-51):")
rep(R, L, "  'w7-l1': W7_LEVEL1,\n};", "  'w7-l1': W7_LEVEL1,\n  'w7-l2': W7_LEVEL2,\n};")
rep(R, L, "  'w7-l1',\n];", "  'w7-l1',\n  'w7-l2',\n];")
rep(R, L, "    levelIds: ['w7-l1'],", "    levelIds: ['w7-l1', 'w7-l2'],")
B = 'src/data/buildGround.ts'
rep(R, B, "// Painted build pads, centre in px", """// S-382: Rune Hall (W7-L2) stands in on Vault Gate's map until the World batch, so it shares that ground.
BUILD_GROUND['w7-l2'] = BUILD_GROUND['w7-l1'];

// Painted build pads, centre in px""")
rep(R, 'src/game/sprites.ts', "  'w7-l1': '/src/assets/images/map_w7_l1_vault_gate_1797957830090.jpg', // S-374\n",
    "  'w7-l1': '/src/assets/images/map_w7_l1_vault_gate_1797957830090.jpg', // S-374\n  'w7-l2': '/src/assets/images/map_w7_l1_vault_gate_1797957830090.jpg', // S-382: stand-in until the World batch\n")
ES = 'src/data/ellSpanish.ts'
rep(R, ES, "  // S-369: World 7 Level 1, Vault Gate (Claude, Dec 22). New lines for the Spanish teacher review.\n",
    "  // S-382: World 7 Level 2, Rune Hall (Claude, Dec 23). New lines for the Spanish teacher review.\n" + W.gloss()
    + "\n  // S-369: World 7 Level 1, Vault Gate (Claude, Dec 22). New lines for the Spanish teacher review.\n")
rep(R, ES, """  'w7-l01-def-v1-1': [
    'Las criaturas del rift tomaron el campamento. Reagrúpate e inténtalo de nuevo.',
  ],
""", """  'w7-l01-def-v1-1': [
    'Las criaturas del rift tomaron el campamento. Reagrúpate e inténtalo de nuevo.',
  ],
  // S-382 (Claude). New lines for the Spanish teacher review.
  'w7-l02-open-v1-1': [
    'En lo profundo de la bóveda hay dos puertas abiertas, y entran golems de runas. Ahora las terminaciones forman palabras más largas: -er, -est, -ly, -ful, -less, -ness y -ment. Lee la palabra base, luego su terminación, y defiende el campamento.',
  ],
  'w7-l02-vic-v1-1': [
    'Las runas se apagaron y las dos puertas están cerradas. El campamento está a salvo.',
  ],
  'w7-l02-def-v1-1': [
    'Las criaturas del rift tomaron el campamento. Reagrúpate e inténtalo de nuevo.',
  ],
""")
bank = subprocess.run([sys.executable, '-I', f'{REPO}/tools/battle-orders/w7l2_orders.py', '--ts'], capture_output=True, text=True, check=True).stdout
O = 'src/data/battleOrders.ts'
rep(R, O, "export const BATTLE_ORDER_BANKS: Partial<Record<LevelId, BattleOrder[]>> = {",
    "// S-382 (Claude, Dec 23): Rune Hall battle orders, from docs/W7-L2-ORDERS.md (48, checked decodable for W7-L2 with\n"
    "// tools/word_plan/check_passages.py; keys from tools/battle-orders/w7l2_orders.py). The Arc Lance is \"the lance\", the Rune\n"
    "// Golem \"the golem\" and its shield \"the rune shell\", the Glyph Wisp \"the wisp\", the Rift Anchor \"the camp\". Do not change\n"
    "// an order, key or choice without Claude.\n"
    + bank + "\nexport const BATTLE_ORDER_BANKS: Partial<Record<LevelId, BattleOrder[]>> = {")
rep(R, O, "  'w7-l1': W7_L1_BATTLE_ORDERS,\n};", "  'w7-l1': W7_L1_BATTLE_ORDERS,\n  'w7-l2': W7_L2_BATTLE_ORDERS,\n};")
print('S-382 applied')
