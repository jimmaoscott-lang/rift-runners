# S-233 (Claude, Dec 15): World 5 and its first level, Cinder Gate (W5-L1), words only. Locks ar and or, the first
# r-controlled vowels: rule cards, tile sounds, speech, voice checks, Spanish, the world, and the level (borrowing
# Barnacle Wreck's map, towers, waves and health until the World sitting).
# Usage: python3 -I s233_patch.py STUDIO_ROOT   (reads studio-code/S-233/w5l1-words.ts and the list builder)
import os, subprocess, sys
ROOT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, '..', '..', '..'))
WORDS_TS = open(os.path.join(REPO, 'studio-code', 'S-233', 'w5l1-words.ts'), encoding='utf-8').read()
sys.path.insert(0, os.path.join(HERE, '..'))
import w5l1_list
GLOSS = w5l1_list.gloss_rows()

def rep(path, old, new, count=1):
    p = os.path.join(ROOT, path)
    s = open(p, encoding='utf-8').read()
    assert s.count(old) == count, (path, s.count(old), old[:120])
    open(p, 'w', encoding='utf-8').write(s.replace(old, new))

L = 'src/data/level1.ts'
rep(L, "export type WorldId = 'training' | 'w1' | 'w2' | 'w3' | 'w4';", "export type WorldId = 'training' | 'w1' | 'w2' | 'w3' | 'w4' | 'w5';")
rep(L, "| 'w4-l4' | 'w4-l5' | (string & {});", "| 'w4-l4' | 'w4-l5' | 'w5-l1' | (string & {});")
rep(L, """    ruleAudioId: 'rule.ea_short.v1',
    ruleLine: 'The letters e and a can also say short e, like in head. Try one sound. If it is not a word you know, try the other.',
  },
""", """    ruleAudioId: 'rule.ea_short.v1',
    ruleLine: 'The letters e and a can also say short e, like in head. Try one sound. If it is not a word you know, try the other.',
  },
  // S-233 (Claude, Dec 15): ar and or, the first vowels with r. The r changes the vowel, so the two letters make one
  // sound and sit on one tile. One card for the pair: each pattern shows its own sound and key word.
  ar: {
    label: 'Vowel with r: ar',
    shortLabel: 'ar',
    sound: 'ar',
    show: '/ar/',
    word: 'car',
    ruleAudioId: 'rule.ar.v1',
    ruleLine: 'When r comes after a, the two letters make one sound: ar, like in car. You do not hear short a.',
  },
  or: {
    label: 'Vowel with r: or',
    shortLabel: 'or',
    sound: 'or',
    show: '/or/',
    word: 'corn',
    ruleAudioId: 'rule.or.v1',
    ruleLine: 'When r comes after o, the two letters make one sound: or, like in corn. You do not hear short o.',
  },
""")
rep(L, """  rewardSummary: 'The Leviathan Deep sealed',
  nextLevelId: undefined,""", """  rewardSummary: 'The Leviathan Deep sealed',
  nextLevelId: 'w5-l1',""")
