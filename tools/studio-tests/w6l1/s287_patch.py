"""S-287 (Claude, Dec 18, W6-L1 stage 2): syllable tiles and the Skyport Docks words, on a scratch copy of Studio
fe5bebc. Run once on a clean copy:  python3 -I tools/studio-tests/w6l1/s287_patch.py SCRATCH
Then tools/studio-tests/w4l2/mkedits_all.py writes the studio-code edit files from the scratch git repo.
"""
import os, subprocess, sys
ROOT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(REPO, 'tools', 'studio-tests'))
import w6l1_list as WL

def edit(rel, pairs):
    p = os.path.join(ROOT, rel)
    s = open(p, encoding='utf-8').read()
    for old, new in pairs:
        n = s.count(old)
        assert n == 1, (rel, n, old[:120])
        s = s.replace(old, new)
    open(p, 'w', encoding='utf-8').write(s)

real, runes = WL.rows()
words_ts = WL.ts(real, runes)
gloss_ts = WL.gloss()

# ---------------------------------------------------------------- level1.ts
CUTS = '''export const W6_L1_CUTSCENES: Record<CutsceneId, CutsceneScript> = {
  opening: {
    id: 'opening',
    title: 'Skyport Docks',
    subtitle: 'World 6 · Level 1 Opening',
    beats: [
      {
        id: 'w6-l01-open-v1-1',
        image: '/src/assets/images/cutscene_w3_l1_opening_1795720712774.jpg',
        motion: 'zoom',
        durationMs: 8000,
        speaker: 'The Rift Warden',
        voiceText: '',
        captions: [
          'Skyport Docks. Split each long word into parts, read the parts, then read the whole word.',
        ],
        accent: 'cyan',
      },
    ],
  },
  victory: {
    id: 'victory',
    title: 'Skyport Docks Held',
    subtitle: 'World 6 · Level 1 Victory',
    beats: [
      {
        id: 'w6-l01-vic-v1-1',
        image: '/src/assets/images/cutscene_w3_l1_victory_1795720712044.jpg',
        motion: 'lift',
        durationMs: 8000,
        speaker: 'The Rift Warden',
        voiceText: '',
        captions: [
          'The docks are held. The lighthouse still shines.',
        ],
        accent: 'cyan',
      },
    ],
  },
  defeat: {
    id: 'defeat',
    title: 'The Docks Fell',
    subtitle: 'World 6 · Level 1 Defeat',
    beats: [
      {
        id: 'w6-l01-def-v1-1',
        image: '/src/assets/images/cutscene_defeat_breach_1795457392970.jpg',
        motion: 'zoom',
        durationMs: 8000,
        speaker: 'The Rift Warden',
        voiceText: '',
        captions: [
          'Rift creatures took the docks. Regroup and try again.',
        ],
        accent: 'crimson',
      },
    ],
  },
};
'''

LEVEL = '''
// ---------------------------------------------------------------------------
// S-287 (Claude, Dec 18): World 6 · Level 1, Skyport Docks. The first two-syllable words. Locks compound (sun|set)
// and vccv (bas|ket). Tiles are syllables; targetTileIdx names the tile the split mark sits before. Runes are tap only
// (noSpeak). Rows written by tools/studio-tests/w6l1_list.py in the director's repo: do not add, drop or change a row
// without Claude. Until the World sitting it borrows Charger Ridge's map, towers, waves and health (stand-in, like
// S-233). Road traps run at full power here (no trapPower): the ground-hold check passes (Dec 18).
// ---------------------------------------------------------------------------
''' + words_ts + '\n' + CUTS + '''
export const W6_LEVEL1: LevelConfig = {
  ...W5_LEVEL4,
  id: 'w6-l1',
  worldId: 'w6',
  num: 1,
  worldName: 'World 6: Skyport Zero',
  name: 'Skyport Docks',
  headline: 'Hold Skyport Docks',
  description:
    'Four docks float in open sky, joined by rope bridges. Hold the lighthouse while you read words in two parts.',
  wordsSummary: 'two small words in one (sun|set) and two consonants in the middle (bas|ket), plus runes',
  rewardSummary: 'Skyport Docks held',
  nextLevelId: undefined,
  vowels: ['compound', 'vccv'],
  runeRate: 0.15,
  realWords: W6_L1_REAL_WORDS,
  runes: W6_L1_RUNES,
  cutscenes: W6_L1_CUTSCENES,
  trapPower: undefined,
};
'''

