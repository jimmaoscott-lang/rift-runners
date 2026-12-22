"""S-359 (Claude, Dec 22): Overlord Spire (W6-L5) reading level: words, runes, locks, cutscene words, on Storm Gantry's map
as a stand-in. Applies to a scratch Studio copy at d98aaf4. Usage: python3 -I s359_patch.py ROOT"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from rep import rep
R = sys.argv[1]
REPO = os.path.abspath(os.path.join(HERE, '../../..'))
plan = next(l for l in json.load(open(f'{REPO}/docs/word-plan.json', encoding='utf8'))['levels'] if l['id'] == 'w6-boss')

REAL = """target signal magnet helmet cannon rescue attack impact airship lookout takeoff spaceship
monster fortress explode hundred robot pilot hero zero final secret broken bonus
radar program protect planet comet metal level finish battle puzzle simple single
handle temple jungle struggle shuttle throttle table cable noble eagle fantastic gigantic
magnetic electric satellite helicopter altitude hurricane volcano enemy giant lion riot fuel
sky fly happy heavy"""
RUNES = "hupjen vumfom natfop prufeg smojod frodib blupple pruggle fluddle blinfatep zinkodeb voem"

def names(o):
    """Every word name in the plan entry (its rows are lists or dicts)."""
    out = set()
    def walk(x):
        if isinstance(x, str): out.add(x)
        elif isinstance(x, dict): [walk(v) for v in x.values()]; out.update(x.keys())
        elif isinstance(x, (list, tuple)): [walk(v) for v in x]
    walk(o)
    return out
have = names(plan)
missing = [w for w in (REAL + ' ' + RUNES).split() if w not in have]
assert not missing, missing
assert len(REAL.split()) == 64 and len(RUNES.split()) == 12

def block(s):
    return '\n'.join('  ' + ' '.join(f"'{w}'," for w in l.split()) for l in s.split('\n'))

L = 'src/data/level1.ts'
rep(R, L, "| 'w6-l3' | 'w6-l4' | (string & {});", "| 'w6-l3' | 'w6-l4' | 'w6-l5' | (string & {});")
rep(R, L, """  rewardSummary: 'Storm Gantry held',
  nextLevelId: undefined,""", """  rewardSummary: 'Storm Gantry held',
  nextLevelId: 'w6-l5', // S-359""")

