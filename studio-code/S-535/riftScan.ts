// S-219 (Claude, Dec 13, 2026): the Rift Scan, logic and data. The design is Claude's reading-instruction call
// (docs/RIFT-SCAN.md in the director's repo). The screen (S-220) only calls these functions; it never scores.
// The scan record is built and queued by finishScan() in src/lib/teacherReport.ts (S-217).
//
// S-535 (Claude, Dec 29, 2026; Mr. Scott's decisions of Dec 22 and Dec 29). Two parts:
//   1. Word check: 16 groups of 4 words, World 1 to World 8. Every word is a real word the game uses nowhere else, so a
//      right answer shows the rule and not practice. No made-up words. First try only. Stops after two groups in a row
//      with 1 or 0 right.
//   2. Cold reads: three matched stories decodable through World 3, then a fourth, longer story decodable through World 8.
//      Each has a detail and an inference question. Read aloud with the Rift Seal reader when the mic works, or read
//      silently (tap path). If story 1 read aloud has fewer than 10 words right, the later stories are skipped. Story 4 is
//      also skipped when the word check stopped before the vowel teams (groups 1 to 8).
// No timer on screen. No score shown to the student. A device with no student code never runs a scan on its own.
//
// The first scan (the baseline, S-261) comes in four short parts, one after each of World 1 Levels 1 to 4. Each part is
// four word groups and one story with its two questions. The stop rules carry across parts. A part that is closed before
// it ends starts over next time; finished parts are kept. One scan record is sent when the last part ends. Each finished
// part pays SCAN_PART_COGS cogs, never more for being right. The only other scan is the end scan, the same test in one
// sitting, after the final boss (or when a teacher starts one). No re-scans after other boss levels (S-264).
//
// Never use a scan word anywhere else in the game: no word list, tap choice, order, card or passage.
// Do not change words, passages, questions or rules without Claude.
import type { LevelId, WordEntry } from '../data/level1';
import { loadShop, saveShop } from './shop';
import {
  CheckerId,
  MissedWord,
  ScanGroupResult,
  ScanPassageResult,
  ScanPiece,
  ScanRecord,
  SCAN_LONG_STORY,
  finishScan,
  getStudentCode,
  loadReportStore,
} from './teacherReport';

// ---------- words the student sees ----------

/** Exact screen text (S-220). Spanish lines show under the English when Spanish captions are on. */
export const SCAN_TEXT = {
  title: 'Calibrating your rift gear',
  intro: 'Before your first mission, your gear needs a reading check. Read each word and each short story. There is no timer.',
  introAgain: 'Time to calibrate your gear again. Same words, same stories. There is no timer.',
  introEs: 'Antes de tu primera misión, tu equipo necesita una prueba de lectura. Lee cada palabra y cada cuento corto. No hay reloj.',
  introAgainEs: 'Es hora de calibrar tu equipo otra vez. Las mismas palabras, los mismos cuentos. No hay reloj.',
  start: 'Start',
  wordsHeading: 'Word check',
  wordsLineSay: 'Read the word out loud.',
  wordsLineTap: 'Read the word. Tap the one you read.',
  next: 'Next',
  storyHeading: 'Story',
  storyLineSay: 'Read the story out loud, one line at a time. Press Next after each line.',
  storyLineTap: 'Read the story to yourself. Press Done when you finish.',
  done: 'Done',
  questionHeading: 'Question',
  doneTitle: 'Gear calibrated',
  doneLine: 'Thanks, runner. Your gear is ready.',
  doneLineEs: 'Gracias. Tu equipo está listo.',
  /** Shown after every answer, right or wrong (no right or wrong feedback during a scan). */
  gotIt: 'Got it.',
  /** The mic heard nothing usable (listenOutcome 'again'). No try is counted. */
  again: 'I did not catch that. Say the word again.',
  /** The Rift Seal reader failed during a story: that story goes to the read-to-yourself path. */
  micFailed: 'The mic stopped working. Read the story to yourself, then press Done.',
  /** S-261, S-535: the intro of each baseline part (index 0 to 3), in place of intro. It says what the student earns. */
  partIntro: [
    'Gear check, part 1 of 4. A few words and one short story. There is no timer. One part comes after each of your first 4 levels, and each part you finish earns 10 cogs. Cogs buy skins for your towers.',
    'Gear check, part 2 of 4. A few words and one short story. There is no timer. Finish it to earn 10 cogs for skins.',
    'Gear check, part 3 of 4. A few words and one short story. There is no timer. Finish it to earn 10 cogs for skins.',
    'Gear check, part 4 of 4. A few words and one longer story. There is no timer. Finish it to earn 10 cogs for skins.',
  ],
  partIntroEs: [
    'Prueba del equipo, parte 1 de 4. Unas palabras y un cuento corto. No hay reloj. Hay una parte después de cada uno de tus primeros 4 niveles, y cada parte que terminas te da 10 engranajes. Con los engranajes compras diseños para tus torres.',
    'Prueba del equipo, parte 2 de 4. Unas palabras y un cuento corto. No hay reloj. Termínala para ganar 10 engranajes para diseños.',
    'Prueba del equipo, parte 3 de 4. Unas palabras y un cuento corto. No hay reloj. Termínala para ganar 10 engranajes para diseños.',
    'Prueba del equipo, parte 4 de 4. Unas palabras y un cuento más largo. No hay reloj. Termínala para ganar 10 engranajes para diseños.',
  ],
  /** S-261: the done title of every part but the last. The last part shows doneTitle and doneLine. */
  partDoneTitle: ['Part 1 of 4 done', 'Part 2 of 4 done', 'Part 3 of 4 done'],
  partDoneLine: 'Nice work, runner. The next part comes after your next level.',
  partDoneLineEs: 'Buen trabajo. La próxima parte viene después de tu próximo nivel.',
  /** S-261: under the done line of every baseline part, the last one too. */
  cogsLine: 'You earned 10 cogs for finishing.',
  cogsLineEs: 'Ganaste 10 engranajes por terminar.',
} as const;