edit('src/data/level1.ts', [
    ("export type WorldId = 'training' | 'w1' | 'w2' | 'w3' | 'w4' | 'w5';",
     "export type WorldId = 'training' | 'w1' | 'w2' | 'w3' | 'w4' | 'w5' | 'w6';"),
    ("| 'w5-l3' | 'w5-l4' | (string & {});",
     "| 'w5-l3' | 'w5-l4' | 'w5-l5' | 'w6-l1' | (string & {});"),
    ("""    ruleLine: 'When e, e and r come together, they make one sound: eer, like in deer. ear and eer say the same sound.',
  },
  br: {""",
     """    ruleLine: 'When e, e and r come together, they make one sound: eer, like in deer. ear and eer say the same sound.',
  },
  // S-287 (Claude, Dec 18): the first two-syllable words. Each tile is a syllable; the card shows the split.
  compound: {
    label: 'Compound words',
    shortLabel: 'compound',
    show: 'sun | set',
    word: 'sunset',
    ruleAudioId: 'rule.compound.v1',
    ruleLine: 'Two small words can join to make one big word. Find the two words. Read each one, then put them together: sun, set, sunset.',
  },
  vccv: {
    label: 'Two consonants in the middle',
    shortLabel: 'VC/CV',
    show: 'bas | ket',
    word: 'basket',
    ruleAudioId: 'rule.vccv.v1',
    ruleLine: 'Two consonants in the middle? Split the word between them. Read each part, then put them together: bas, ket, basket. If it does not sound quite right, say it the way you know it.',
  },
  br: {"""),
    ("""  rewardSummary: 'The forge went dark. World 5 complete',
  nextLevelId: undefined,""",
     """  rewardSummary: 'The forge went dark. World 5 complete',
  nextLevelId: 'w6-l1', // S-287"""),
    ("""  runes: W5_L5_RUNES,
  cutscenes: W5_L5_CUTSCENES,
};
""",
     """  runes: W5_L5_RUNES,
  cutscenes: W5_L5_CUTSCENES,
};
""" + LEVEL),
    ("""  'w5-l5': W5_LEVEL5,
};""", """  'w5-l5': W5_LEVEL5,
  'w6-l1': W6_LEVEL1,
};"""),
    ("""  'w5-l5',
];""", """  'w5-l5',
  'w6-l1',
];"""),
    ("""    levelIds: ['w5-l1', 'w5-l2', 'w5-l3', 'w5-l4', 'w5-l5'],
  },
};""", """    levelIds: ['w5-l1', 'w5-l2', 'w5-l3', 'w5-l4', 'w5-l5'],
  },
  // S-287: World 6. More levels join levelIds as they are built.
  w6: {
    id: 'w6',
    num: 6,
    name: 'World 6: Skyport Zero',
    subtitle: 'Words in Two Parts (compound words, VC/CV and more) · Open Sky',
    levelIds: ['w6-l1'],
  },
};"""),
    ("export const WORLD_ORDER: WorldId[] = ['w1', 'w2', 'w3', 'w4', 'w5'];",
     "export const WORLD_ORDER: WorldId[] = ['w1', 'w2', 'w3', 'w4', 'w5', 'w6'];"),
])

