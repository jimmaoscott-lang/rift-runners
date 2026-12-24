"""S-416 (Claude, Dec 24): Shifting Sands (W7-L4) reading level: words, made-up words, four locks, battle orders, scene captions, on
Gilded Crypt's map as a stand-in. Applies after S-415, with or without S-404 and S-406 to S-414. Usage: python3 s416_patch.py ROOT"""
import os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
from rep import rep
import w7l4_list as W
R = sys.argv[1]
REPO = os.path.abspath(os.path.join(HERE, '../../..'))
real, runes = W.rows()
L = 'src/data/level1.ts'
HAVE_GLOSS = ('construct', 'instruct', 'interrupt', 'inspect')  # these four have their meaning from World 6

rep(R, L, "| 'w7-l1' | 'w7-l2' | 'w7-l3' | (string & {});", "| 'w7-l1' | 'w7-l2' | 'w7-l3' | 'w7-l4' | (string & {});")
rep(R, L, "  rewardSummary: 'Gilded Crypt held',\n  nextLevelId: undefined,", "  rewardSummary: 'Gilded Crypt held',\n  nextLevelId: 'w7-l4', // S-416")

def scene(cid, title, sub, bid, img, motion, cap, accent):
    return f"""  {cid}: {{
    id: '{cid}',
    title: '{title}',
    subtitle: 'World 7 · Level 4 {sub}',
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
// S-416 (Claude, Dec 24): World 7 · Level 4, Shifting Sands. Longer endings (-tion, -sion, -ture, -able, -ible) and eight roots
// (S-415). An ending is one tile and a root is one tile; the rest of the word is split into its beats (in | spec | tion). The
// sounds come from src/data/partWords.ts. Runes are tap only (noSpeak). Rows written by tools/studio-tests/w7l4_list.py in the
// director's repo: do not add, drop or change a row without Claude. Until the World batch it borrows Gilded Crypt's map, towers,
// waves and health (stand-in).
// ---------------------------------------------------------------------------
{W.ts(real, runes)}
export const W7_L4_CUTSCENES: Record<CutsceneId, CutsceneScript> = {{
{scene('opening', 'Shifting Sands', 'Opening', 'w7-l04-open-v1-1', 'cutscene_w3_l1_opening_1795720712774.jpg', 'zoom', 'Past the hall of gold, the vault is filling with sand, and one door is open. Words get longer endings here: -tion, -ture and -able. Some have a root inside. Find the parts, read them in order, and hold the camp.', 'cyan')}{scene('victory', 'Shifting Sands Held', 'Victory', 'w7-l04-vic-v1-1', 'cutscene_w3_l1_victory_1795720712044.jpg', 'lift', 'The door is shut, and the sand is still. The camp is safe.', 'cyan')}{scene('defeat', 'The Camp Fell', 'Defeat', 'w7-l04-def-v1-1', 'cutscene_defeat_breach_1795457392970.jpg', 'zoom', 'Rift creatures took the camp. Regroup and try again.', 'crimson')}}};

export const W7_LEVEL4: LevelConfig = {{
  ...W7_LEVEL3,
  id: 'w7-l4',
  num: 4,
  name: 'Shifting Sands',
  headline: 'Hold Shifting Sands',
  description:
    'One road splits in two round a pit of sand, and both roads run to the camp. Hold it while you read words with longer endings and roots.',
  wordsSummary: 'words with longer endings and roots: ac|tion, pic|ture, read|able, re|port, plus runes',
  rewardSummary: 'Shifting Sands held',
  nextLevelId: undefined,
  vowels: ['tion_sion', 'ture', 'able', 'roots'],
  runeRate: 0.15,
  realWords: W7_L4_REAL_WORDS,
  runes: W7_L4_RUNES,
  cutscenes: W7_L4_CUTSCENES,
}};

"""
rep(R, L, "// Expert Wave 1 for World 2 (Claude, S-51):", new + "// Expert Wave 1 for World 2 (Claude, S-51):")
rep(R, L, "  'w7-l3': W7_LEVEL3,\n", "  'w7-l3': W7_LEVEL3,\n  'w7-l4': W7_LEVEL4,\n")
rep(R, L, "  'w7-l3',\n];", "  'w7-l3',\n  'w7-l4',\n];")
rep(R, L, "    levelIds: ['w7-l1', 'w7-l2', 'w7-l3'],", "    levelIds: ['w7-l1', 'w7-l2', 'w7-l3', 'w7-l4'],")
rep(R, 'src/data/buildGround.ts', "// Painted build pads, centre in px", """// S-416: Shifting Sands (W7-L4) stands in on Gilded Crypt's map until the World batch, so it shares that ground.
BUILD_GROUND['w7-l4'] = BUILD_GROUND['w7-l3'];

// Painted build pads, centre in px""")
sp = open(f'{R}/src/game/sprites.ts', encoding='utf8').read()
row = re.search(r"^  'w7-l3': '([^']+)',.*\n", sp, re.M)
rep(R, 'src/game/sprites.ts', row.group(0), row.group(0) + f"  'w7-l4': '{row.group(1)}', // S-416: stand-in until the World batch\n")
ES = 'src/data/ellSpanish.ts'
rep(R, ES, "  // S-396: World 7 Level 3, Gilded Crypt (Claude, Dec 23). New lines for the Spanish teacher review.\n",
    "  // S-416: World 7 Level 4, Shifting Sands (Claude, Dec 24). New lines for the Spanish teacher review.\n" + W.gloss(HAVE_GLOSS)
    + "\n  // S-396: World 7 Level 3, Gilded Crypt (Claude, Dec 23). New lines for the Spanish teacher review.\n")
