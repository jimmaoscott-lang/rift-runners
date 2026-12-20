"""S-327 (Claude, Dec 20): Storm Gantry words. Applies to a scratch Studio copy with S-326.
Usage: python3 -I s327_patch.py ROOT"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..'))
from rep import rep
import w6l4_list as L
R = sys.argv[1]
real, runes = L.rows()
LV = 'src/data/level1.ts'

rep(R, LV, "| 'w6-l1' | 'w6-l2' | 'w6-l3' | (string & {});", "| 'w6-l1' | 'w6-l2' | 'w6-l3' | 'w6-l4' | (string & {});")
rep(R, LV, """  rewardSummary: 'Cloud Deck held',
  nextLevelId: undefined,""", """  rewardSummary: 'Cloud Deck held',
  nextLevelId: 'w6-l4', // S-327""")

words = L.ts(real, runes)
block = """  enemiesSummary: 'Cloud Rays and Storm Mechs, with Hangar Nine and Skyport Docks machines',
  trapPower: undefined,
};
"""
new = block + """
// ---------------------------------------------------------------------------
// S-327 (Claude, Dec 20): World 6 Level 4, Storm Gantry. Long words of three or four parts (fan | tas | tic,
// hel | i | cop | ter) and two vowels that split (li | on). Every word has syllable tiles with a split mark before
// every part after the first (S-326). Runes are tap only (noSpeak). Rows written by tools/studio-tests/w6l4_list.py in
// the director's repo: do not add, drop or change a row without Claude. Until S-331 the level borrows Cloud Deck's
// map, towers, waves and health.
// ---------------------------------------------------------------------------
""" + words + """
export const W6_L4_CUTSCENES: Record<CutsceneId, CutsceneScript> = {
  opening: {
    id: 'opening',
    title: 'Storm Gantry',
    subtitle: 'World 6 · Level 4 Opening',
    beats: [
      {
        id: 'w6-l04-open-v1-1',
        image: '/src/assets/images/cutscene_w3_l1_opening_1795720712774.jpg',
        motion: 'zoom',
        durationMs: 8000,
        speaker: 'The Rift Warden',
        voiceText: '',
        captions: [
          'The top of the gantry, in the storm. A long word is just more parts. Find the vowels, split, and read each part. Two vowels that are not a team split too.',
        ],
        accent: 'cyan',
      },
    ],
  },
  victory: {
    id: 'victory',
    title: 'Storm Gantry Held',
    subtitle: 'World 6 · Level 4 Victory',
    beats: [
      {
        id: 'w6-l04-vic-v1-1',
        image: '/src/assets/images/cutscene_w3_l1_victory_1795720712044.jpg',
        motion: 'lift',
        durationMs: 8000,
        speaker: 'The Rift Warden',
        voiceText: '',
        captions: [
          'The gantry is held. The storm rod still stands.',
        ],
        accent: 'cyan',
      },
    ],
  },
  defeat: {
    id: 'defeat',
    title: 'The Gantry Fell',
    subtitle: 'World 6 · Level 4 Defeat',
    beats: [
      {
        id: 'w6-l04-def-v1-1',
        image: '/src/assets/images/cutscene_defeat_breach_1795457392970.jpg',
        motion: 'zoom',
        durationMs: 8000,
        speaker: 'The Rift Warden',
        voiceText: '',
        captions: [
          'Rift creatures took the gantry. Regroup and try again.',
        ],
        accent: 'crimson',
      },
    ],
  },
};

export const W6_LEVEL4: LevelConfig = {
  ...W6_LEVEL3,
  id: 'w6-l4',
  num: 4,
  name: 'Storm Gantry',
  headline: 'Hold Storm Gantry',
  description:
    'The top of a steel frame in a storm, with one cross beam both roads must walk. Hold the storm rod while you read long words.',
  wordsSummary: 'long words in three or four parts (fan|tas|tic) and two vowels that split (li|on), plus runes',
  rewardSummary: 'Storm Gantry held',
  nextLevelId: undefined,
  vowels: ['multi3', 'v_v'],
  runeRate: 0.15,
  realWords: W6_L4_REAL_WORDS,
  runes: W6_L4_RUNES,
  cutscenes: W6_L4_CUTSCENES,
};
"""
rep(R, LV, block, new)
rep(R, LV, """  'w6-l3': W6_LEVEL3,
};""", """  'w6-l3': W6_LEVEL3,
  'w6-l4': W6_LEVEL4,
};""")
rep(R, LV, """  'w6-l3',
];""", """  'w6-l3',
  'w6-l4',
];""")
rep(R, LV, "    levelIds: ['w6-l1', 'w6-l2', 'w6-l3'],", "    levelIds: ['w6-l1', 'w6-l2', 'w6-l3', 'w6-l4'],")

ES = 'src/data/ellSpanish.ts'
rep(R, ES, "  // S-313: World 6 Level 3, Cloud Deck (Claude, Dec 20).\n",
    "  // S-327: World 6 Level 4, Storm Gantry (Claude, Dec 20).\n" + L.gloss() + "\n  // S-313: World 6 Level 3, Cloud Deck (Claude, Dec 20).\n")
rep(R, ES, """  'w6-l03-def-v1-1': [
    'Las criaturas del rift tomaron la base. Reagrúpate e inténtalo de nuevo.',
  ],
""", """  'w6-l03-def-v1-1': [
    'Las criaturas del rift tomaron la base. Reagrúpate e inténtalo de nuevo.',
  ],
  'w6-l04-open-v1-1': [
    'La parte de arriba de la grúa, en la tormenta. Una palabra larga solo tiene más partes. Busca las vocales, sepárala y lee cada parte. Dos vocales que no forman un equipo también se separan.',
  ],
  'w6-l04-vic-v1-1': [
    'La grúa está a salvo. El pararrayos sigue en pie.',
  ],
  'w6-l04-def-v1-1': [
    'Las criaturas del rift tomaron la grúa. Reagrúpate e inténtalo de nuevo.',
  ],
""")
BG = 'src/data/buildGround.ts'
rep(R, BG, "\n// Painted build pads", """
// S-327: Storm Gantry (W6-L4) uses Cloud Deck's map until its own painting is wired in (S-331); it shares its ground.
BUILD_GROUND['w6-l4'] = BUILD_GROUND['w6-l3'];

// Painted build pads""")
rep(R, 'src/game/sprites.ts', "  'w6-l3': '/src/assets/images/map_w6_l3_cloud_deck_1797725024372.jpg', // S-317\n",
    "  'w6-l3': '/src/assets/images/map_w6_l3_cloud_deck_1797725024372.jpg', // S-317\n"
    "  'w6-l4': '/src/assets/images/map_w6_l3_cloud_deck_1797725024372.jpg', // S-327: Cloud Deck's map until the World batch\n")
print('S-327 applied')