# ---------------------------------------------------------------- audio.ts
edit('src/lib/audio.ts', [
    ("""export function tileSoundKey(
  tiles: string[],
  idx: number,
  opts?: {
    pattern?: string;
    vowelSound?: string;
    targetTileIdx?: number;
  }
): string {
  const rawTile = (tiles[idx] || '').toLowerCase();
  const pat = String(opts?.pattern || '');
""",
     """// S-287 (Claude, Dec 18): syllable tiles, from World 6. In a compound or VC/CV word each tile is a syllable. Its key
// is syl:<tile> (a VC/CV or rune syllable: always its own clip, read the way it is spelled, so ton is never the word
// ton) or part:<tile> (a compound part, a real word: its syl: clip if one is recorded, else the word's own clip).
export const SYLLABLE_PATTERNS = ['compound', 'vccv'];

export function isSyllablePattern(pattern?: string): boolean {
  return SYLLABLE_PATTERNS.includes(String(pattern || ''));
}

export function isSyllableSoundKey(key?: string): boolean {
  return /^(syl|part):/.test(String(key || ''));
}

export function tileSoundKey(
  tiles: string[],
  idx: number,
  opts?: {
    pattern?: string;
    vowelSound?: string;
    targetTileIdx?: number;
  }
): string {
  const rawTile = (tiles[idx] || '').toLowerCase();
  const pat = String(opts?.pattern || '');

  // S-287: a syllable tile plays the whole syllable.
  if (isSyllablePattern(pat)) {
    return `${pat === 'compound' ? 'part' : 'syl'}:${rawTile}`;
  }
"""),
    # speakWordSlow loop
    ("""        onTileIdx?.(i);
        const key = tileSoundKey(parts, i, { pattern, vowelSound, targetTileIdx });
        const rel = this.wordManifest.en[`snd:${key}`];
        if (rel) {
          await this.playManifestEntry(this.wordManifest, '/assets/audio/words', rel, myToken);
        } else {""",
     """        onTileIdx?.(i);
        const key = tileSoundKey(parts, i, { pattern, vowelSound, targetTileIdx });
        const rel = this.wordManifest.en[`snd:${key}`];
        if (isSyllableSoundKey(key)) {
          // S-287: syllable by syllable, with a longer gap ("sun" ... "set" ... "sunset").
          await this.playSyllable(key, myToken);
        } else if (rel) {
          await this.playManifestEntry(this.wordManifest, '/assets/audio/words', rel, myToken);
        } else {"""),
    ("""        if (myToken !== this.seqToken) return;
        if (i < lastSpokenIdx) {
          await new Promise((r) => setTimeout(r, 175));
        }""",
     """        if (myToken !== this.seqToken) return;
        if (i < lastSpokenIdx) {
          await new Promise((r) => setTimeout(r, isSyllablePattern(pattern) ? 320 : 175));
        }"""),
    # speakPhoneme
    ("""      const myToken = this.seqToken;
      const rawKey = letter.toLowerCase();
      // S-186: the oo, ew and ue Voice Check buttons play the moon sound.""",
     """      const myToken = this.seqToken;
      const rawKey = letter.toLowerCase();
      // S-287: a syllable tile.
      if (isSyllableSoundKey(rawKey)) {
        await this.playSyllable(rawKey, myToken);
        return;
      }
      // S-186: the oo, ew and ue Voice Check buttons play the moon sound."""),
    # speakSequence
    ("""      if (step.snd) {
        const rawKey = step.snd.toLowerCase();
        const key =
          rawKey === 'll' ? 'l' : rawKey === 'ss' ? 's' : rawKey === 'ff' ? 'f' : rawKey === 'zz' ? 'z' : rawKey;
        const rel = this.wordManifest.en[`snd:${key}`];
        if (rel) {""",
     """      if (step.snd) {
        const rawKey = step.snd.toLowerCase();
        const key =
          rawKey === 'll' ? 'l' : rawKey === 'ss' ? 's' : rawKey === 'ff' ? 'f' : rawKey === 'zz' ? 'z' : rawKey;
        const rel = this.wordManifest.en[`snd:${key}`];
        if (isSyllableSoundKey(key)) {
          await this.playSyllable(key, myToken); // S-287
        } else if (rel) {"""),
    # helper methods, before speakPhoneme
    ("""  async speakPhoneme(letter: string): Promise<void> {""",
     """  // S-287: the clip for a syllable key. syl:<x> plays only its own clip; part:<x> (a compound part) plays syl:<x> if
  // recorded, else the word clip <x>. Undefined when there is no clip (the computer voice then says the part).
  private syllableClip(key: string): ManifestEntry | undefined {
    const k = String(key || '').toLowerCase();
    const m = /^(syl|part):(.+)$/.exec(k);
    if (!m) return undefined;
    const map = this.wordManifest.en || {};
    return map[`syl:${m[2]}`] || (m[1] === 'part' ? map[m[2]] : undefined);
  }

  // S-287: true when a syllable key has a recorded clip (the S-288 check uses it).
  hasSyllableClip(key: string): boolean {
    return Boolean(this.syllableClip(key));
  }

  private async playSyllable(key: string, myToken: number): Promise<void> {
    const rel = this.syllableClip(key);
    if (rel) {
      await this.playManifestEntry(this.wordManifest, '/assets/audio/words', rel, myToken);
      return;
    }
    const text = String(key).replace(/^(syl|part):/, '');
    await this.playNeuralOrFallback(
      `syl-${text.replace(/[^a-z0-9_-]/g, '-')}`,
      text,
      'Reading teacher saying one short part of a longer word, exactly as it is spelled, clearly, with no extra words.',
      myToken
    );
  }

  async speakPhoneme(letter: string): Promise<void> {"""),
])