// ---------- part 1: the word check ----------

/** One word: [the word, its two tap choices, the pattern the mic checks, the vowel sound when the pattern has more than one]. */
type ScanRow = [word: string, near: string, far: string, pattern: string, vowelSound?: string];

/**
 * S-535: 64 real words, 4 in each group, in skill order. Each uses only patterns its group's world has taught. The tap
 * choices are heard, never shown, and differ from the word in the pattern the group tests.
 */
const GROUP_WORDS: Array<{ id: string; words: ScanRow[] }> = [
  {
    id: 'short-a-i',
    words: [
      ['nab', 'nib', 'nub', 'a'],
      ['nix', 'nax', 'nox', 'i'],
      ['lax', 'locks', 'looks', 'a'],
      ['biz', 'buzz', 'bows', 'i'],
    ],
  },
  {
    id: 'short-o-u-e',
    words: [
      ['jog', 'jug', 'jag', 'o'],
      ['med', 'mad', 'mud', 'e'],
      ['dub', 'dab', 'dob', 'u'],
      ['hex', 'hax', 'hox', 'e'],
    ],
  },
  {
    id: 'digraphs',
    words: [
      ['posh', 'pot', 'pog', 'sh'],
      ['chock', 'shock', 'chop', 'ch'],
      ['goth', 'got', 'gol', 'th'],
      ['wick', 'wig', 'wish', 'ck'],
    ],
  },
  {
    id: 'blends',
    words: [
      ['blimp', 'blip', 'limp', 'bl'],
      ['jest', 'jet', 'just', 'st'],
      ['pond', 'pod', 'pot', 'nd'],
      ['grim', 'rim', 'grip', 'gr'],
    ],
  },
  {
    id: 'ng-nk-tch-floss',
    words: [
      ['ping', 'pin', 'pig', 'ng'],
      ['yank', 'yak', 'yam', 'nk'],
      ['hutch', 'hut', 'hatch', 'tch'],
      ['buff', 'bug', 'buzz', 'floss'],
    ],
  },
  {
    id: 'silent-e-a-i',
    words: [
      ['rake', 'rack', 'rock', 'a_e'],
      ['spite', 'spit', 'spot', 'i_e'],
      ['haze', 'has', 'his', 'a_e'],
      ['gripe', 'grip', 'grape', 'i_e'],
    ],
  },
  {
    id: 'silent-e-o-u',
    words: [
      ['cope', 'cop', 'cape', 'o_e'],
      ['jute', 'jut', 'jot', 'u_e', 'u_e_oo'],
      ['hone', 'hon', 'hen', 'o_e'],
      ['muse', 'muzz', 'maze', 'u_e'],
    ],
  },
  {
    id: 'soft-c-g-3-blends',
    words: [
      ['spice', 'spike', 'spit', 'soft_c'],
      ['shrub', 'grub', 'shrug', 'blend3'],
      ['sludge', 'slug', 'slush', 'soft_g'],
      ['strobe', 'robe', 'stove', 'blend3'],
    ],
  },
  {
    id: 'ee-ea-ai-ay',
    words: [
      ['greed', 'grid', 'grade', 'ee', 'e_e'],
      ['bait', 'bat', 'boat', 'ai', 'a_e'],
      ['heap', 'hip', 'hope', 'ea', 'e_e'],
      ['bray', 'bree', 'bry', 'ay', 'a_e'],
    ],
  },
  {
    id: 'igh-oa-ow-ou',
    words: [
      ['blight', 'blit', 'blot', 'igh', 'i_e'],
      ['croak', 'crack', 'crook', 'oa', 'o_e'],
      ['scowl', 'scole', 'scale', 'ow', 'ow_cow'],
      ['trout', 'trot', 'treat', 'ou', 'ou'],
    ],
  },
  {
    id: 'oi-oy-aw-au',
    words: [
      ['toil', 'toal', 'tell', 'oi', 'oi'],
      ['fawn', 'fan', 'fine', 'aw', 'aw'],
      ['droid', 'drode', 'dread', 'oi', 'oi'],
      ['jaunt', 'joint', 'jaint', 'au', 'aw'],
    ],
  },
  {
    id: 'oo-ew-ue',
    words: [
      ['snoop', 'snop', 'snap', 'oo', 'u_e_oo'],
      ['shrewd', 'shrud', 'shred', 'ew', 'u_e_oo'],
      ['nook', 'knock', 'knack', 'oo', 'oo_book'],
      ['rue', 'row', 'ray', 'ue', 'u_e_oo'],
    ],
  },
  {
    id: 'r-vowels',
    words: [
      ['snarl', 'snorl', 'snal', 'ar', 'ar'],
      ['sworn', 'swan', 'swore', 'or', 'or'],
      ['lurch', 'latch', 'lunch', 'ur', 'er'],
      ['blare', 'blar', 'blur', 'are', 'air'],
    ],
  },
  {
    id: 'syllables',
    words: [
      ['velvet', 'valvet', 'velket', 'vccv'],
      ['raven', 'ravven', 'ranen', 'open'],
      ['pebble', 'pubble', 'peddle', 'cle'],
      ['carnival', 'cornival', 'carsival', 'multi3'],
    ],
  },
  {
    id: 'endings-prefixes',
    words: [
      ['scrubbed', 'scrub', 'scrubbing', 'ed'],
      ['spotless', 'spotted', 'spot', 'ful_less'],
      ['unload', 'load', 'reload', 'un'],
      ['donation', 'donate', 'station', 'tion_sion'],
    ],
  },
  {
    id: 'greek-latin-parts',
    words: [
      ['conform', 'confirm', 'inform', 'con_com'],
      ['microfiber', 'fiber', 'microfilm', 'photo_micro'],
      ['transpose', 'compose', 'transport', 'inter_trans'],
      ['geomagnetic', 'magnetic', 'geothermal', 'bio_geo'],
    ],
  },
];

