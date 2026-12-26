"""S-466 (Claude, Dec 26): Null Field (W8-L2) reading level: words, made-up words, four locks, battle orders, 16 phrases, scene
captions, on Rift Edge's map as a stand-in. Applies after S-465. Usage: python3 s466_patch.py ROOT"""
import os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '../../..'))
sys.path[:0] = [HERE, os.path.dirname(HERE), f'{REPO}/tools/battle-orders']
from rep import rep
import w8l2_list as W, w8l2_orders as O2
R = sys.argv[1]
real, runes = W.rows()
L = 'src/data/level1.ts'
g = open(f'{R}/src/data/ellSpanish.ts', encoding='utf8').read()
HAVE_GLOSS = [w for w in W.WORDS if re.search(r'^  %s: \{ es:' % w, g, re.M)]
print('meanings already in the Studio:', HAVE_GLOSS)

rep(R, L, "| 'w8-l1' | (string & {});", "| 'w8-l1' | 'w8-l2' | (string & {});")
rep(R, L, "  rewardSummary: 'Rift Edge held',\n  nextLevelId: undefined,", "  rewardSummary: 'Rift Edge held',\n  nextLevelId: 'w8-l2', // S-466")

def scene(cid, title, sub, bid, img, motion, cap, accent):
    return f"""  {cid}: {{
    id: '{cid}',
    title: '{title}',
    subtitle: 'World 8 · Level 2 {sub}',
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
// S-466 (Claude, Dec 26): World 8 · Level 2, Null Field. Greek word parts: tele- and auto-, photo- and micro-, bio- and geo-, graph and
// -meter (S-465). The Greek part is one tile; a longer rest is split into its beats (bio | lo | gy). The sounds come from
// src/data/greekWords.ts. Runes are tap only (noSpeak). Rows written by tools/studio-tests/w8l2_list.py in the director's repo: do not
// add, drop or change a row without Claude. Until the World batch it borrows Rift Edge's map, towers, waves and health (stand-in).
// ---------------------------------------------------------------------------
{W.ts(real, runes)}
export const W8_L2_CUTSCENES: Record<CutsceneId, CutsceneScript> = {{
{scene('opening', 'Null Field', 'Opening', 'w8-l02-open-v1-1', 'cutscene_w3_l2_opening_1797259812463.jpg', 'zoom', 'This is the Null Field. One road crosses over itself on the way to our camp, and no tower can stand on the black null glass. The words here are built from old Greek parts: tele-, auto-, photo-, micro-, bio-, geo-, graph and -meter. Learn the part, and you can read a hundred words. Hold the camp.', 'violet')}{scene('victory', 'Null Field Held', 'Victory', 'w8-l02-vic-v1-1', 'cutscene_w3_l2_victory_1797259813410.jpg', 'lift', 'The field is quiet, and the camp is safe. The road goes on, deeper into the rift.', 'cyan')}{scene('defeat', 'The Camp Fell', 'Defeat', 'w8-l02-def-v1-1', 'cutscene_defeat_breach_1795457392970.jpg', 'zoom', 'Rift creatures took the camp. Regroup and try again.', 'crimson')}}};

export const W8_LEVEL2: LevelConfig = {{
  ...W8_LEVEL1,
  id: 'w8-l2',
  num: 2,
  name: 'Null Field',
  headline: 'Hold the Null Field',
  description:
    'One road that crosses over itself, and black null glass where no tower can stand. Hold the camp while you read words built from Greek parts.',
  wordsSummary: 'words built from Greek parts: tele|scope, photo|graph, bio|lo|gy, cen|ti|meter, plus runes',
  rewardSummary: 'Null Field held',
  nextLevelId: undefined,
  vowels: ['tele_auto', 'photo_micro', 'bio_geo', 'graph_meter'],
  runeRate: 0.15,
  realWords: W8_L2_REAL_WORDS,
  runes: W8_L2_RUNES,
  cutscenes: W8_L2_CUTSCENES,
}};

"""
rep(R, L, "// Expert Wave 1 for World 2 (Claude, S-51):", new + "// Expert Wave 1 for World 2 (Claude, S-51):")
rep(R, L, "  'w8-l1': W8_LEVEL1,\n", "  'w8-l1': W8_LEVEL1,\n  'w8-l2': W8_LEVEL2,\n")
rep(R, L, "  'w8-l1',\n];", "  'w8-l1',\n  'w8-l2',\n];")
rep(R, L, "    levelIds: ['w8-l1'],", "    levelIds: ['w8-l1', 'w8-l2'],")
rep(R, L, "(con-, in-, sub-, trans- and more)", "(sub-, trans-, tele-, bio- and more)")
rep(R, 'src/data/buildGround.ts', "// Painted build pads, centre in px", """// S-466: Null Field (W8-L2) stands in on Rift Edge's map until the World batch, so it shares that ground.
BUILD_GROUND['w8-l2'] = BUILD_GROUND['w8-l1'];

// Painted build pads, centre in px""")
sp = open(f'{R}/src/game/sprites.ts', encoding='utf8').read()
a = re.search(r"^  'w8-l1': '([^']+)',.*\n", sp, re.M)
rep(R, 'src/game/sprites.ts', a.group(0), a.group(0) + f"  'w8-l2': '{a.group(1)}', // S-466: stand-in until the World batch\n")
ES = 'src/data/ellSpanish.ts'
A = "  // S-448: World 8 Level 1, Rift Edge (Claude, Dec 25). New lines for the Spanish teacher review.\n"
rep(R, ES, A, "  // S-466: World 8 Level 2, Null Field (Claude, Dec 26). New lines for the Spanish teacher review.\n" + W.gloss(HAVE_GLOSS) + "\n\n" + A)
A = "  // S-448 (Claude). New lines for the Spanish teacher review.\n  'w8-l01-open-v1-1': [\n"
rep(R, ES, A, """  // S-466 (Claude). New lines for the Spanish teacher review.
  'w8-l02-open-v1-1': [
    'Este es el Campo Nulo. Un camino pasa sobre sí mismo hasta nuestro campamento, y ninguna torre puede estar sobre el vidrio nulo negro. Aquí las palabras se forman con partes antiguas del griego: tele-, auto-, photo-, micro-, bio-, geo-, graph y -meter. Aprende la parte y podrás leer cien palabras. Defiende el campamento.',
  ],
  'w8-l02-vic-v1-1': [
    'El campo está en silencio y el campamento está a salvo. El camino sigue, más adentro del rift.',
  ],
  'w8-l02-def-v1-1': [
    'Las criaturas del rift tomaron el campamento. Reagrúpate e inténtalo de nuevo.',
  ],
""" + A)
bank = subprocess.run([sys.executable, '-I', f'{REPO}/tools/battle-orders/w8l2_orders.py', '--ts'], capture_output=True, text=True, check=True).stdout
O = 'src/data/battleOrders.ts'
s = open(f'{R}/{O}', encoding='utf8').read(); A = re.search(r"^// S-448 .*$", s, re.M).group(0)
rep(R, O, A, "// S-466 (Claude, Dec 26): Null Field battle orders, from docs/W8-L2-ORDERS.md (48, checked decodable for W8-L2 with\n"
    "// tools/word_plan/check_passages.py; keys from tools/battle-orders/w8l2_orders.py). The Photon Spire is \"the photon mast\", the Mirror\n"
    "// Knight \"the glass knight\", the Rift Anchor \"the camp\". Do not change an order, key or choice without Claude.\n" + bank + "\n" + A)
rep(R, O, "  'w8-l1': W8_L1_BATTLE_ORDERS,\n", "  'w8-l1': W8_L1_BATTLE_ORDERS,\n  'w8-l2': W8_L2_BATTLE_ORDERS,\n")
P = 'src/data/phrases.ts'
q = lambda s: "'" + s.replace("'", "\\'") + "'"
rows = ''.join("  { id: 'w8q%02d', word: %s, text: %s, others: [%s, %s] },\n" % (i, q(w), q(t), q(o[0]), q(o[1])) for i, (_, w, t, o) in enumerate(O2.PHRASES, 1))
rep(R, P, "export const PHRASE_BANKS", "// S-466 (Claude, Dec 26): Null Field (docs/W8-L2-ORDERS.md in the director's repo).\nexport const W8_L2_PHRASES: PhraseEntry[] = [\n" + rows + "];\n\nexport const PHRASE_BANKS")
rep(R, P, "  'w8-l1': W8_L1_PHRASES,\n", "  'w8-l1': W8_L1_PHRASES,\n  'w8-l2': W8_L2_PHRASES,\n")
print('S-466 applied')