# ---------------------------------------------------------------- speech.ts
edit('src/lib/speech.ts', [
    ("""export function inferWordPatterns(target: string, explicitPattern?: string): string[] {
  const keys = new Set<string>();
  const explicit = normalizePatternKey(explicitPattern);
  if (explicit) keys.add(explicit);""",
     """export function inferWordPatterns(target: string, explicitPattern?: string): string[] {
  const keys = new Set<string>();
  const explicit = normalizePatternKey(explicitPattern);
  if (explicit) keys.add(explicit);
  // S-287: a two-syllable word (compound, VC/CV) is checked as a whole word; no single-sound key applies.
  if (TWO_SYLLABLE_KEYS.includes(explicit)) return Array.from(keys);"""),
    ("""function ipaToPlainSound(ipa?: string | null): string | undefined {""",
     """// S-287 (Claude, Dec 18): two-syllable words (World 6). The whole word is checked: the relaxed second vowel and
// natural stress are accepted (button said "butn", common said "comun"), so no syllable's vowel is judged on its own.
// Both parts must be there: reading only the first part ("bas" for basket) is a miss. The phonemes are split between
// the first two vowels (half the consonants between them go to each part); each part's consonants must average at
// least the consonant floor, and the word score must pass.
export const TWO_SYLLABLE_KEYS = ['compound', 'vccv'];

export function scoreTwoSyllableWord(
  w: { accuracy?: number },
  ph: Array<{ p: string; score: number }>,
  wordMin: number,
  consAvgMin: number,
  graceActive: boolean,
  usedProfile: boolean
): { outcome: 'match' | 'miss'; note: string; diagnostic: SpeechDiagnostic } {
  const acc = Math.round(w.accuracy || 0);
  const vi = ph.map((q, i) => (VOWELS.includes(q.p) ? i : -1)).filter((i) => i >= 0);
  const tag = usedProfile ? ' [adapted]' : graceActive ? ' [grace]' : '';
  const avg = (xs: Array<{ score: number }>) => (xs.length ? xs.reduce((a, q) => a + (q.score || 0), 0) / xs.length : 100);
  let part1 = 100;
  let part2 = 100;
  if (vi.length >= 2) {
    const between = vi[1] - vi[0] - 1;
    const split = vi[0] + 1 + Math.floor(between / 2);
    const cons = (xs: Array<{ p: string; score: number }>) => xs.filter((q) => !VOWELS.includes(q.p));
    const c1 = cons(ph.slice(0, split));
    const c2 = cons(ph.slice(split));
    part1 = Math.round(c1.length ? avg(c1) : avg(ph.slice(0, split)));
    part2 = Math.round(c2.length ? avg(c2) : avg(ph.slice(split)));
  }
  const pass = acc >= wordMin && part1 >= consAvgMin && part2 >= consAvgMin;
  const firstOnly = !pass && part1 >= consAvgMin && part2 < consAvgMin;
  return {
    outcome: pass ? 'match' : 'miss',
    note: `two parts ${part1}/${part2} word ${acc}${firstOnly ? ' (second part missing)' : ''}${tag}`,
    diagnostic: {
      kind: pass ? 'pass' : 'unclear',
      score: acc,
      usedGrace: graceActive,
      usedProfile,
      observed: { wordScore: acc },
    },
  };
}

function ipaToPlainSound(ipa?: string | null): string | undefined {"""),
    ("""  const vi = ph.findIndex((p) => VOWELS.includes(p.p));
  if (vi < 0) {""",
     """  // S-287: compound and VC/CV words are checked as whole words in two parts.
  if (TWO_SYLLABLE_KEYS.includes(explicitKey)) {
    return scoreTwoSyllableWord(w, ph, wordMin, consAvgMin, graceActive, Boolean(activeProfile));
  }

  const vi = ph.findIndex((p) => VOWELS.includes(p.p));
  if (vi < 0) {"""),
])

