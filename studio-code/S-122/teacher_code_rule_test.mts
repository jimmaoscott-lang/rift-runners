// Tests the pure teacher code rules (S-122). No browser and no Studio needed.
// Usage, from any folder where tsx is available (the Studio's node_modules has it):
//   <studio>/node_modules/.bin/tsx tools/studio-tests/teacher_code_rule_test.mts [path/to/teacherCode.ts]
// Default path: studio-code/S-122/teacherCode.ts next to this repo's tools folder.
import { fileURLToPath, pathToFileURL } from 'node:url';
import path from 'node:path';
import fs from 'node:fs';

const here = path.dirname(fileURLToPath(import.meta.url));
const candidates = [path.resolve(here, 'teacherCode.ts'), path.resolve(here, '../../studio-code/S-122/teacherCode.ts')];
const target = process.argv[2] ? path.resolve(process.argv[2]) : candidates.find((c) => fs.existsSync(c)) || candidates[0];
const m = await import(pathToFileURL(target).href);
const {
  STARTING_TEACHER_CODE, TEACHER_CODE_MESSAGES: M, checkTeacherCodeChange: chk,
  builderCodeAllowed, unlockResult, usesStartingCode, effectiveTeacherCode,
} = m;

let pass = 0, fail = 0;
function eq(name: string, got: unknown, want: unknown) {
  const a = JSON.stringify(got), b = JSON.stringify(want);
  if (a === b) pass++; else { fail++; console.log('FAIL', name, '\n  got ', a, '\n  want', b); }
}
const bad = (message: string) => ({ ok: false, message });
const ok = (code: string) => ({ ok: true, code });

// exact text of the five messages
eq('msg1', M.wrongCurrent, 'The current code is not right.');
eq('msg2', M.badFormat, 'Use 4 to 20 letters or numbers. Capital letters count.');
eq('msg3', M.startingCode, 'That is the starting code, and it is public. Choose a different one.');
eq('msg4', M.sameAsCurrent, 'That is the code you already use. Choose a new one.');
eq('msg5', M.mismatch, 'The two new codes do not match. Type them again.');
eq('starting', STARTING_TEACHER_CODE, 'rift2026');