export interface ScanWord {
  group: string;
  /** The word in the game's own form (tap choices, mic rules), so the same screen and speech code read it. */
  entry: WordEntry;
  /** Pattern key, as the Forge names it (a short vowel word: its vowel). */
  pattern: string;
}

/** The 64 words in order, group by group. */
export const SCAN_WORDS: ScanWord[] = GROUP_WORDS.flatMap((g) =>
  g.words.map(([w, near, far, pattern, vowelSound]) => ({
    group: g.id,
    entry: { w, kind: 'real' as const, options: [near, far] as [string, string], pattern, ...(vowelSound ? { vowelSound } : {}) },
    pattern,
  }))
);

export const SCAN_GROUP_IDS: string[] = GROUP_WORDS.map((g) => g.id);
export const WORDS_PER_GROUP = 4;
/** A group with this many right or fewer is weak. Two weak groups in a row stop the word check. */
export const WEAK_GROUP_MAX = 1;

/** The three choices for the tap path, shuffled: the word and its two tap choices from the word list. */
export function wordChoices(w: ScanWord, rand: () => number = Math.random): string[] {
  return shuffle([w.entry.w, w.entry.options[0], w.entry.options[1]], rand);
}

// ---------- part 2: the cold reads ----------

export interface ScanQuestion {
  type: 'detail' | 'inference';
  q: string;
  /** The right answer first; the screen shows them shuffled (questionChoices). */
  choices: [string, string, string];
}

export interface ScanPassage {
  id: string;
  /** One entry per sentence, read aloud one at a time with the Rift Seal reader. */
  sentences: string[];
  questions: [ScanQuestion, ScanQuestion];
}

export const SCAN_PASSAGES: ScanPassage[] = [
  {
    id: 'scan-dock',
    sentences: [
      'The fog was thick on the dock.',
      'Kit held up a lamp and spun to the left.',
      'A black ship slid past the rock with no lamp lit.',
      'She sent a quick note to the base: a ship came in, and it has no lamp.',
      'Then she ran to the gate.',
    ],
    questions: [
      { type: 'detail', q: 'What did Kit hold up?', choices: ['a lamp', 'a stone', 'a rope'] },
      { type: 'inference', q: 'What did Kit think of the ship?', choices: ['It was not safe.', 'It was a gift.', 'It was a raft.'] },
    ],
  },
  {
    id: 'scan-mine',
    sentences: [
      'Max and Dan dug at the end of the mine.',
      'The rock was hot, and dust hung like smoke.',
      'Then the lamp went dim.',
      'Dan felt the rock shake.',
      'Max got Dan by the hand, and they ran up the shaft to the top.',
      'The mine fell in, but they were safe.',
    ],
    questions: [
      { type: 'detail', q: 'What did the dust hang like?', choices: ['smoke', 'ice', 'a flag'] },
      { type: 'inference', q: 'What made Max and Dan run?', choices: ['The mine was not safe.', 'The lamp was hot.', 'They had a game.'] },
    ],
  },
  {
    id: 'scan-ledge',
    sentences: [
      'Zed had to get the drone back.',
      'It sat on a ledge at the top of the cliff.',
      'He held the rope and went up, step by step.',
      'The rock was slick with mist.',
      'At the ledge, he set the drone in the pack, then slid back to the base.',
    ],
    questions: [
      { type: 'detail', q: 'Where did the drone sit?', choices: ['on a ledge', 'in a pit', 'on a ship'] },
      { type: 'inference', q: 'What made Zed go up step by step?', choices: ['The rock was slick.', 'He had a nap.', 'The drone was hot.'] },
    ],
  },
  // S-535: story 4, about 6th grade. It keeps its own words a minute and never counts in the middle score of the three above.
  {
    id: SCAN_LONG_STORY,
    sentences: [
      'Kit, the one biologist on the submarine, had tracked the same faint pulse for three days.',
      'Her microphone picked it up from the bottom of the trench, where no ship had visited in ten years.',
      'The pulse began at ten each morning and stopped at exactly ten each night, and no whale is that exact.',
      'Kit printed a graph of the pattern and took it to the captain, who inspected it in silence.',
      'Then he switched off the lights, stopped the submarine, and instructed the crew to speak in whispers.',
    ],
    questions: [
      { type: 'detail', q: 'When did the pulse stop?', choices: ['at ten each night', 'at ten each morning', 'at midnight'] },
      {
        type: 'inference',
        q: 'What did the captain think made the pulse?',
        choices: ['a crew that could detect them', 'a whale in the trench', 'a broken microphone'],
      },
    ],
  },
];

/** If passage 1 read aloud has fewer words right than this, the later passages are skipped. */
export const PASSAGE_STOP_BELOW = 10;

/** S-535: a word check that stopped in one of the first 8 groups (before the vowel teams) skips the long story, at both scans. */
const LONG_STORY_NEEDS_GROUPS = 8;

