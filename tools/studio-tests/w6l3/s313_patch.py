"""S-313 (Claude, Dec 20): Cloud Deck words. Applies to a scratch Studio copy with S-312.
Usage: python3 -I s313_patch.py ROOT"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..'))
from rep import rep
import w6l3_list as L
R = sys.argv[1]
real, runes = L.rows()
LV = 'src/data/level1.ts'

rep(R, LV, "| 'w6-l1' | 'w6-l2' | (string & {});", "| 'w6-l1' | 'w6-l2' | 'w6-l3' | (string & {});")
rep(R, LV, """  rewardSummary: 'Hangar Nine held',
  nextLevelId: undefined,""", """  rewardSummary: 'Hangar Nine held',
  nextLevelId: 'w6-l3', // S-313""")

words = L.ts(real, runes)
block = """  enemiesSummary: 'Jet Troopers and Riot Mechs, with Skyport Docks and World 5 creatures',
  trapPower: undefined,
};
"""
new = block + """
// ---------------------------------------------------------------------------
// S-313 (Claude, Dec 20): World 6 Level 3, Cloud Deck. Consonant-le (can | dle, ta | ble) and three consonants in the
// middle (hun | dred). Every word is a two-part word with syllable tiles and the split before tile 1; the le part plays
// its own syl: clip. Runes are tap only (noSpeak). Rows written by tools/studio-tests/w6l3_list.py in the director's
// repo: do not add, drop or change a row without Claude. Until S-317 the level borrows Hangar Nine's map, towers,
// waves and health.
// ---------------------------------------------------------------------------
""" + words + """
export const W6_L3_CUTSCENES: Record<CutsceneId, CutsceneScript> = {
  opening: {
    id: 'opening',
    title: 'Cloud Deck',
    subtitle: 'World 6 · Level 3 Opening',
    beats: [
      {
        id: 'w6-l03-open-v1-1',
        image: '/src/assets/images/cutscene_w3_l1_opening_1795720712774.jpg',
        motion: 'zoom',
        durationMs: 8000,
        speaker: 'The Rift Warden',
        voiceText: '',
        captions: [
          'The top of the base, out in the clouds. If a word ends in le, count back three letters and split there. Keep a blend in one part.',
        ],
        accent: 'cyan',
      },
    ],
  },
  victory: {
    id: 'victory',
    title: 'Cloud Deck Held',
    subtitle: 'World 6 · Level 3 Victory',
    beats: [
      {
        id: 'w6-l03-vic-v1-1',
        image: '/src/assets/images/cutscene_w3_l1_victory_1795720712044.jpg',
        motion: 'lift',
        durationMs: 8000,
        speaker: 'The Rift Warden',
        voiceText: '',
        captions: [
          'The base is held. The beacon still shines.',
        ],
        accent: 'cyan',
      },
    ],
  },
  defeat: {
    id: 'defeat',
    title: 'The Base Fell',
    subtitle: 'World 6 · Level 3 Defeat',
    beats: [
      {
        id: 'w6-l03-def-v1-1',
        image: '/src/assets/images/cutscene_defeat_breach_1795457392970.jpg',
        motion: 'zoom',
        durationMs: 8000,
        speaker: 'The Rift Warden',
        voiceText: '',
        captions: [
          'Rift creatures took the base. Regroup and try again.',
        ],
        accent: 'crimson',
      },
    ],
  },
};

export const W6_LEVEL3: LevelConfig = {
  ...W6_LEVEL2,
  id: 'w6-l3',
  num: 3,
  name: 'Cloud Deck',
  headline: 'Hold Cloud Deck',
  description:
    'A ring of planks high in the clouds, around one big open well. Hold the beacon while you read words in two parts.',
  wordsSummary: 'a consonant and le at the end (can|dle, ta|ble) and three consonants in the middle (hun|dred), plus runes',
  rewardSummary: 'Cloud Deck held',
  nextLevelId: undefined,
  vowels: ['cle', 'vcccv'],
  runeRate: 0.15,
  realWords: W6_L3_REAL_WORDS,
  runes: W6_L3_RUNES,
  cutscenes: W6_L3_CUTSCENES,
};
"""
rep(R, LV, block, new)
rep(R, LV, """  'w6-l2': W6_LEVEL2,
};""", """  'w6-l2': W6_LEVEL2,
  'w6-l3': W6_LEVEL3,
};""")
rep(R, LV, """  'w6-l2',
];""", """  'w6-l2',
  'w6-l3',
];""")
rep(R, LV, "    levelIds: ['w6-l1', 'w6-l2'],", "    levelIds: ['w6-l1', 'w6-l2', 'w6-l3'],")

ES = 'src/data/ellSpanish.ts'
rep(R, ES, "  // S-303: World 6 Level 2, Hangar Nine (Claude, Dec 19).\n",
    "  // S-313: World 6 Level 3, Cloud Deck (Claude, Dec 20).\n" + L.gloss() + "\n  // S-303: World 6 Level 2, Hangar Nine (Claude, Dec 19).\n")
rep(R, ES, """  'w6-l02-def-v1-1': [
    'Las criaturas del rift tomaron el hangar. Reagrúpate e inténtalo de nuevo.',
  ],
""", """  'w6-l02-def-v1-1': [
    'Las criaturas del rift tomaron el hangar. Reagrúpate e inténtalo de nuevo.',
  ],
  'w6-l03-open-v1-1': [
    'La parte de arriba de la base, entre las nubes. Si una palabra termina en le, cuenta tres letras desde el final y separa ahí. Deja juntas las consonantes que van juntas.',
  ],
  'w6-l03-vic-v1-1': [
    'La base está a salvo. La baliza sigue brillando.',
  ],
  'w6-l03-def-v1-1': [
    'Las criaturas del rift tomaron la base. Reagrúpate e inténtalo de nuevo.',
  ],
""")
rep(R, 'src/data/buildGround.ts', "\n// Painted build pads", """
// S-313: Cloud Deck (W6-L3) uses Hangar Nine's map until its own painting is wired in (S-317); it shares its ground.
BUILD_GROUND['w6-l3'] = BUILD_GROUND['w6-l2'];

// Painted build pads""")
rep(R, 'src/game/sprites.ts', "  'w6-l2': '/src/assets/images/map_w6_l2_hangar_nine_1797714623253.jpg', // S-307\n",
    "  'w6-l2': '/src/assets/images/map_w6_l2_hangar_nine_1797714623253.jpg', // S-307\n"
    "  'w6-l3': '/src/assets/images/map_w6_l2_hangar_nine_1797714623253.jpg', // S-313: Hangar Nine's map until the World batch\n")
print('S-313 applied')