# ---------------------------------------------------------------- SoundRuleModal.tsx
edit('src/components/SoundRuleModal.tsx', [
    ("import { isSilentETile, sound, tileSoundKey } from '../lib/audio';",
     "import { isSilentETile, isSyllablePattern, sound, tileSoundKey } from '../lib/audio';"),
    ("""    pattern === 'ear' ||
    pattern === 'eer';
  const rule = getPatternRule(useOwnPattern ? pattern : vowelSound || pattern);""",
     """    pattern === 'ear' ||
    pattern === 'eer' ||
    isSyllablePattern(pattern);
  // S-287: syllable cards (compound, VC/CV) show the split, not one sound and a key word.
  const syllableCard = isSyllablePattern(pattern);
  const rule = getPatternRule(useOwnPattern ? pattern : vowelSound || pattern);"""),
    ("""        steps.push({ pause: 700 });
      }
      steps.push({ snd: rowSound, on: () => setLitTarget('vowel') });
      steps.push({ pause: 350 });
      steps.push({ id: 'rule.asIn', text: 'as in' });
      steps.push({ pause: 200 });
      steps.push({ word: rowWord, on: () => setLitTarget('keyword') });
      steps.push({ pause: 550 });
    }""",
     """        steps.push({ pause: 700 });
      }
      if (!syllableCard) {
        steps.push({ snd: rowSound, on: () => setLitTarget('vowel') });
        steps.push({ pause: 350 });
        steps.push({ id: 'rule.asIn', text: 'as in' });
        steps.push({ pause: 200 });
        steps.push({ word: rowWord, on: () => setLitTarget('keyword') });
        steps.push({ pause: 550 });
      }
    }"""),
    ("""      steps.push({ snd: sndKey, on: () => setLitTarget(idx) });
      steps.push({ pause: 130 });""",
     """      steps.push({ snd: sndKey, on: () => setLitTarget(idx) });
      steps.push({ pause: syllableCard ? 320 : 130 });"""),
    ("""            <div
              className={`flex flex-wrap items-center justify-center gap-3 rounded-xl border px-3.5 py-2 transition-colors ${
                litTarget === 'vowel'""",
     """            {!syllableCard && (
            <div
              className={`flex flex-wrap items-center justify-center gap-3 rounded-xl border px-3.5 py-2 transition-colors ${
                litTarget === 'vowel'"""),
    ("""                </span>
              </button>
            </div>
          </div>
        )}

        {spanishTip && (""",
     """                </span>
              </button>
            </div>
            )}
          </div>
        )}

        {spanishTip && ("""),
    ("""            {soundTiles.map((tile, idx) => {
              const isSilentEPat = /^[aeiou]_e$/.test(String(pattern));
              const isTarget = idx === highlightIdx;
              const isSilentE = isSilentETile(soundTiles, idx, String(pattern));
              const silentEVowelLitIdx = isSilentEPat ? highlightIdx : soundTiles.length - 3;
              const isLit = litTarget === idx || litTarget === 'whole' || (isSilentE && litTarget === silentEVowelLitIdx);
              return (
                <button
                  key={idx}""",
     """            {soundTiles.map((tile, idx) => {
              const isSilentEPat = /^[aeiou]_e$/.test(String(pattern));
              const isTarget = !syllableCard && idx === highlightIdx;
              const isSilentE = isSilentETile(soundTiles, idx, String(pattern));
              const silentEVowelLitIdx = isSilentEPat ? highlightIdx : soundTiles.length - 3;
              const isLit = litTarget === idx || litTarget === 'whole' || (isSilentE && litTarget === silentEVowelLitIdx);
              return (
                <React.Fragment key={idx}>
                {syllableCard && idx === highlightIdx && (
                  <span
                    aria-hidden="true"
                    data-split-mark="true"
                    className="h-14 sm:h-16 w-1 rounded-full bg-amber-400 shadow-[0_0_10px_rgba(251,191,36,0.7)]"
                  />
                )}
                <button"""),
    ("""                  title={isSilentE ? 'Silent e makes the vowel say its long name' : 'Tap to hear this sound'}
                  className={`flex h-14 min-w-14 sm:h-16 sm:min-w-16 px-2.5""",
     """                  title={
                    syllableCard
                      ? 'Tap to hear this part'
                      : isSilentE
                      ? 'Silent e makes the vowel say its long name'
                      : 'Tap to hear this sound'
                  }
                  className={`flex h-14 min-w-14 sm:h-16 sm:min-w-16 px-2.5"""),
    ("""                >
                  {tile}
                </button>
              );
            })}
          </div>

          <span className="hidden sm:inline text-slate-500 text-lg font-bold" aria-hidden="true">""",
     """                >
                  {tile}
                </button>
                </React.Fragment>
              );
            })}
          </div>

          <span className="hidden sm:inline text-slate-500 text-lg font-bold" aria-hidden="true">"""),
    ("""          Tap any letter or word to hear it again.""",
     """          {syllableCard ? 'Tap any part or the word to hear it again.' : 'Tap any letter or word to hear it again.'}"""),
])