/** How many stories this student may be given: all of them, or all but the long one. */
function storyLimit(stoppedAfter: string): number {
  const at = SCAN_GROUP_IDS.indexOf(stoppedAfter);
  const early = at >= 0 && at < LONG_STORY_NEEDS_GROUPS;
  const long = SCAN_PASSAGES.findIndex((p) => p.id === SCAN_LONG_STORY);
  return early ? long : SCAN_PASSAGES.length;
}

/** Every word a student can tap to hear in the scan (lower case, each once). Each needs a word clip. */
export function scanClipWords(): string[] {
  const out = new Set<string>();
  const add = (s: string) => (s.toLowerCase().match(/[a-z]+/g) || []).forEach((w) => out.add(w));
  for (const w of SCAN_WORDS) [w.entry.w, ...w.entry.options].forEach(add);
  for (const p of SCAN_PASSAGES) {
    p.sentences.forEach(add);
    for (const q of p.questions) {
      add(q.q);
      q.choices.forEach(add);
    }
  }
  return [...out].sort();
}

/** The three answer choices, shuffled. */
export function questionChoices(q: ScanQuestion, rand: () => number = Math.random): string[] {
  return shuffle([...q.choices], rand);
}

export function passageWordCount(p: ScanPassage): number {
  return p.sentences.reduce((n, s) => n + (s.toLowerCase().match(/[a-z]+/g) || []).length, 0);
}

// ---------- the scan in progress ----------

export type ScanPhase = 'words' | 'read' | 'questions' | 'done';

export interface ScanState {
  reason: string;
  startedAt: number;
  phase: ScanPhase;
  /** Index into SCAN_WORDS of the word on screen. */
  wordIndex: number;
  /** The student tapped to hear the word on screen before answering. */
  heard: boolean;
  /** Right on the first try, per word answered (same order as SCAN_WORDS). */
  wordRight: boolean[];
  groups: ScanGroupResult[];
  weakRun: number;
  stoppedAfter: string;
  missed: MissedWord[];
  passageIndex: number;
  questionIndex: number;
  passages: ScanPassageResult[];
  checker: Record<CheckerId, number>;
  /** S-261: which baseline part this sitting is (0 to 3), or null for a whole scan in one sitting. */
  piece: number | null;
  /** S-261: this sitting ends its words before this index into SCAN_WORDS, and its stories before passageEnd. */
  wordEnd: number;
  passageEnd: number;
  /** S-261: story 1 read aloud had fewer than PASSAGE_STOP_BELOW words right, so no more stories are read. */
  passagesStopped: boolean;
  /** S-261: where this sitting started, for the progress bar. */
  startWord: number;
  startPassage: number;
}

export function createScan(reason: string, now: number = Date.now()): ScanState {
  return {
    reason,
    startedAt: now,
    phase: 'words',
    wordIndex: 0,
    heard: false,
    wordRight: [],
    groups: [],
    weakRun: 0,
    stoppedAfter: '',
    missed: [],
    passageIndex: 0,
    questionIndex: 0,
    passages: [],
    checker: { azure: 0, chrome: 0, tap: 0 },
    piece: null,
    wordEnd: SCAN_WORDS.length,
    passageEnd: SCAN_PASSAGES.length,
    passagesStopped: false,
    startWord: 0,
    startPassage: 0,
  };
}

/** S-261: after the words of this sitting, read this sitting's story, or end the sitting. */
function phaseAfterWords(s: ScanState): ScanPhase {
  return !s.passagesStopped && s.passageIndex < Math.min(s.passageEnd, storyLimit(s.stoppedAfter)) ? 'read' : 'done';
}

export function currentWord(s: ScanState): ScanWord | null {
  return s.phase === 'words' ? SCAN_WORDS[s.wordIndex] ?? null : null;
}

/** The student tapped the speaker on the word before answering. The word then counts as not right. */
export function markHeard(s: ScanState): ScanState {
  return s.phase === 'words' ? { ...s, heard: true } : s;
}

/**
 * What a mic result means for the word on screen.
 *   right: the checker matched.  wrong: the checker heard another word.
 *   again: nothing usable was heard; the student tries again (no try is counted).
 *   tap:   the mic cannot check this word now; show the three tap choices for this word.
 * S-535: unsure is true when the word passed with one doubtful sound (the Forge asks a Sound check there). In the scan the
 * three tap choices decide, so a doubtful read is never counted as right.
 */
export function listenOutcome(outcome: string, unsure = false): 'right' | 'wrong' | 'again' | 'tap' {
  if (outcome === 'match') return unsure ? 'tap' : 'right';
  if (outcome === 'miss') return 'wrong';
  if (outcome === 'nothing' || outcome === 'again') return 'again';
  return 'tap';
}

/**
 * The student answered the word on screen (first try only; the screen moves on after one answer).
 * how: 'said' (mic) or 'tap'. checker: who scored it. picked: the tap choice the student picked (tap path).
 */
