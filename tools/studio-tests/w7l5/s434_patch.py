"""S-434 (Claude, Dec 24): Keeper Throne (W7-L5), the World 7 boss level: words, made-up words, four locks, scene captions, on
Shifting Sands' map as a stand-in. Applies to Studio 28b7d43. Usage: python3 s434_patch.py ROOT"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from rep import rep
R = sys.argv[1]
REPO = os.path.abspath(os.path.join(HERE, '../../..'))
plan = next(l for l in json.load(open(f'{REPO}/docs/word-plan.json', encoding='utf8'))['levels'] if l['id'] == 'w7-boss')
REAL = [e['w'] for e in plan['realWords']]
RUNES = [e['w'] for e in plan['runes']]
assert len(REAL) == 64 == len(set(REAL)) and len(RUNES) == 12
assert plan['locks'] == ['ed', 'ly', 're', 'tion_sion'] and plan['runeShare'] == 0.15

def block(ws):
    return '\n'.join('  ' + ' '.join(f"'{w}'," for w in ws[i:i + 8]) for i in range(0, len(ws), 8))

L = 'src/data/level1.ts'
rep(R, L, "| 'w7-l3' | 'w7-l4' | (string & {});", "| 'w7-l3' | 'w7-l4' | 'w7-l5' | (string & {});")
rep(R, L, "  rewardSummary: 'Shifting Sands held',\n  nextLevelId: undefined,", "  rewardSummary: 'Shifting Sands held',\n  nextLevelId: 'w7-l5', // S-434")

def scene(cid, title, sub, bid, img, motion, cap, accent):
    return f"""  {cid}: {{
    id: '{cid}',
    title: '{title}',
    subtitle: 'World 7 · Level 5 {sub}',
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
G = ', '.join(f"{k}: '{v}'" for k, v in plan['lockGroups'].items())
new = f"""// ---------------------------------------------------------------------------
// S-434 (Claude, Dec 24): World 7 · Level 5, Keeper Throne, the World 7 boss level. The boss review: every word part of World 7.
// Four locks, one for each level of the world (lockGroups): -ed (Vault Gate: -s, -es, -ed, -ing); -ly (Rune Hall: -er, -est, -ly,
// -ful, -less, -ness, -ment); re- (Gilded Crypt: un-, re-, pre-, dis-, mis-); -tion and -sion (Shifting Sands: -tion, -sion, -ture,
// -able, -ible and the roots). Every word and rune comes from W7-L1 to W7-L4 with the same tiles, tap choices, speech rule and
// clip, so they are picked from those banks by name. Do not add, drop or change a word without Claude. Until the World batch it
// borrows Shifting Sands' map, towers, waves and health (stand-in).
// ---------------------------------------------------------------------------
export const W7_L5_REAL_WORDS: WordEntry[] = pickWords(
  [...W7_L1_REAL_WORDS, ...W7_L2_REAL_WORDS, ...W7_L3_REAL_WORDS, ...W7_L4_REAL_WORDS],
  [
{block(REAL)}
  ]
);

export const W7_L5_RUNES: WordEntry[] = pickWords(
  [...W7_L1_RUNES, ...W7_L2_RUNES, ...W7_L3_RUNES, ...W7_L4_RUNES],
  [
{block(RUNES)}
  ]
);

export const W7_L5_CUTSCENES: Record<CutsceneId, CutsceneScript> = {{
{scene('opening', 'Keeper Throne', 'Opening', 'w7-l05-open-v1-1', 'cutscene_w3_l1_opening_1795720712774.jpg', 'zoom', 'The last door of the vault. The Keeper sits on its throne, and the rift glows behind it. Use every word part you know, and hold the camp.', 'cyan')}{scene('victory', 'The Vault Is Quiet', 'Victory', 'w7-l05-vic-v1-1', 'cutscene_w3_l1_victory_1795720712044.jpg', 'lift', 'The Keeper has fallen, and the rift is shut. The vault is quiet at last.', 'cyan')}{scene('defeat', 'The Camp Fell', 'Defeat', 'w7-l05-def-v1-1', 'cutscene_defeat_breach_1795457392970.jpg', 'zoom', 'Rift creatures took the camp. Regroup and try again.', 'crimson')}}};

export const W7_LEVEL5: LevelConfig = {{
  ...W7_LEVEL4,
  id: 'w7-l5',
  num: 5,
  name: 'Keeper Throne',
  headline: 'Hold Keeper Throne',
  description:
    'The throne room at the heart of the vault. One door, and one road with a long stretch across the room. Hold the camp while you read words with every part you know.',
  wordsSummary: 'every word part of the vault: plan|ned, sud|den|ly, re|charge, pro|tec|tion, plus runes',
  rewardSummary: 'The vault is quiet. World 7 complete',
  nextLevelId: undefined,
  vowels: ['ed', 'ly', 're', 'tion_sion'],
  lockGroups: {{ {G} }},
  runeRate: 0.15,
  realWords: W7_L5_REAL_WORDS,
  runes: W7_L5_RUNES,
  cutscenes: W7_L5_CUTSCENES,
}};

"""
A = "// Expert Wave 1 for World 2 (Claude, S-51):"
rep(R, L, A, new + A)
rep(R, L, "  'w7-l4': W7_LEVEL4,\n", "  'w7-l4': W7_LEVEL4,\n  'w7-l5': W7_LEVEL5,\n")
rep(R, L, "  'w7-l4',\n];", "  'w7-l4',\n  'w7-l5',\n];")
rep(R, L, "levelIds: ['w7-l1', 'w7-l2', 'w7-l3', 'w7-l4'],", "levelIds: ['w7-l1', 'w7-l2', 'w7-l3', 'w7-l4', 'w7-l5'],")
rep(R, 'src/components/TitleScreen.tsx', "'w5-l5', 'w6-l5']);", "'w5-l5', 'w6-l5', 'w7-l5']);")
rep(R, 'src/data/buildGround.ts', "// Painted build pads, centre in px", """// S-434: Keeper Throne (W7-L5) stands in on Shifting Sands' map until the World batch, so it shares that ground.
BUILD_GROUND['w7-l5'] = BUILD_GROUND['w7-l4'];

// Painted build pads, centre in px""")
sp = open(f'{R}/src/game/sprites.ts', encoding='utf8').read()
row = re.search(r"^  'w7-l4': '([^']+)',.*\n", sp, re.M)
rep(R, 'src/game/sprites.ts', row.group(0), row.group(0) + f"  'w7-l5': '{row.group(1)}', // S-434: stand-in until the World batch\n")
rep(R, 'src/data/ellSpanish.ts', "  // S-416 (Claude). New lines for the Spanish teacher review.\n  'w7-l04-open-v1-1': [\n", """  // S-434 (Claude). New lines for the Spanish teacher review.
  'w7-l05-open-v1-1': [
    'La última puerta de la bóveda. El Guardián está sentado en su trono y el rift brilla detrás de él. Usa todas las partes de palabras que conoces y defiende el campamento.',
  ],
  'w7-l05-vic-v1-1': [
    'El Guardián ha caído y el rift está cerrado. Por fin la bóveda está en silencio.',
  ],
  'w7-l05-def-v1-1': [
    'Las criaturas del rift tomaron el campamento. Reagrúpate e inténtalo de nuevo.',
  ],
  // S-416 (Claude). New lines for the Spanish teacher review.
  'w7-l04-open-v1-1': [
""")
print('S-434 applied')