CUTS = """
export const W5_L1_CUTSCENES: Record<CutsceneId, CutsceneScript> = {
  opening: {
    id: 'opening',
    title: 'Cinder Gate',
    subtitle: 'World 5 · Level 1 Opening',
    beats: [
      {
        id: 'w5-l01-open-v1-1',
        image: '/src/assets/images/cutscene_w3_l1_opening_1795720712774.jpg',
        motion: 'zoom',
        durationMs: 8000,
        speaker: 'The Rift Warden',
        voiceText: '',
        captions: [
          'Cinder Gate. Read every ar and or word to hold the dark arch.',
        ],
        accent: 'cyan',
      },
    ],
  },
  victory: {
    id: 'victory',
    title: 'Cinder Gate Sealed',
    subtitle: 'World 5 · Level 1 Victory',
    beats: [
      {
        id: 'w5-l01-vic-v1-1',
        image: '/src/assets/images/cutscene_w3_l1_victory_1795720712044.jpg',
        motion: 'lift',
        durationMs: 8000,
        speaker: 'The Rift Warden',
        voiceText: '',
        captions: [
          'Cinder Gate is sealed. The arch stands.',
        ],
        accent: 'cyan',
      },
    ],
  },
  defeat: {
    id: 'defeat',
    title: 'The Gate Fell',
    subtitle: 'World 5 · Level 1 Defeat',
    beats: [
      {
        id: 'w5-l01-def-v1-1',
        image: '/src/assets/images/cutscene_defeat_breach_1795457392970.jpg',
        motion: 'zoom',
        durationMs: 8000,
        speaker: 'The Rift Warden',
        voiceText: '',
        captions: [
          'Rift creatures took the gate. Regroup and try again.',
        ],
        accent: 'crimson',
      },
    ],
  },
};

export const W5_LEVEL1: LevelConfig = {
  ...W4_LEVEL4,
  id: 'w5-l1',
  worldId: 'w5',
  num: 1,
  worldName: 'World 5: The Ashfall Caldera',
  name: 'Cinder Gate',
  headline: 'Hold Cinder Gate',
  description:
    'A gate in the side of a volcano, where two roads cross over the lava. Hold the dark arch while you read words with ar and or.',
  wordsSummary: 'ar and or, the first vowels with r, with the blends and digraphs you know, plus runes',
  rewardSummary: 'Cinder Gate sealed',
  nextLevelId: undefined,
  vowels: ['ar', 'or'],
  runeRate: 0.25,
  realWords: W5_L1_REAL_WORDS,
  runes: W5_L1_RUNES,
  cutscenes: W5_L1_CUTSCENES,
  // Stand-in battle (S-233): Barnacle Wreck's map (spread above), towers, waves, health and start crystals, until the
  // World sitting gives Cinder Gate its own. Each stand-in is on its own line below.
  startCrystals: W4_LEVEL4.startCrystals,
  defenders: [...W4_LEVEL4.defenders],
  lockedSpecs: W4_LEVEL4.lockedSpecs,
  waves: W4_LEVEL4.waves,
  wavesByDifficulty: W4_LEVEL4.wavesByDifficulty,
  countScale: W4_LEVEL4.countScale,
  balance: { ...W4_LEVEL4.balance },
};
"""
rep(L, """W4_LEVEL5.balance = { easy: 0.06, normal: 0.16, hard: 0.14, expert: 0.18 };
""", """W4_LEVEL5.balance = { easy: 0.06, normal: 0.16, hard: 0.14, expert: 0.18 };

// ---------------------------------------------------------------------------
// World 5 · Level 1: Cinder Gate (locks ar and or, the first vowels with r)
// Word list by Claude (S-233). Do not change a word, rune or choice without Claude.
// for is never offered against four or fore, and or never against oar or ore: they sound the same.
// Until the World sitting it borrows Barnacle Wreck's map, towers, waves and health (stand-in, like S-201).
// ---------------------------------------------------------------------------
""" + WORDS_TS + CUTS)
rep(L, """  'w4-l5': W4_LEVEL5,
};""", """  'w4-l5': W4_LEVEL5,
  'w5-l1': W5_LEVEL1,
};""")
rep(L, """  'w4-l5',
];""", """  'w4-l5',
  'w5-l1',
];""")
rep(L, """    levelIds: ['w4-l1', 'w4-l2', 'w4-l3', 'w4-l4', 'w4-l5'],
  },
};

export const WORLD_ORDER: WorldId[] = ['w1', 'w2', 'w3', 'w4'];""", """    levelIds: ['w4-l1', 'w4-l2', 'w4-l3', 'w4-l4', 'w4-l5'],
  },
  w5: {
    id: 'w5',
    num: 5,
    name: 'World 5: The Ashfall Caldera',
    subtitle: 'Vowels with r (ar, or and more) · Lava Bridges',
    levelIds: ['w5-l1'],
  },
};

export const WORLD_ORDER: WorldId[] = ['w1', 'w2', 'w3', 'w4', 'w5'];""")

# Tile sounds.
A = 'src/lib/audio.ts'
rep(A, """  if (pat === 'ea_short') {
    if (targetIdx !== undefined && idx === targetIdx) return vowelSound || 'e';
    return normalizeTileSound(rawTile);
  }
""", """  if (pat === 'ea_short') {
    if (targetIdx !== undefined && idx === targetIdx) return vowelSound || 'e';
    return normalizeTileSound(rawTile);
  }

  // S-233: ar and or. The ar or or tile plays its own sound (snd:ar, snd:or). A final se says s (horse), a final ve
  // says v (carve). A final ce (force) and ge (large, charge, forge) play their own clips, which say s and j.
  if (pat === 'ar' || pat === 'or') {
    if (targetIdx !== undefined && idx === targetIdx) return vowelSound || pat;
    if (rawTile === 'se' && idx === tiles.length - 1) return 's';
    if (rawTile === 've' && idx === tiles.length - 1) return 'v';
    return normalizeTileSound(rawTile);
  }
""")

