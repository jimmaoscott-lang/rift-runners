"""S-502 (Claude, Dec 27): Blackout Hollow (W8-L4) reading level: words, made-up words, four mixed locks, battle orders, 8 passages,
scene captions, on Hydra Pools' map as a stand-in. Applies after S-501. Usage: python3 s502_patch.py ROOT"""
import os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, '../../..'))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
from rep import rep
import w8l4_list as W
R = sys.argv[1]
back, real, runes = W.rows()
L = 'src/data/level1.ts'
g = open(f'{R}/src/data/ellSpanish.ts', encoding='utf8').read()
HAVE_GLOSS = [w for w in W.WORDS if re.search(r'^  %s: \{ es:' % w, g, re.M)]
assert all(re.search(r'^  %s: \{ es:' % w, g, re.M) for w in back)
print('meanings already in the Studio:', HAVE_GLOSS)

rep(R, L, "| 'w8-l2' | 'w8-l3' | (string & {});", "| 'w8-l2' | 'w8-l3' | 'w8-l4' | (string & {});")
rep(R, L, "  rewardSummary: 'Hydra Pools held',\n  nextLevelId: undefined,", "  rewardSummary: 'Hydra Pools held',\n  nextLevelId: 'w8-l4', // S-502")

def scene(cid, title, sub, bid, img, motion, cap, accent):
    return f"""  {cid}: {{
    id: '{cid}',
    title: '{title}',
    subtitle: 'World 8 · Level 4 {sub}',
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
names = lambda ws: ''.join('    ' + ', '.join("'%s'" % w for w in ws[i:i + 8]) + ',\n' for i in range(0, len(ws), 8))
groups = ', '.join("%s: '%s'" % (b, a) for a, b, _, _ in W.LOCKS.values())
new = f"""// ---------------------------------------------------------------------------
// S-502 (Claude, Dec 27): World 8 · Level 4, Blackout Hollow. No new word part. Four locks, each one Latin prefix pair of Rift Edge with
// one Greek pair of Null Field (lockGroups, lockNames): con-, com-, tele-, auto-; in-, im-, photo-, micro-; ex-, sub-, bio-, geo-;
// inter-, trans-, graph, -meter. 40 words come back, picked by name with their tiles, choices, cards and clips. 24 are new words made of
// the same parts (S-500). Runes are tap only (noSpeak). The reading lesson is the passage card (S-501, src/data/passages.ts). Rows
// written by tools/studio-tests/w8l4_list.py in the director's repo: do not add, drop or change a row without Claude. Until the World
// batch it borrows Hydra Pools' map, towers, waves and health (stand-in), without the Net Boat.
// ---------------------------------------------------------------------------
export const W8_L4_REAL_WORDS: WordEntry[] = [
  ...pickWords([...W8_L1_REAL_WORDS, ...W8_L2_REAL_WORDS, ...W8_L3_REAL_WORDS], [
{names(back)}  ]),
{W.ts_rows(real)}
];

export const W8_L4_RUNES: WordEntry[] = [
{W.ts_rows(runes)}
];

export const W8_L4_CUTSCENES: Record<CutsceneId, CutsceneScript> = {{
{scene('opening', 'Blackout Hollow', 'Opening', 'w8-l04-open-v1-1', 'cutscene_w3_l3_opening_1797259813941.jpg', 'zoom', 'This is Blackout Hollow. One road winds across the floor of the hollow to our camp. A tower can stand down on the floor or up on the rim, but not on the slope. Moths jam the towers that stand close to the road. You will read short passages here, three times each, and each read gets smoother. Hold the camp.', 'violet')}{scene('victory', 'Blackout Hollow Held', 'Victory', 'w8-l04-vic-v1-1', 'cutscene_w3_l3_victory_1797259816588.jpg', 'lift', 'The moths are gone, and every light is on again. Only the heart of the rift is left.', 'cyan')}{scene('defeat', 'The Camp Fell', 'Defeat', 'w8-l04-def-v1-1', 'cutscene_defeat_breach_1795457392970.jpg', 'zoom', 'Rift creatures took the camp. Regroup and try again.', 'crimson')}}};

export const W8_LEVEL4: LevelConfig = {{
  ...W8_LEVEL3,
  id: 'w8-l4',
  num: 4,
  name: 'Blackout Hollow',
  headline: 'Hold Blackout Hollow',
  description:
    'One road that winds across the floor of a sunken hollow. Build on the floor or up on the rim, never on the slope. Hold the camp while you read short passages and words built from parts you know.',
  wordsSummary: 'words built from parts you know: con|struct, photo|shoot, bio|de|grad|able, inter|sec|tion, plus runes and short passages',
  rewardSummary: 'Blackout Hollow held',
  nextLevelId: undefined,
  vowels: [{', '.join("'%s'" % v[0] for v in W.LOCKS.values())}],
  lockGroups: {{ {groups} }},
  lockNames: {{
{''.join("    %s: { label: '%s', shortLabel: '%s' }," % (a, n, s) + chr(10) for a, b, s, n in W.LOCKS.values())}  }},
  runeRate: 0.15,
  realWords: W8_L4_REAL_WORDS,
  runes: W8_L4_RUNES,
  cutscenes: W8_L4_CUTSCENES,
  waterPolys: [],
  defenders: [...W8_LEVEL2.defenders, 'starfall'],
}};