export function answerWord(
  s: ScanState,
  a: { right: boolean; how: 'said' | 'tap'; checker: CheckerId; picked?: string }
): ScanState {
  const w = currentWord(s);
  if (!w) return s;
  const right = a.right && !s.heard;
  const next: ScanState = {
    ...s,
    wordRight: [...s.wordRight, right],
    checker: { ...s.checker, [a.checker]: s.checker[a.checker] + 1 },
    heard: false,
    missed: right
      ? s.missed
      : [
          ...s.missed,
          {
            w: w.entry.w,
            p: w.pattern,
            made: false,
            how: a.how,
            picks: a.how === 'tap' && a.picked && a.picked !== w.entry.w ? [a.picked] : [],
            heard: s.heard,
          },
        ],
    wordIndex: s.wordIndex + 1,
  };
  // End of a group: count it, then check the stop rule.
  if (next.wordIndex % WORDS_PER_GROUP === 0) {
    const start = next.wordIndex - WORDS_PER_GROUP;
    const right4 = next.wordRight.slice(start, next.wordIndex).filter(Boolean).length;
    // S-535: every scan word is a real word, so a group is "right of 4".
    const group: ScanGroupResult = { g: w.group, real: [right4, WORDS_PER_GROUP] };
    next.groups = [...s.groups, group];
    const weak = right4 <= WEAK_GROUP_MAX;
    next.weakRun = weak ? s.weakRun + 1 : 0;
    if (next.weakRun >= 2) {
      next.stoppedAfter = w.group;
      next.phase = phaseAfterWords(next);
    } else if (next.wordIndex >= s.wordEnd) {
      next.phase = phaseAfterWords(next);
    }
  }
  return next;
}

export function currentPassage(s: ScanState): ScanPassage | null {
  return s.phase === 'read' || s.phase === 'questions' ? SCAN_PASSAGES[s.passageIndex] ?? null : null;
}

/**
 * The passage on screen was read.
 *   aloud: from the Rift Seal reader's result (sealReadTotals): words right, words total, words a minute.
 *   tap:   read silently (Tap only mode, no mic, or the mic failed). No words-a-minute.
 */
export function passageRead(
  s: ScanState,
  r: { mode: 'aloud'; right: number; total: number; wcpm: number } | { mode: 'tap' }
): ScanState {
  const p = currentPassage(s);
  if (!p || s.phase !== 'read') return s;
  const res: ScanPassageResult =
    r.mode === 'aloud'
      ? { passage: p.id, mode: 'aloud', right: r.right, total: r.total, wcpm: r.wcpm, questions: [] }
      : { passage: p.id, mode: 'tap', right: 0, total: 0, wcpm: null, questions: [] };
  return { ...s, phase: 'questions', questionIndex: 0, passages: [...s.passages, res] };
}

export function currentQuestion(s: ScanState): ScanQuestion | null {
  const p = currentPassage(s);
  return p && s.phase === 'questions' ? p.questions[s.questionIndex] ?? null : null;
}

/** The student picked an answer (first try only). After the last question the next passage starts, or the scan is done. */
export function answerQuestion(s: ScanState, picked: string): ScanState {
  const p = currentPassage(s);
  const q = currentQuestion(s);
  if (!p || !q) return s;
  const passages = s.passages.slice();
  const cur = { ...passages[passages.length - 1] };
  cur.questions = [...cur.questions, { type: q.type, right: picked === q.choices[0] }];
  passages[passages.length - 1] = cur;
  const next: ScanState = { ...s, passages };
  if (s.questionIndex + 1 < p.questions.length) {
    next.questionIndex = s.questionIndex + 1;
    return next;
  }
  const lowFirstRead = s.passageIndex === 0 && cur.mode === 'aloud' && cur.right < PASSAGE_STOP_BELOW;
  next.passageIndex = s.passageIndex + 1;
  next.questionIndex = 0;
  if (lowFirstRead) next.passagesStopped = true;
  if (next.passagesStopped || next.passageIndex >= Math.min(s.passageEnd, storyLimit(s.stoppedAfter))) {
    next.phase = 'done';
    return next;
  }
  next.phase = 'read';
  return next;
}

/** How far along the scan is, 0 to 1, for a quiet progress bar (no numbers shown). */
export function scanProgress(s: ScanState): number {
  if (s.phase === 'done') return 1;
  if (s.piece !== null) {
    // S-261: one part. Each word is one step; each story is three (the read and two questions).
    const words = Math.max(0, s.wordEnd - s.startWord);
    const stories = Math.max(0, s.passageEnd - s.startPassage);
    const total = words + stories * 3;
    if (total === 0) return 1;
    const wordsDone = s.phase === 'words' ? s.wordIndex - s.startWord : words;
    const storyDone =
      s.phase === 'words' ? 0 : (s.passageIndex - s.startPassage) * 3 + (s.phase === 'questions' ? 1 + s.questionIndex : 0);
    return Math.min(1, Math.max(0, (wordsDone + storyDone) / total));
  }
  const wordsShare = 0.6;
  if (s.phase === 'words') return (wordsShare * s.wordIndex) / SCAN_WORDS.length;
  const steps = SCAN_PASSAGES.length * 3; // read plus two questions each
  const done = s.passageIndex * 3 + (s.phase === 'questions' ? 1 + s.questionIndex : 0);
  return wordsShare + ((1 - wordsShare) * done) / steps;
}

// ---------- when a scan runs ----------

/**
 * The end scan. The first win of a level listed here brings the one end scan (the same test as the baseline, in one
 * sitting) the next time the title screen opens.
 * S-264 (Mr. Scott, Dec 17): only two scans, the baseline in World 1 and one at the end; fluency in between comes from
 * the Rift Seals. No re-scan after other boss levels. S-535: Heart of the Rift is built, so its first win brings the end scan.
 * A teacher can still give one at any time with "Start a Rift Scan" in Teacher settings.
 */
export const SCAN_AFTER_BOSSES: LevelId[] = ['w8-l5'];

// ---------- S-261: the baseline in parts (four since S-535) ----------

/** Part 1 comes after a win on W1-L1, part 2 after W1-L2, part 3 after W1-L3, part 4 after W1-L4. */
export const BASELINE_PART_AFTER: LevelId[] = ['w1-l1', 'w1-l2', 'w1-l3', 'w1-l4'];
export const GROUPS_PER_PART = 4;
/** Cogs for finishing a baseline part (the same for any answers). */
export const SCAN_PART_COGS = 10;