# ---------------------------------------------------------------- RuneForgePanel.tsx
edit('src/components/RuneForgePanel.tsx', [
    ("import { isSilentETile, sound, tileSoundKey } from '../lib/audio';",
     "import { isSilentETile, isSyllablePattern, sound, tileSoundKey } from '../lib/audio';"),
    ("""function hintSoundPhrase(entry: WordEntry, pat: string): string {
""",
     """function hintSoundPhrase(entry: WordEntry, pat: string): string {
  if (isSyllablePattern(pat)) return 'split between the parts'; // S-287
"""),
    ("""                const tileArr = cur.tiles || cur.w.split('');
                const curPat = String(getWordPattern(cur, level.vowels[0]));
                return tileArr.map((tile, idx) => {
                  const isTarget = idx === (cur.targetTileIdx ?? 1);
                  const isSilentE = isSilentETile(tileArr, idx, curPat);
                  const isBlendingNow = blendTileIdx === idx;
                  return (
                    <button
                      key={idx}""",
     """                const tileArr = cur.tiles || cur.w.split('');
                const curPat = String(getWordPattern(cur, level.vowels[0]));
                // S-287: syllable tiles. No tile is the target; the split mark sits before tile targetTileIdx.
                const syllableTiles = isSyllablePattern(curPat);
                return tileArr.map((tile, idx) => {
                  const isTarget = !syllableTiles && idx === (cur.targetTileIdx ?? 1);
                  const isSilentE = isSilentETile(tileArr, idx, curPat);
                  const isBlendingNow = blendTileIdx === idx;
                  return (
                    <React.Fragment key={idx}>
                    {syllableTiles && idx === (cur.targetTileIdx ?? 1) && (
                      <span
                        aria-hidden="true"
                        data-split-mark="true"
                        className="h-12 w-1 rounded-full bg-amber-400 shadow-[0_0_10px_rgba(251,191,36,0.7)]"
                      />
                    )}
                    <button"""),
    ("""                      title={
                        isSilentE
                          ? 'Silent e makes the vowel say its long name'
                          : 'Tap to hear this sound'
                      }""",
     """                      title={
                        syllableTiles
                          ? 'Tap to hear this part'
                          : isSilentE
                          ? 'Silent e makes the vowel say its long name'
                          : 'Tap to hear this sound'
                      }"""),
    ("""                    >
                      {tile}
                    </button>
                  );
                });
              })()}""",
     """                    >
                      {tile}
                    </button>
                    </React.Fragment>
                  );
                });
              })()}"""),
])

# ---------------------------------------------------------------- BattleHUD.tsx
edit('src/components/BattleHUD.tsx', [
    ("""  eer: LOCK_STYLE_PALETTE[3],
};""", """  eer: LOCK_STYLE_PALETTE[3],
  compound: LOCK_STYLE_PALETTE[1], // S-287
  vccv: LOCK_STYLE_PALETTE[3], // S-287
};"""),
])