# Speech.
S = 'src/lib/speech.ts'
rep(S, """  ea_short: { base: 52, min: 28, forbiddenSwaps: ['i', 'eɪ', 'æ', 'ɪ'] },
};""", """  ea_short: { base: 52, min: 28, forbiddenSwaps: ['i', 'eɪ', 'æ', 'ɪ'] },
  // S-233: ar wants the ar sound, never or, er or short a; or wants the or sound, never ar or er.
  ar: { base: 52, min: 28, forbiddenSwaps: ['ɔ', 'oʊ', 'ɝ', 'ɚ', 'æ'] },
  or: { base: 52, min: 28, forbiddenSwaps: ['ɑ', 'ɝ', 'ɚ', 'ʌ', 'aʊ'] },
};""")
rep(S, """  if (['oo', 'ew', 'ue', 'ea_short'].includes(explicit)) {
    // no single-vowel key""", """  if (['oo', 'ew', 'ue', 'ea_short', 'ar', 'or'].includes(explicit)) {
    // no single-vowel key (S-233: car is not short a)""")
rep(S, """function ooWant(vowelSound?: string): string {
  return vowelSound === 'oo_book' ? 'ʊ' : 'u';
}
""", """function ooWant(vowelSound?: string): string {
  return vowelSound === 'oo_book' ? 'ʊ' : 'u';
}
// S-233: ar and or (r-controlled vowels). Azure scores the vowel and its r as one sound (ar as in car, or as in
// corn). For an ar or or word that sound is read as its vowel alone, so the checks below treat it like any vowel.
// Unlike short o and aw, the ar vowel and the or vowel are never taken for each other: far read as for is a miss.
const R_VOWEL_AS: Record<string, string> = { 'ɑɹ': 'ɑ', 'ɔɹ': 'ɔ' };
const R_CONTROLLED_OK: Record<string, string[]> = { ar: ['ɑ', 'a'], or: ['ɔ', 'oʊ', 'o'] };
const R_CONTROLLED_NAME: Record<string, string> = { 'ɑ': 'ar', 'a': 'ar', 'ɔ': 'or', 'oʊ': 'or', 'o': 'or', 'ɝ': 'er', 'ɚ': 'er' };
""")
rep(S, """  const juToU = (q: string) => (q === 'ju' ? 'u' : q);
  const ph:""", """  // S-233: only for ar and or words, an r-coloured vowel (ar, or) is read as its vowel.
  const rControlled = ['ar', 'or'].includes(normalizePatternKey(opts?.pattern));
  const juToU = (q: string) => (q === 'ju' ? 'u' : rControlled && R_VOWEL_AS[q] ? R_VOWEL_AS[q] : q);
  const ph:""")
rep(S, "'au', 'oo', 'ew', 'ue', 'ea_short'].includes(activeProfile.pattern)", "'au', 'oo', 'ew', 'ue', 'ea_short', 'ar', 'or'].includes(activeProfile.pattern)")
rep(S, """      ? ooWant(opts?.vowelSound)
      : VOWEL_TEAM_WANT[explicitKey] || shortVowel(target) || v.p;""", """      ? ooWant(opts?.vowelSound)
      : rControlled
      ? R_CONTROLLED_OK[explicitKey][0]
      : VOWEL_TEAM_WANT[explicitKey] || shortVowel(target) || v.p;""")
rep(S, """  if (explicitKey === 'oo') ok = ['u', 'ʊ'];
""", """  if (explicitKey === 'oo') ok = ['u', 'ʊ'];
  if (rControlled) ok = R_CONTROLLED_OK[explicitKey].slice();
""")
rep(S, """      expected: ipaToPlainSound(want),
      heard: ipaToPlainSound(top),
      score: Math.round(vs),""", """      expected: rControlled ? explicitKey : ipaToPlainSound(want),
      heard: rControlled ? (top && R_CONTROLLED_NAME[top]) || ipaToPlainSound(top) : ipaToPlainSound(top),
      score: Math.round(vs),""")

# Rule card, lock colours, voice check.
rep('src/components/SoundRuleModal.tsx', """    pattern === 'ue' ||
    pattern === 'ea_short';""", """    pattern === 'ue' ||
    pattern === 'ea_short' ||
    pattern === 'ar' ||
    pattern === 'or';""")