/** S-535: the 64 real words. A new word list gets a new number. */
const SCAN_LIST = 2;

/** Finished baseline parts for one student code, kept until the last part sends the record. */
interface SavedBaseline {
  /** S-535: which word list the parts were read from. Parts of the older 48-word scan are dropped, never mixed in. */
  list: typeof SCAN_LIST;
  /** When part 1 started (ms). */
  firstStart: number;
  /** Minutes spent in the finished parts, added up (time between parts does not count). */
  activeMs: number;
  wordIndex: number;
  weakRun: number;
  stoppedAfter: string;
  groups: ScanGroupResult[];
  missed: MissedWord[];
  passageIndex: number;
  passagesStopped: boolean;
  passages: ScanPassageResult[];
  checker: Record<CheckerId, number>;
  pieces: ScanPiece[];
}

const SCAN_STORE_KEY = 'rift_runners_scan_v1';

interface ScanStore {
  /** Boss levels whose re-scan is done (or that were already won when a scan finished). */
  bossesDone: string[];
  /** A teacher asked for a scan on this device. */
  teacherAsked: boolean;
  /** Student codes that finished a scan on this device. A new code on the same device gets its own first scan. */
  doneCodes: string[];
  /** Student codes whose first scan a teacher skipped on this device. */
  skippedCodes: string[];
  /** S-261: finished baseline parts, by student code. */
  parts: Record<string, SavedBaseline>;
}

/**
 * S-222: a device that ran the first S-219 build kept one device-wide flag instead of a list of codes.
 * Read it once so the code saved there now is not asked for its first scan again.
 */
function carryOverDone(p: any): string[] {
  if (!p) return [];
  const code = getStudentCode();
  return code && loadReportStore().scans > 0 && p.startSkipped !== true ? [code] : [];
}
function carryOverSkipped(p: any): string[] {
  const code = getStudentCode();
  return p?.startSkipped === true && code ? [code] : [];
}

function loadScanStore(): ScanStore {
  try {
    const raw = typeof localStorage !== 'undefined' ? localStorage.getItem(SCAN_STORE_KEY) : null;
    const p = raw ? JSON.parse(raw) : null;
    const st: ScanStore = {
      bossesDone: Array.isArray(p?.bossesDone) ? p.bossesDone.filter((x: unknown) => typeof x === 'string') : [],
      teacherAsked: p?.teacherAsked === true,
      doneCodes: Array.isArray(p?.doneCodes)
        ? p.doneCodes.filter((x: unknown) => typeof x === 'string')
        : carryOverDone(p),
      skippedCodes: Array.isArray(p?.skippedCodes)
        ? p.skippedCodes.filter((x: unknown) => typeof x === 'string')
        : carryOverSkipped(p),
      parts: readParts(p?.parts),
    };
    // S-222: change an old store to the new form once, for the code saved on the device at that moment.
    if (p && !Array.isArray(p.doneCodes)) saveScanStore(st);
    return st;
  } catch {
    return { bossesDone: [], teacherAsked: false, doneCodes: [], skippedCodes: [], parts: {} };
  }
}

/** S-261: read saved parts; a damaged entry is dropped (that student starts the baseline again at part 1). */
function readParts(raw: unknown): Record<string, SavedBaseline> {
  const out: Record<string, SavedBaseline> = {};
  if (!raw || typeof raw !== 'object' || Array.isArray(raw)) return out;
  for (const [code, v] of Object.entries(raw as Record<string, any>)) {
    if (
      v &&
      typeof v === 'object' &&
      v.list === SCAN_LIST &&
      Array.isArray(v.pieces) &&
      v.pieces.length >= 1 &&
      v.pieces.length < BASELINE_PART_AFTER.length &&
      Array.isArray(v.groups) &&
      Array.isArray(v.missed) &&
      Array.isArray(v.passages) &&
      typeof v.wordIndex === 'number' &&
      typeof v.passageIndex === 'number' &&
      v.checker &&
      typeof v.checker === 'object'
    ) {
      out[code] = {
        list: SCAN_LIST,
        firstStart: Number(v.firstStart) || 0,
        activeMs: Math.max(0, Number(v.activeMs) || 0),
        wordIndex: Math.max(0, Math.min(SCAN_WORDS.length, Math.floor(v.wordIndex))),
        weakRun: Math.max(0, Math.floor(Number(v.weakRun) || 0)),
        stoppedAfter: typeof v.stoppedAfter === 'string' ? v.stoppedAfter : '',
        groups: v.groups,
        missed: v.missed,
        passageIndex: Math.max(0, Math.min(SCAN_PASSAGES.length, Math.floor(v.passageIndex))),
        passagesStopped: v.passagesStopped === true,
        passages: v.passages,
        checker: {
          azure: Number(v.checker.azure) || 0,
          chrome: Number(v.checker.chrome) || 0,
          tap: Number(v.checker.tap) || 0,
        },
        pieces: v.pieces,
      };
    }
  }
  return out;
}

function saveScanStore(s: ScanStore): void {
  try {
    localStorage.setItem(SCAN_STORE_KEY, JSON.stringify(s));
  } catch {
    // storage full or blocked: the scan simply runs again later
  }
}

type Wins = Record<string, Partial<Record<string, number>>> | undefined;

function wonLevel(wins: Wins, id: string): boolean {
  const w = wins?.[id];
  return Boolean(w && Object.values(w).some((n) => typeof n === 'number' && n > 0));
}

function bossesWon(wins: Wins): string[] {
  return SCAN_AFTER_BOSSES.filter((id) => wonLevel(wins, id));
}

