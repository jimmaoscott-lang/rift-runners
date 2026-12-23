"""S-396 (Claude, Dec 23): Gilded Crypt (W7-L3) reading level: words, runes, four locks, orders, cutscene words, on Rune Hall's
map as a stand-in. Applies after S-395. Usage: python3 s396_patch.py ROOT"""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
from rep import rep
import w7l3_list as W
R = sys.argv[1]
REPO = os.path.abspath(os.path.join(HERE, '../../..'))
real, runes = W.rows()
L = 'src/data/level1.ts'

rep(R, L, "| 'w7-l1' | 'w7-l2' | (string & {});", "| 'w7-l1' | 'w7-l2' | 'w7-l3' | (string & {});")
rep(R, L, "  rewardSummary: 'Rune Hall held',\n  nextLevelId: undefined,", "  rewardSummary: 'Rune Hall held',\n  nextLevelId: 'w7-l3', // S-396")

def scene(cid, title, sub, bid, img, motion, cap, accent):
    return f"""  {cid}: {{
    id: '{cid}',
    title: '{title}',
    subtitle: 'World 7 · Level 3 {sub}',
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
// S-396 (Claude, Dec 23): World 7 · Level 3, Gilded Crypt. Prefixes: un-, re-, pre-, dis- and mis- (S-395). The first tile is
// the prefix; the base is one tile (un | lock) or its beats (un | ex | pect | ed). The sounds come from src/data/prefixWords.ts.
// Runes are tap only (noSpeak). Rows written by tools/studio-tests/w7l3_list.py in the director's repo: do not add, drop or
// change a row without Claude. Until the World batch it borrows Rune Hall's map, towers, waves and health (stand-in).
// ---------------------------------------------------------------------------
{W.ts(real, runes)}
export const W7_L3_CUTSCENES: Record<CutsceneId, CutsceneScript> = {{
{scene('opening', 'Gilded Crypt', 'Opening', 'w7-l03-open-v1-1', 'cutscene_w3_l1_opening_1795720712774.jpg', 'zoom', 'Under the vault is a hall of gold, and three doors stand open. Now a word part goes first: un-, re-, pre-, dis- or mis-. Read the prefix, then the base, and hold the camp.', 'cyan')}{scene('victory', 'Gilded Crypt Held', 'Victory', 'w7-l03-vic-v1-1', 'cutscene_w3_l1_victory_1795720712044.jpg', 'lift', 'All three doors are shut, and the hall of gold is quiet. The camp is safe.', 'cyan')}{scene('defeat', 'The Camp Fell', 'Defeat', 'w7-l03-def-v1-1', 'cutscene_defeat_breach_1795457392970.jpg', 'zoom', 'Rift creatures took the camp. Regroup and try again.', 'crimson')}}};

export const W7_LEVEL3: LevelConfig = {{
  ...W7_LEVEL2,
  id: 'w7-l3',
  num: 3,
  name: 'Gilded Crypt',
  headline: 'Hold Gilded Crypt',
  description:
    'Three doors stand open in a hall of gold statues, and three roads run to the camp. Hold it while you read words that start with a prefix.',
  wordsSummary: 'words with a prefix: un|lock, re|start, pre|paid, dis|agree, mis|take, plus runes',
  rewardSummary: 'Gilded Crypt held',
  nextLevelId: undefined,
  vowels: ['un', 're', 'pre', 'dis_mis'],
  runeRate: 0.15,
  realWords: W7_L3_REAL_WORDS,
  runes: W7_L3_RUNES,
  cutscenes: W7_L3_CUTSCENES,
}};

"""
rep(R, L, "// Expert Wave 1 for World 2 (Claude, S-51):", new + "// Expert Wave 1 for World 2 (Claude, S-51):")
rep(R, L, "  'w7-l2': W7_LEVEL2,\n};", "  'w7-l2': W7_LEVEL2,\n  'w7-l3': W7_LEVEL3,\n};")
rep(R, L, "  'w7-l2',\n];", "  'w7-l2',\n  'w7-l3',\n];")
rep(R, L, "    levelIds: ['w7-l1', 'w7-l2'],", "    levelIds: ['w7-l1', 'w7-l2', 'w7-l3'],")
rep(R, 'src/data/buildGround.ts', "// Painted build pads, centre in px", """// S-396: Gilded Crypt (W7-L3) stands in on Rune Hall's map until the World batch, so it shares that ground.
BUILD_GROUND['w7-l3'] = BUILD_GROUND['w7-l2'];

// Painted build pads, centre in px""")
import re
sp = open(f'{R}/src/game/sprites.ts', encoding='utf8').read()
row = re.search(r"^  'w7-l2': '([^']+)',.*\n", sp, re.M)
rep(R, 'src/game/sprites.ts', row.group(0), row.group(0) + f"  'w7-l3': '{row.group(1)}', // S-396: stand-in until the World batch\n")
ES = 'src/data/ellSpanish.ts'
rep(R, ES, "  // S-382: World 7 Level 2, Rune Hall (Claude, Dec 23). New lines for the Spanish teacher review.\n",
    "  // S-396: World 7 Level 3, Gilded Crypt (Claude, Dec 23). New lines for the Spanish teacher review.\n" + W.gloss()
    + "\n  // S-382: World 7 Level 2, Rune Hall (Claude, Dec 23). New lines for the Spanish teacher review.\n")
rep(R, ES, """  'w7-l02-def-v1-1': [
    'Las criaturas del rift tomaron el campamento. Reagrúpate e inténtalo de nuevo.',
  ],
""", """  'w7-l02-def-v1-1': [
    'Las criaturas del rift tomaron el campamento. Reagrúpate e inténtalo de nuevo.',
  ],
  // S-396 (Claude). New lines for the Spanish teacher review.
  'w7-l03-open-v1-1': [
    'Debajo de la bóveda hay una sala de oro con tres puertas abiertas. Ahora una parte de la palabra va primero: un-, re-, pre-, dis- o mis-. Lee el prefijo, luego la palabra base, y defiende el campamento.',
  ],
  'w7-l03-vic-v1-1': [
    'Las tres puertas están cerradas y la sala de oro está en silencio. El campamento está a salvo.',
  ],
  'w7-l03-def-v1-1': [
    'Las criaturas del rift tomaron el campamento. Reagrúpate e inténtalo de nuevo.',
  ],
""")
bank = subprocess.run([sys.executable, '-I', f'{REPO}/tools/battle-orders/w7l3_orders.py', '--ts'], capture_output=True, text=True, check=True).stdout
O = 'src/data/battleOrders.ts'
rep(R, O, "export const BATTLE_ORDER_BANKS: Partial<Record<LevelId, BattleOrder[]>> = {",
    "// S-396 (Claude, Dec 23): Gilded Crypt battle orders, from docs/W7-L3-ORDERS.md (48, checked decodable for W7-L3 with\n"
    "// tools/word_plan/check_passages.py; keys from tools/battle-orders/w7l3_orders.py). The Gamma Ray is \"the ray\" and what it\n"
    "// leaves \"the glow\", the Gilded Beetle \"the gold beetle\", the Crystal Spider \"the glass spider\", the Rift Anchor \"the\n"
    "// camp\". Do not change an order, key or choice without Claude.\n"
    + bank + "\nexport const BATTLE_ORDER_BANKS: Partial<Record<LevelId, BattleOrder[]>> = {")
rep(R, O, "  'w7-l2': W7_L2_BATTLE_ORDERS,\n};", "  'w7-l2': W7_L2_BATTLE_ORDERS,\n  'w7-l3': W7_L3_BATTLE_ORDERS,\n};")
print('S-396 applied')