rep(R, ES, "  // S-396 (Claude). New lines for the Spanish teacher review.\n  'w7-l03-open-v1-1': [\n", """  // S-416 (Claude). New lines for the Spanish teacher review.
  'w7-l04-open-v1-1': [
    'Más allá de la sala de oro, la bóveda se llena de arena y hay una puerta abierta. Aquí las palabras tienen terminaciones más largas: -tion, -ture y -able. Algunas tienen una raíz adentro. Busca las partes, léelas en orden y defiende el campamento.',
  ],
  'w7-l04-vic-v1-1': [
    'La puerta está cerrada y la arena está quieta. El campamento está a salvo.',
  ],
  'w7-l04-def-v1-1': [
    'Las criaturas del rift tomaron el campamento. Reagrúpate e inténtalo de nuevo.',
  ],
  // S-396 (Claude). New lines for the Spanish teacher review.
  'w7-l03-open-v1-1': [
""")
bank = subprocess.run([sys.executable, '-I', f'{REPO}/tools/battle-orders/w7l4_orders.py', '--ts'], capture_output=True, text=True, check=True).stdout
O = 'src/data/battleOrders.ts'
rep(R, O, "// S-396 (Claude, Dec 23): Gilded Crypt battle orders, from docs/W7-L3-ORDERS.md",
    "// S-416 (Claude, Dec 24): Shifting Sands battle orders, from docs/W7-L4-ORDERS.md (48, checked decodable for W7-L4 with\n"
    "// tools/word_plan/check_passages.py; keys from tools/battle-orders/w7l4_orders.py). The Ion Beam is \"the ion beam\", the Sand\n"
    "// Wraith \"the wraith\", what the beam does to it \"solid\", the Shadow Twin \"the twin\", the Rift Anchor \"the camp\". Do not\n"
    "// change an order, key or choice without Claude.\n"
    + bank + "\n// S-396 (Claude, Dec 23): Gilded Crypt battle orders, from docs/W7-L3-ORDERS.md")
rep(R, O, "  'w7-l3': W7_L3_BATTLE_ORDERS,\n", "  'w7-l3': W7_L3_BATTLE_ORDERS,\n  'w7-l4': W7_L4_BATTLE_ORDERS,\n")
print('S-416 applied')