function levelsWonCount(wins: Wins): number {
  return Object.keys(wins || {}).filter((id) => wonLevel(wins, id)).length;
}

/** S-261: does the next part have anything left to read (words or a story)? */
function hasMore(wordIndex: number, stoppedAfter: string, passageIndex: number, passagesStopped: boolean): boolean {
  const wordsLeft = !stoppedAfter && wordIndex < SCAN_WORDS.length;
  const storiesLeft = !passagesStopped && passageIndex < storyLimit(stoppedAfter);
  return wordsLeft || storiesLeft;
}

/**
 * S-261: the baseline part due for this code now (0 to 3), or null.
 * Part k is due once BASELINE_PART_AFTER[k] has been won. Later parts also need one more battle played since the
 * part before (battles = progress wins + losses), so a student who has already won W1-L1 to W1-L4 still gets one
 * part per return to the title screen after a battle, never two in a row.
 */
function partDue(st: ScanStore, code: string, wins: Wins, battles?: number): number | null {
  const saved = st.parts[code];
  const k = saved ? saved.pieces.length : 0;
  if (k >= BASELINE_PART_AFTER.length) return null;
  if (!wonLevel(wins, BASELINE_PART_AFTER[k])) return null;
  if (saved && typeof battles === 'number') {
    const before = saved.pieces[saved.pieces.length - 1]?.battles;
    if (typeof before === 'number' && battles <= before) return null;
  }
  return k;
}

/**
 * Is a scan due on this device? Returns the reason ('start', 'after:<boss level>', 'teacher') or null.
 * Pass the saved progress's levelDifficultyStars, and (S-261) the battles played: progress.wins + progress.losses.
 * Never due without a student code. 'start' means the baseline part shown by baselinePartsDone() + 1.
 */
export function scanDue(wins: Wins, battles?: number): string | null {
  const code = getStudentCode();
  if (!code) return null;
  const st = loadScanStore();
  if (st.teacherAsked) return 'teacher';
  // Each code gets its own first scan, even on a device where another code (a teacher's test code) already did one.
  // S-261: the first scan comes in parts, after wins on W1-L1 to W1-L4 (S-535). Nothing before the first win.
  if (!st.doneCodes.includes(code) && !st.skippedCodes.includes(code)) {
    return partDue(st, code, wins, battles) === null ? null : 'start';
  }
  const open = bossesWon(wins).filter((id) => !st.bossesDone.includes(id));
  return open.length ? `after:${open[open.length - 1]}` : null;
}

/** Teacher setting: run a scan on this device the next time the title screen shows. */
export function requestTeacherScan(): void {
  const st = loadScanStore();
  st.teacherAsked = true;
  saveScanStore(st);
}

/** S-222: "End scan (teacher)" also takes back a scan the teacher asked for. A scan that is due for another reason stays due. */
export function cancelTeacherScan(): void {
  const st = loadScanStore();
  st.teacherAsked = false;
  saveScanStore(st);
}

/**
 * Teacher setting: skip the scan that is due now on this device (no record is made).
 * S-261: skipping a baseline part skips the rest of the baseline for this code (finished parts are dropped).
 */
export function skipDueScan(wins: Wins): void {
  const st = loadScanStore();
  const code = getStudentCode();
  st.teacherAsked = false;
  if (code && !st.doneCodes.includes(code) && !st.skippedCodes.includes(code)) st.skippedCodes.push(code);
  if (code) delete st.parts[code];
  st.bossesDone = Array.from(new Set([...st.bossesDone, ...bossesWon(wins)]));
  saveScanStore(st);
}

/**
 * The scan is finished. Makes and queues the scan record (null with no student code) and marks every boss level
 * already won as done, so a student never gets two scans in a row.
 */
export function finishRiftScan(s: ScanState, wins: Wins, now: Date = new Date(), battles?: number): ScanRecord | null {
  if (s.piece !== null) return finishBaselinePart(s, wins, now, battles);
  const rec = finishScan(
    {
      reason: s.reason,
      startedAt: s.startedAt,
      groups: s.groups,
      stoppedAfter: s.stoppedAfter,
      missed: s.missed,
      passages: s.passages,
      checker: s.checker,
    },
    now
  );
  const st = loadScanStore();
  st.teacherAsked = false;
  if (rec && !st.doneCodes.includes(rec.code)) st.doneCodes.push(rec.code);
  if (rec) delete st.parts[rec.code];
  st.bossesDone = Array.from(new Set([...st.bossesDone, ...bossesWon(wins)]));
  saveScanStore(st);
  return rec;
}

// ---------- S-261: baseline parts ----------

/**
 * The screen's state for a scan that is due. Use this in place of createScan(reason).
 * For 'start' it builds the next baseline part from the parts already finished; any other reason is a whole scan.
 */