def scene(cid, title, sub, bid, img, motion, cap, accent):
    return f"""  {cid}: {{
    id: '{cid}',
    title: '{title}',
    subtitle: 'World 6 · Level 5 {sub}',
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
// S-359 (Claude, Dec 22): World 6 · Level 5, Overlord Spire, the World 6 boss level. The boss review: every way to split
// a word. Four locks by the split (lockGroups): two consonants in the middle (vccv, compound, vcccv); one consonant
// (open, flex); consonant-le (cle); long words (multi3, v_v). Every word and rune comes from W6-L1 to W6-L4 with the
// same tiles, tap choices, speech rule and clip, so they are picked from those banks by name (sky, fly, happy and heavy
// are review and fill no lock). Do not add, drop or change a word without Claude. Until the World batch it borrows Storm
// Gantry's map, towers, waves and health (stand-in, like S-276).
// ---------------------------------------------------------------------------
export const W6_L5_REAL_WORDS: WordEntry[] = pickWords(
  [...W6_L1_REAL_WORDS, ...W6_L2_REAL_WORDS, ...W6_L3_REAL_WORDS, ...W6_L4_REAL_WORDS],
  [
{block(REAL)}
  ]
);

export const W6_L5_RUNES: WordEntry[] = pickWords(
  [...W6_L1_RUNES, ...W6_L2_RUNES, ...W6_L3_RUNES, ...W6_L4_RUNES],
  [
{block(RUNES)}
  ]
);

export const W6_L5_CUTSCENES: Record<CutsceneId, CutsceneScript> = {{
{scene('opening', 'Overlord Spire', 'Opening', 'w6-l05-open-v1-1', 'cutscene_w3_l1_opening_1795720712774.jpg', 'zoom', 'Overlord Spire. The robot in charge of the sky fortress waits behind the gate. Use every way you know to split a word, and hold the beacon.', 'cyan')}{scene('victory', 'The Fortress Went Dark', 'Victory', 'w6-l05-vic-v1-1', 'cutscene_w3_l1_victory_1795720712044.jpg', 'lift', 'The fortress went dark. The skyport is safe.', 'cyan')}{scene('defeat', 'The Beacon Fell', 'Defeat', 'w6-l05-def-v1-1', 'cutscene_defeat_breach_1795457392970.jpg', 'zoom', 'Rift creatures took the beacon. Regroup and try again.', 'crimson')}}};

export const W6_LEVEL5: LevelConfig = {{
  ...W6_LEVEL4,
  id: 'w6-l5',
  num: 5,
  name: 'Overlord Spire',
  headline: 'Hold Overlord Spire',
  description:
    'A fortress high in the sky, with one road down four terraces from the gate. Hold the beacon while you read words split every way you know.',
  wordsSummary: 'every way to split a word: tar|get, ro|bot, met|al, bat|tle, fan|tas|tic, li|on, plus review words and runes',
  rewardSummary: 'The fortress went dark. World 6 complete',
  nextLevelId: undefined,
  vowels: ['vccv', 'open', 'cle', 'multi3'],
  lockGroups: {{ compound: 'vccv', vcccv: 'vccv', flex: 'open', v_v: 'multi3' }},
  runeRate: 0.15,
  realWords: W6_L5_REAL_WORDS,
  runes: W6_L5_RUNES,
  cutscenes: W6_L5_CUTSCENES,
}};

"""
rep(R, L, "// Expert Wave 1 for World 2 (Claude, S-51):", new + "// Expert Wave 1 for World 2 (Claude, S-51):")
rep(R, L, "    if (!e) throw new Error('W5-L5 word is not in an earlier bank: ' + n);", "    if (!e) throw new Error('Boss level word is not in an earlier bank: ' + n);")
rep(R, L, "  'w6-l4': W6_LEVEL4,\n};", "  'w6-l4': W6_LEVEL4,\n  'w6-l5': W6_LEVEL5,\n};")
rep(R, L, "  'w6-l4',\n];", "  'w6-l4',\n  'w6-l5',\n];")
rep(R, L, "levelIds: ['w6-l1', 'w6-l2', 'w6-l3', 'w6-l4'],", "levelIds: ['w6-l1', 'w6-l2', 'w6-l3', 'w6-l4', 'w6-l5'],")

rep(R, 'src/components/TitleScreen.tsx', "'w4-l5', 'w5-l5']);", "'w4-l5', 'w5-l5', 'w6-l5']);")
rep(R, 'src/data/buildGround.ts', "// Painted build pads, centre in px", """// S-359: Overlord Spire (W6-L5) stands in on Storm Gantry's map until the World batch, so it shares that ground.
BUILD_GROUND['w6-l5'] = BUILD_GROUND['w6-l4'];

// Painted build pads, centre in px""")
rep(R, 'src/game/sprites.ts', "map_w6_l4_storm_gantry_1797795462228.jpg', // S-331\n",
    "map_w6_l4_storm_gantry_1797795462228.jpg', // S-331\n  'w6-l5': '/src/assets/images/map_w6_l4_storm_gantry_1797795462228.jpg', // S-359: stand-in until the World batch\n")
rep(R, 'src/data/ellSpanish.ts', """  'w6-l04-def-v1-1': [
    'Las criaturas del rift tomaron la grúa. Reagrúpate e inténtalo de nuevo.',
  ],
""", """  'w6-l04-def-v1-1': [
    'Las criaturas del rift tomaron la grúa. Reagrúpate e inténtalo de nuevo.',
  ],
  // S-359 (Claude). New lines for the Spanish teacher review.
  'w6-l05-open-v1-1': [
    'La Torre del Supremo. El robot que manda en la fortaleza del cielo espera detrás de la puerta. Usa todas las formas que conoces de separar una palabra y defiende el faro.',
  ],
  'w6-l05-vic-v1-1': [
    'La fortaleza quedó a oscuras. El puerto aéreo está a salvo.',
  ],
  'w6-l05-def-v1-1': [
    'Las criaturas del rift tomaron el faro. Reagrúpate e inténtalo de nuevo.',
  ],
""")
print('S-359 applied')
