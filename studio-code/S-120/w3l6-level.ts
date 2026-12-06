export const W3_L6_CUTSCENES: Record<CutsceneId, CutsceneScript> = {
  opening: {
    id: 'opening',
    title: 'Stormspire Keep',
    subtitle: 'World 3 · Level 6 Opening',
    beats: [
      {
        id: 'w3-l06-open-v1-1',
        image: '/src/assets/images/cutscene_w3_l1_opening_1795720712774.jpg',
        motion: 'zoom',
        durationMs: 8000,
        speaker: 'The Rift Warden',
        voiceText: '',
        captions: [
          'Stormspire Keep. Read every silent e word to hold the keep.',
        ],
        accent: 'cyan',
      },
    ],
  },
  victory: {
    id: 'victory',
    title: 'Stormspire Keep Sealed',
    subtitle: 'World 3 · Level 6 Victory',
    beats: [
      {
        id: 'w3-l06-vic-v1-1',
        image: '/src/assets/images/cutscene_w3_l1_victory_1795720712044.jpg',
        motion: 'lift',
        durationMs: 8000,
        speaker: 'The Rift Warden',
        voiceText: '',
        captions: [
          'Stormspire Keep is sealed. The Silver Spires are yours.',
        ],
        accent: 'cyan',
      },
    ],
  },
  defeat: {
    id: 'defeat',
    title: 'Keep Breached',
    subtitle: 'World 3 · Level 6 Defeat',
    beats: [
      {
        id: 'w3-l06-def-v1-1',
        image: '/src/assets/images/cutscene_defeat_breach_1795457392970.jpg',
        motion: 'zoom',
        durationMs: 8000,
        speaker: 'The Rift Warden',
        voiceText: '',
        captions: [
          'The rift creatures stormed the keep. Regroup and try again.',
        ],
        accent: 'crimson',
      },
    ],
  },
};

export const W3_LEVEL6: LevelConfig = {
  ...W3_LEVEL5,
  id: 'w3-l6',
  num: 6,
  name: 'Stormspire Keep',
  headline: 'Hold Stormspire Keep',
  description:
    'Storm clouds ring a keep at the top of the Silver Spires. Hold the keep while you read every silent e long vowel, with all the blends and endings you have learned.',
  wordsSummary: 'silent e long vowels (a_e, i_e, o_e, u_e) with the blends and digraphs from Worlds 2 and 3, plus runes',
  rewardSummary: 'Stormspire Keep sealed',
  nextLevelId: undefined,
  vowels: ['a_e', 'i_e', 'o_e', 'u_e'],
  runeRate: 0.30,
  realWords: W3_L6_REAL_WORDS,
  runes: W3_L6_RUNES,
  cutscenes: W3_L6_CUTSCENES,
};