export function createScanFor(reason: string, now: number = Date.now()): ScanState {
  const whole = createScan(reason, now);
  if (reason !== 'start') return whole;
  const code = getStudentCode();
  if (!code) return whole;
  const saved = loadScanStore().parts[code];
  const k = saved ? saved.pieces.length : 0;
  if (k >= BASELINE_PART_AFTER.length) return whole;
  const stoppedAfter = saved?.stoppedAfter ?? '';
  const startWord = stoppedAfter ? SCAN_WORDS.length : k * GROUPS_PER_PART * WORDS_PER_GROUP;
  const wordEnd = stoppedAfter ? startWord : Math.min(SCAN_WORDS.length, (k + 1) * GROUPS_PER_PART * WORDS_PER_GROUP);
  const passagesStopped = saved?.passagesStopped ?? false;
  const s: ScanState = {
    ...whole,
    piece: k,
    wordIndex: startWord,
    // Earlier words are not kept here; the slots only keep group counting in line with SCAN_WORDS.
    wordRight: new Array(startWord).fill(false),
    groups: saved ? saved.groups.slice() : [],
    weakRun: saved?.weakRun ?? 0,
    stoppedAfter,
    missed: saved ? saved.missed.slice() : [],
    passageIndex: k,
    passages: saved ? saved.passages.slice() : [],
    checker: saved ? { ...saved.checker } : whole.checker,
    wordEnd,
    passageEnd: k + 1,
    passagesStopped,
    startWord,
    startPassage: k,
  };
  s.phase = startWord < wordEnd ? 'words' : phaseAfterWords(s);
  return s;
}

/**
 * For the screen: which baseline part this is and whether it is the last one.
 * last is true for part 4, or when the stop rules left nothing to read in a later part.
 * Returns null for a whole scan.
 */
export function scanPartInfo(s: ScanState): { part: number; of: number; last: boolean } | null {
  if (s.piece === null) return null;
  const of = BASELINE_PART_AFTER.length;
  const passageNext = Math.max(s.passageIndex, s.passageEnd);
  const last =
    s.piece + 1 >= of ||
    !hasMore(Math.max(s.wordIndex, s.wordEnd), s.stoppedAfter, passageNext, s.passagesStopped);
  return { part: s.piece + 1, of, last };
}

/** For Teacher settings: baseline parts finished for the code on this device (all of them once the first scan is done). */
export function baselinePartsDone(): number {
  const code = getStudentCode();
  if (!code) return 0;
  const st = loadScanStore();
  if (st.doneCodes.includes(code)) return BASELINE_PART_AFTER.length;
  return st.parts[code]?.pieces.length ?? 0;
}

/** For Teacher settings: the scan due, in teacher words, or 'No'. */
export function scanDueLabel(wins: Wins, battles?: number): string {
  const due = scanDue(wins, battles);
  if (!due) return 'No';
  if (due === 'teacher') return 'Teacher scan';
  if (due === 'start') return `Baseline part ${baselinePartsDone() + 1} of ${BASELINE_PART_AFTER.length}`;
  return `Re-scan after ${due.slice('after:'.length).toUpperCase()}`;
}

function dayOf(d: Date): string {
  const p = (n: number) => String(n).padStart(2, '0');
  return `${d.getFullYear()}-${p(d.getMonth() + 1)}-${p(d.getDate())}`;
}

/** Pays the finishing cogs for one baseline part (the same for any answers). */
function payPartCogs(): void {
  try {
    const shop = loadShop();
    saveShop({ ...shop, cogs: shop.cogs + SCAN_PART_COGS });
  } catch {
    // shop storage blocked: no cogs, the scan still counts
  }
}

function finishBaselinePart(s: ScanState, wins: Wins, now: Date, battles?: number): ScanRecord | null {
  const code = getStudentCode();
  if (!code || s.piece === null || s.phase !== 'done') return null;
  const st = loadScanStore();
  if (st.doneCodes.includes(code) || st.skippedCodes.includes(code)) return null;
  const prev = st.parts[code];
  const k = prev ? prev.pieces.length : 0;
  if (k !== s.piece) return null; // this part was already saved (a second call does nothing)
  const ms = Math.max(0, now.getTime() - s.startedAt);
  const piece: ScanPiece = {
    part: k + 1,
    after: BASELINE_PART_AFTER[k],
    battles: typeof battles === 'number' ? battles : null,
    levelsWon: levelsWonCount(wins),
    day: dayOf(now),
    minutes: Math.round((ms / 60000) * 10) / 10,
    words: Math.max(0, s.wordIndex - s.startWord),
    passage: s.passages.length > (prev?.passages.length ?? 0) ? s.passages[s.passages.length - 1].passage : '',
  };
  const saved: SavedBaseline = {
    list: SCAN_LIST,
    firstStart: prev?.firstStart ?? s.startedAt,
    activeMs: (prev?.activeMs ?? 0) + ms,
    wordIndex: Math.max(s.wordIndex, s.wordEnd),
    weakRun: s.weakRun,
    stoppedAfter: s.stoppedAfter,
    groups: s.groups,
    missed: s.missed,
    passageIndex: Math.max(s.passageIndex, s.passageEnd),
    passagesStopped: s.passagesStopped,
    passages: s.passages,
    checker: s.checker,
    pieces: [...(prev?.pieces ?? []), piece],
  };
  payPartCogs();
  const info = scanPartInfo(s);
  if (!info || !info.last) {
    st.parts[code] = saved;
    saveScanStore(st);
    return null;
  }
  // The last part: one record for the whole baseline. Its minutes are the parts' minutes added up.
  const rec = finishScan(
    {
      reason: 'start',
      startedAt: now.getTime() - saved.activeMs,
      groups: saved.groups,
      stoppedAfter: saved.stoppedAfter,
      missed: saved.missed,
      passages: saved.passages,
      checker: saved.checker,
      pieces: saved.pieces,
    },
    now
  );
  const after = loadScanStore();
  delete after.parts[code];
  after.teacherAsked = false;
  if (rec && !after.doneCodes.includes(rec.code)) after.doneCodes.push(rec.code);
  after.bossesDone = Array.from(new Set([...after.bossesDone, ...bossesWon(wins)]));
  saveScanStore(after);
  return rec;
}

// ---------- helpers ----------

function shuffle<T>(arr: T[], rand: () => number): T[] {
  const a = arr.slice();
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(rand() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}