rep('src/components/BattleHUD.tsx', """  ew: LOCK_STYLE_PALETTE[2],
  ue: LOCK_STYLE_PALETTE[3],
};""", """  ew: LOCK_STYLE_PALETTE[2],
  ue: LOCK_STYLE_PALETTE[3],
  ar: LOCK_STYLE_PALETTE[0],
  or: LOCK_STYLE_PALETTE[4],
};""")
rep('src/components/QuickVoiceCheckModal.tsx', """    tip: 'Here ea says short e. Open your mouth a little: e, like in head.',
    swapHint: 'Say the short e, so head does not turn into heed.',
  },
""", """    tip: 'Here ea says short e. Open your mouth a little: e, like in head.',
    swapHint: 'Say the short e, so head does not turn into heed.',
  },
  // S-233: ar and or.
  ar: {
    label: 'Vowel with r (ar)',
    soundTile: 'ar',
    anchor: 'farm',
    contrast: 'form',
    contrastPattern: 'or',
    tip: 'Open your mouth wide, then pull your tongue back for the r: ar, like in car.',
    swapHint: 'Keep your mouth open wide, so farm does not turn into form.',
  },
  or: {
    label: 'Vowel with r (or)',
    soundTile: 'or',
    anchor: 'form',
    contrast: 'farm',
    contrastPattern: 'ar',
    tip: 'Round your lips, then pull your tongue back for the r: or, like in corn.',
    swapHint: 'Keep your lips round, so form does not turn into farm.',
  },
""")

# Spanish.
E = 'src/data/ellSpanish.ts'
rep(E, """    bridgeEs: 'Es parecido a la "e" de "mesa": "head" suena "jed", no "jid".',
  },
""", """    bridgeEs: 'Es parecido a la "e" de "mesa": "head" suena "jed", no "jid".',
  },
  // S-233 (Claude, Dec 15): ar and or. New lines for the Spanish teacher review.
  ar: {
    labelEs: 'Vocal con "r": "ar"',
    tipEs: 'Cuando la "r" va después de la "a", las dos letras hacen un solo sonido: "ar", como en "car". La "r" del inglés no vibra: la lengua va hacia atrás y no toca nada.',
    bridgeEs: 'La "a" es casi la de "mar". Cuidado con "ar" y "or": "farm" es granja y "form" es forma.',
  },
  or: {
    labelEs: 'Vocal con "r": "or"',
    tipEs: 'Cuando la "r" va después de la "o", las dos letras hacen un solo sonido: "or", como en "corn". La "r" del inglés no vibra: la lengua va hacia atrás y no toca nada.',
    bridgeEs: 'La "o" es casi la de "por". Redondea los labios, para que "form" no suene como "farm".',
  },
""")
rep(E, """  foam: { es: 'espuma', enDef: 'Many small bubbles on water.' },
};""", """  foam: { es: 'espuma', enDef: 'Many small bubbles on water.' },
  // S-233: World 5 Level 1, Cinder Gate (Claude, Dec 15).
""" + GLOSS + """
};""")
rep(E, """  'w4-l05-def-v1-1': [
    'Las criaturas del rift tomaron el santuario. Reagrúpate e inténtalo de nuevo.',
  ],""", """  'w4-l05-def-v1-1': [
    'Las criaturas del rift tomaron el santuario. Reagrúpate e inténtalo de nuevo.',
  ],
  'w5-l01-open-v1-1': [
    'La Puerta de Ceniza. Lee cada palabra con ar y or para defender el arco oscuro.',
  ],
  'w5-l01-vic-v1-1': [
    'La Puerta de Ceniza está sellada. El arco sigue en pie.',
  ],
  'w5-l01-def-v1-1': [
    'Las criaturas del rift tomaron la puerta. Reagrúpate e inténtalo de nuevo.',
  ],""")

# Stand-in map picture and tower ground (Barnacle Wreck's), until the World sitting.
SPR = 'src/game/sprites.ts'
rep(SPR, """  'w4-l5': '/src/assets/images/map_w4_l5_leviathan_deep_1797142359921.jpg',
};""", """  'w4-l5': '/src/assets/images/map_w4_l5_leviathan_deep_1797142359921.jpg',
  'w5-l1': '', // S-233: set just below this list
};

// S-233: stand-in until the World sitting wires the Cinder Gate painting: the level shows Barnacle Wreck's map.
MAP_URLS['w5-l1'] = MAP_URLS['w4-l4'];""")
G = 'src/data/buildGround.ts'
rep(G, """  ],
};

// Painted build pads, centre in px on the 1600 x 900 map (W2-L5's twelve rune pads).""", """  ],
};

// S-233: Cinder Gate (W5-L1) uses Barnacle Wreck's map until its own painting is wired in; it shares Barnacle Wreck's ground.
BUILD_GROUND['w5-l1'] = BUILD_GROUND['w4-l4'];

// Painted build pads, centre in px on the 1600 x 900 map (W2-L5's twelve rune pads).""")
print('S-233 patch applied')