const S = 'rift2026';
// starting code device
eq('wrong current', chk(S, 'nope', 'Maple2026', 'Maple2026'), bad(M.wrongCurrent));
eq('wrong current empty', chk(S, '', 'Maple2026', 'Maple2026'), bad(M.wrongCurrent));
eq('wrong current beats bad new', chk(S, 'zzzz', 'a', 'b'), bad(M.wrongCurrent));
eq('capital current wrong', chk(S, 'Rift2026', 'Maple2026', 'Maple2026'), bad(M.wrongCurrent));
eq('current trailing space ok', chk(S, 'rift2026 ', 'Maple2026', 'Maple2026'), ok('Maple2026'));
eq('too short abc', chk(S, S, 'abc', 'abc'), bad(M.badFormat));
eq('3 chars', chk(S, S, 'abc', 'abd'), bad(M.badFormat));
eq('4 chars ok', chk(S, S, 'abcd', 'abcd'), ok('abcd'));
eq('20 chars ok', chk(S, S, 'a'.repeat(20), 'a'.repeat(20)), ok('a'.repeat(20)));
eq('21 chars', chk(S, S, 'a'.repeat(21), 'a'.repeat(21)), bad(M.badFormat));
eq('empty new', chk(S, S, '', ''), bad(M.badFormat));
eq('space inside', chk(S, S, 'ab cd', 'ab cd'), bad(M.badFormat));
eq('leading space', chk(S, S, ' abcd', ' abcd'), bad(M.badFormat));
eq('trailing space', chk(S, S, 'abcd ', 'abcd '), bad(M.badFormat));
eq('symbol', chk(S, S, 'abc-d', 'abc-d'), bad(M.badFormat));
eq('underscore', chk(S, S, 'abc_def', 'abc_def'), bad(M.badFormat));
eq('accented', chk(S, S, 'caféx', 'caféx'), bad(M.badFormat));
eq('bad format beats mismatch', chk(S, S, 'abc', 'xyz'), bad(M.badFormat));
eq('starting as new', chk(S, S, 'rift2026', 'rift2026'), bad(M.startingCode));
eq('starting as new, mismatch again', chk(S, S, 'rift2026', 'other'), bad(M.startingCode));
eq('capital RIFT2026 is allowed (capitals count)', chk(S, S, 'RIFT2026', 'RIFT2026'), ok('RIFT2026'));
eq('mismatch', chk(S, S, 'Maple2026', 'Maple2027'), bad(M.mismatch));
eq('mismatch by capital', chk(S, S, 'Maple2026', 'maple2026'), bad(M.mismatch));
eq('mismatch second empty', chk(S, S, 'Maple2026', ''), bad(M.mismatch));
eq('success', chk(S, S, 'Maple2026', 'Maple2026'), ok('Maple2026'));
// empty or missing saved code behaves as the starting code
eq('saved empty string', chk('', 'rift2026', 'Maple2026', 'Maple2026'), ok('Maple2026'));
eq('saved undefined', chk(undefined, 'rift2026', 'Maple2026', 'Maple2026'), ok('Maple2026'));
eq('saved null', chk(null, 'rift2026', 'Maple2026', 'Maple2026'), ok('Maple2026'));
eq('saved empty, empty current', chk('', '', 'Maple2026', 'Maple2026'), bad(M.wrongCurrent));
eq('saved empty, starting as new', chk('', 'rift2026', 'rift2026', 'rift2026'), bad(M.startingCode));
// custom code device
const C = 'Maple2026';
eq('custom: old starting code as current is wrong', chk(C, 'rift2026', 'Pine2027', 'Pine2027'), bad(M.wrongCurrent));
eq('custom: lowercase current wrong', chk(C, 'maple2026', 'Pine2027', 'Pine2027'), bad(M.wrongCurrent));
eq('custom: same as current', chk(C, C, C, C), bad(M.sameAsCurrent));
eq('custom: same as current, mismatch again', chk(C, C, C, 'x'), bad(M.sameAsCurrent));
eq('custom: lowercase of current is a new code', chk(C, C, 'maple2026', 'maple2026'), ok('maple2026'));
eq('custom: starting as new', chk(C, C, 'rift2026', 'rift2026'), bad(M.startingCode));
eq('custom: success', chk(C, C, 'Pine2027', 'Pine2027'), ok('Pine2027'));
eq('custom: mismatch', chk(C, C, 'Pine2027', 'Pine2028'), bad(M.mismatch));

// builder rule
eq('builder allowed on starting', builderCodeAllowed('rift2026'), true);
eq('builder allowed on empty', builderCodeAllowed(''), true);
eq('builder allowed on undefined', builderCodeAllowed(undefined), true);
eq('builder closed on custom', builderCodeAllowed('Maple2026'), false);
eq('uses starting', usesStartingCode('rift2026'), true);
eq('uses starting empty', usesStartingCode(''), true);
eq('uses starting custom', usesStartingCode('Maple2026'), false);
eq('effective', effectiveTeacherCode(''), 'rift2026');
eq('effective custom', effectiveTeacherCode('Maple2026'), 'Maple2026');

// unlock
const B = 'runner-build';
eq('unlock starting', unlockResult('rift2026', 'rift2026', B), 'teacher');
eq('unlock starting padded', unlockResult('rift2026', '  rift2026 ', B), 'teacher');
eq('unlock builder on starting', unlockResult('rift2026', B, B), 'builder');
eq('unlock builder on empty saved', unlockResult('', B, B), 'builder');
eq('unlock builder on custom', unlockResult('Maple2026', B, B), 'wrong');
eq('unlock starting on custom', unlockResult('Maple2026', 'rift2026', B), 'wrong');
eq('unlock custom', unlockResult('Maple2026', 'Maple2026', B), 'teacher');
eq('unlock custom wrong case', unlockResult('Maple2026', 'maple2026', B), 'wrong');
eq('unlock empty entry', unlockResult('rift2026', '', B), 'wrong');

console.log(`${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
