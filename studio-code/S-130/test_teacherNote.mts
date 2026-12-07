// S-130 unit checks for the teacher note text. Run from the Studio root:
//   npx tsx <path>/test_teacherNote.mts
import {
  buildAccommodationSnapshot,
  formatBattleTeacherNote,
  formatPlacementTeacherNote,
  formatOverallTeacherNote,
  formatSupportUse,
  DEFAULT_SETTINGS,
  SPEECH_CAUTION,
  SOUND_CHECK_NOTE,
} from './src/lib/metrics.ts';

let pass = 0, fail = 0;
const ck = (name: string, ok: boolean, detail = '') => {
  if (ok) pass++; else { fail++; console.log('FAIL', name, detail); }
};
const BAD = /\bELL\b|\bL1\b|Glosses|Dual-Language|Bilingual Sound Rules|Voice-fit matches/;

const all5 = { ...DEFAULT_SETTINGS, spanish: true, spanishL1Voice: true, slowBlendAudio: true, spanishRules: true, spanishCaptions: true };
const snap = buildAccommodationSnapshot(all5, [], [], {
  slowBlendUsed: 2, meaningTapped: 3, voiceFitMatches: 5, spanishFitMatches: 4, tapChecks: 3, tapCheckRight: 2, helpUsed: 1,
});
ck('five Spanish help names in order', JSON.stringify(snap.ellSupports) === JSON.stringify(['Spanish voice fit', 'Slow Blend', 'Spanish word meanings', 'Spanish sound tips', 'Spanish captions']), JSON.stringify(snap.ellSupports));
const use = formatSupportUse(snap);
ck('use list', JSON.stringify(use) === JSON.stringify([
  'Audio help: 1', 'Slow Blend: 2', 'Spanish meanings tapped: 3',
  'Words accepted with the Spanish voice fit: 4', 'Words accepted with a personal voice fit: 1', 'Sound checks: 2 right of 3',
]), JSON.stringify(use));

const base = { worldName: 'World 2', levelNum: 1, levelName: 'Ashgate Outpost', win: true, stars: 2, waves: 6, forged: 20, firstTry: 15, runes: 4, runeFirst: 3, practice: ['ship'], locks: [], date: new Date(2026, 11, 7) };
const note = formatBattleTeacherNote({ ...base, snapshot: snap });
const lines = note.split('\n');
ck('battle: Spanish help line', lines.includes('Spanish help on (emergent bilingual supports): Spanish voice fit, Slow Blend, Spanish word meanings, Spanish sound tips, Spanish captions'), note);
ck('battle: use line', lines.includes('Support use in session: Audio help: 1, Slow Blend: 2, Spanish meanings tapped: 3, Words accepted with the Spanish voice fit: 4, Words accepted with a personal voice fit: 1, Sound checks: 2 right of 3'), note);
ck('battle: sound check note', lines.includes(SOUND_CHECK_NOTE));
ck('battle: caution last', lines[lines.length - 1] === SPEECH_CAUTION);
ck('battle: no old labels', !BAD.test(note), note);

const plain = buildAccommodationSnapshot(DEFAULT_SETTINGS);
const note2 = formatBattleTeacherNote({ ...base, snapshot: plain });
ck('standard: None and None used', note2.includes('Spanish help on (emergent bilingual supports): None') && note2.includes('Support use in session: None used'), note2);
ck('standard: no sound check note', !note2.includes(SOUND_CHECK_NOTE));
ck('standard: caution still there', note2.endsWith(SPEECH_CAUTION));

// a battle record saved before S-130 (no new fields, voiceFitMatches counts both kinds)
const old = { ellSupports: ['Spanish L1 Voice Fit'], readingSupports: [], voiceAdaptations: [], voiceFitMatches: 2 };
ck('old snapshot: counted as personal, no crash', JSON.stringify(formatSupportUse(old as any)) === JSON.stringify(['Words accepted with a personal voice fit: 2']));
ck('spanish over total is capped', JSON.stringify(formatSupportUse({ ...plain, voiceFitMatches: 1, spanishFitMatches: 3 })) === JSON.stringify(['Words accepted with the Spanish voice fit: 1']));

const rep = { stages: [], unlockedLevelIds: ['w1-l1'], recommendedLevelId: 'w1-l1', allMastered: false } as any;
const pnote = formatPlacementTeacherNote({ report: rep, recommendedLabel: 'World 1, Level 1', forged: 4, firstTry: 3, practice: [], snapshot: snap });
ck('placement: Spanish help line and caution', pnote.includes('Spanish help on (emergent bilingual supports): Spanish voice fit') && pnote.endsWith(SPEECH_CAUTION) && !BAD.test(pnote), pnote);

const progress: any = { totalForged: 40, wins: 2, battles: [
  { ts: Date.UTC(2026, 11, 6, 15), levelId: 'w2-l1', win: true, stars: 2, words: 20, firstTry: 15, waves: 6, anchor: 10, accommodations: snap },
  { ts: Date.UTC(2026, 11, 5, 15), levelId: 'w1-l3', win: false, stars: 0, words: 10, firstTry: 5, waves: 3, anchor: 0, accommodations: old },
] };
const onote = formatOverallTeacherNote({ progress, activeLevelLabel: 'World 2, Level 1: Ashgate Outpost', locks: [], snapshot: snap, levelNameLookup: (id) => String(id) });
ck('overall: title', onote.startsWith('Rift Runners Progress & Support Snapshot ('), onote);
ck('overall: current line', onote.includes('Current spanish help on (emergent bilingual supports): ') === false && onote.includes('Current Spanish help on (emergent bilingual supports): Spanish voice fit'), onote);
ck('overall: recent row with sound checks', onote.includes('| Spanish help: 5 of 5 on | Sound checks 2/3 right'), onote);
ck('overall: old row', onote.includes('| Spanish help: 1 of 5 on') && !onote.split('\n').find((l) => l.includes('w1-l3'))!.includes('Sound checks'), onote);
ck('overall: caution and no old labels', onote.endsWith(SPEECH_CAUTION) && !BAD.test(onote), onote);

console.log(`${pass} of ${pass + fail} pass`);
if (fail) process.exit(1);