# ---------------------------------------------------------------- TitleScreen.tsx (six world tabs)
edit('src/components/TitleScreen.tsx', [
    ("""                <div className="inline-flex items-center gap-1 rounded-lg border border-slate-700/80 bg-slate-950/75 p-0.5">
                  {WORLD_ORDER.map((wid) => {""",
     """                <div className="inline-flex flex-wrap items-center gap-1 rounded-lg border border-slate-700/80 bg-slate-950/75 p-0.5">
                  {WORLD_ORDER.map((wid) => {"""),
    ("""                              : wid === 'w5'
                              ? 'bg-orange-400 text-slate-950'
                              : 'bg-cyan-400 text-slate-950'""",
     """                              : wid === 'w5'
                              ? 'bg-orange-400 text-slate-950'
                              : wid === 'w6'
                              ? 'bg-violet-300 text-slate-950'
                              : 'bg-cyan-400 text-slate-950'"""),
])

# ---------------------------------------------------------------- sprites.ts and buildGround.ts (stand-ins)
edit('src/game/sprites.ts', [
    ("""  'w5-l5': '/src/assets/images/map_w5_l5_titan_forge_1797526636604.jpg', // S-280: Titan Forge's own painting
};""",
     """  'w5-l5': '/src/assets/images/map_w5_l5_titan_forge_1797526636604.jpg', // S-280: Titan Forge's own painting
  'w6-l1': '', // S-287: set just below this list
};

// S-287: stand-in until the World sitting wires the Skyport Docks painting: the level shows Charger Ridge's map.
MAP_URLS['w6-l1'] = MAP_URLS['w5-l4'];"""),
])
edit('src/data/buildGround.ts', [
    ("""// Painted build pads, centre in px on the 1600 x 900 map (W2-L5's twelve rune pads).""",
     """// S-287: Skyport Docks (W6-L1) uses Charger Ridge's map until its own painting is wired in; it shares its ground.
BUILD_GROUND['w6-l1'] = BUILD_GROUND['w5-l4'];

// Painted build pads, centre in px on the 1600 x 900 map (W2-L5's twelve rune pads)."""),
])

# ---------------------------------------------------------------- ellSpanish.ts
edit('src/data/ellSpanish.ts', [
    ("""  eer: {
    labelEs: '"eer"',
    tipEs: '"eer" suena como "ir" en "deer". Sonríe un poco.',
    bridgeEs: '"ear" y "eer" suenan igual. Cuidado: "cheer" es vitorear y "chair" es silla.',
  },
""",
     """  eer: {
    labelEs: '"eer"',
    tipEs: '"eer" suena como "ir" en "deer". Sonríe un poco.',
    bridgeEs: '"ear" y "eer" suenan igual. Cuidado: "cheer" es vitorear y "chair" es silla.',
  },
  // S-287 (Claude, Dec 18): compound words and VC/CV. New lines for the Spanish teacher review.
  compound: {
    labelEs: 'Palabras compuestas',
    tipEs: 'Dos palabras pequeñas se juntan para formar una palabra grande: "sun" y "set" forman "sunset". Lee cada parte y luego júntalas.',
    bridgeEs: 'En español también pasa: "para" y "aguas" forman "paraguas".',
  },
  vccv: {
    labelEs: 'Dos consonantes en el medio',
    tipEs: 'Si hay dos consonantes en el medio, separa la palabra entre ellas: "bas" y "ket". Lee cada parte y luego di la palabra entera: "basket".',
    bridgeEs: 'En español muchas sílabas terminan en vocal (ca-sa). En inglés muchas terminan en consonante: "bas", "ket". No agregues una vocal al final de "bas".',
  },
"""),
    ("""  // S-266: World 5 Level 4, Charger Ridge (Claude, Dec 17).""",
     """  // S-287: World 6 Level 1, Skyport Docks (Claude, Dec 18).
""" + gloss_ts + """
  // S-266: World 5 Level 4, Charger Ridge (Claude, Dec 17)."""),
    ("""  'w5-l04-def-v1-1': [""",
     """  'w6-l01-open-v1-1': [
    'Los Muelles del Cielo. Separa cada palabra larga en partes, lee las partes y luego lee la palabra entera.',
  ],
  'w6-l01-vic-v1-1': [
    'Los muelles resisten. El faro sigue brillando.',
  ],
  'w6-l01-def-v1-1': [
    'Las criaturas del rift tomaron los muelles. Reagrúpate e inténtalo de nuevo.',
  ],
  'w5-l04-def-v1-1': ["""),
])
print('S-287 applied to', ROOT)