"""
rep(R, L, "// Expert Wave 1 for World 2 (Claude, S-51):", new + "// Expert Wave 1 for World 2 (Claude, S-51):")
rep(R, L, "  'w8-l3': W8_LEVEL3,\n", "  'w8-l3': W8_LEVEL3,\n  'w8-l4': W8_LEVEL4,\n")
rep(R, L, "  'w8-l3',\n];", "  'w8-l3',\n  'w8-l4',\n];")
rep(R, L, "    levelIds: ['w8-l1', 'w8-l2', 'w8-l3'],", "    levelIds: ['w8-l1', 'w8-l2', 'w8-l3', 'w8-l4'],")
rep(R, L, "'Word Parts, Phrases and Sentences (sub-, tele-, bio- and more) · The Last Rift'", "'Word Parts, Sentences and Passages (sub-, tele-, bio- and more) · The Last Rift'")
rep(R, 'src/data/buildGround.ts', "// Painted build pads, centre in px", """// S-502: Blackout Hollow (W8-L4) stands in on Hydra Pools' map until the World batch, so it shares that ground.
BUILD_GROUND['w8-l4'] = BUILD_GROUND['w8-l3'];

// Painted build pads, centre in px""")
sp = open(f'{R}/src/game/sprites.ts', encoding='utf8').read()
a = re.search(r"^  'w8-l3': '([^']+)',.*\n", sp, re.M)
rep(R, 'src/game/sprites.ts', a.group(0), a.group(0) + f"  'w8-l4': '{a.group(1)}', // S-502: stand-in until the World batch\n")
ES = 'src/data/ellSpanish.ts'
A = "  // S-480: World 8 Level 3, Hydra Pools (Claude, Dec 27). New lines for the Spanish teacher review.\n"
rep(R, ES, A, "  // S-502: World 8 Level 4, Blackout Hollow (Claude, Dec 27). New lines for the Spanish teacher review.\n" + W.gloss(HAVE_GLOSS) + "\n\n" + A)
A = "  // S-480 (Claude). New lines for the Spanish teacher review.\n  'w8-l03-open-v1-1': [\n"
rep(R, ES, A, """  // S-502 (Claude). New lines for the Spanish teacher review.
  'w8-l04-open-v1-1': [
    'Esta es la Hondonada del Apagón. Un camino da vueltas por el fondo de la hondonada hasta nuestro campamento. Una torre puede estar abajo, en el fondo, o arriba, en el borde, pero no en la ladera. Las polillas bloquean las torres que están cerca del camino. Aquí leerás textos cortos, tres veces cada uno, y cada lectura sale mejor. Defiende el campamento.',
  ],
  'w8-l04-vic-v1-1': [
    'Las polillas se fueron y todas las luces están encendidas otra vez. Solo queda el corazón del rift.',
  ],
  'w8-l04-def-v1-1': [
    'Las criaturas del rift tomaron el campamento. Reagrúpate e inténtalo de nuevo.',
  ],
""" + A)
out = subprocess.run([sys.executable, '-I', f'{REPO}/tools/battle-orders/w8l4_orders.py', '--ts'], capture_output=True, text=True, check=True).stdout
bank, pas = out.split('\n\n// PASSAGES\n')
O = 'src/data/battleOrders.ts'
s = open(f'{R}/{O}', encoding='utf8').read(); A = re.search(r"^// S-480 .*$", s, re.M).group(0)
rep(R, O, A, "// S-502 (Claude, Dec 27): Blackout Hollow battle orders, from docs/W8-L4-ORDERS.md (48, checked decodable for W8-L4 with\n"
    "// tools/word_plan/check_passages.py; keys from tools/battle-orders/w8l4_orders.py). 13 are dialogue. The Nova Bomb is \"the nova\",\n"
    "// the Gloom Moth \"the moth\", the Prism Drake \"the glass drake\". Do not change an order, key or choice without Claude.\n" + bank + "\n\n" + A)
rep(R, O, "  'w8-l3': W8_L3_BATTLE_ORDERS,\n", "  'w8-l3': W8_L3_BATTLE_ORDERS,\n  'w8-l4': W8_L4_BATTLE_ORDERS,\n")
P = 'src/data/passages.ts'
rep(R, P, "export const PASSAGE_BANKS: Record<string, PassageEntry[]> = {\n", "// S-502 (Claude, Dec 27): Blackout Hollow. Two passages for each lock, and each kind of mark in four of the eight.\n" + pas.rstrip() + "\n\nexport const PASSAGE_BANKS: Record<string, PassageEntry[]> = {\n  'w8-l4': W8_L4_PASSAGES,\n")
print('S-502 applied')
