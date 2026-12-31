// S-600: the mic permission rules, with a pretend Sheet and a pretend clock. From a Studio copy: node_modules/.bin/tsx <this file>
const mem: Record<string, string> = {}; let full = false;
(globalThis as any).localStorage = { getItem: (k: string) => mem[k] ?? null, setItem: (k: string, v: string) => { if (full) throw new Error('full'); mem[k] = String(v); }, removeItem: (k: string) => { delete mem[k]; } };
const T: any = await import(`${process.cwd()}/src/lib/teacherReport.ts`); let v = 0;
const fresh = async () => { full = false; return (await import(`${process.cwd()}/src/lib/micPermission.ts?v=${++v}`)) as any; }; // a fresh copy = the page opened again
const wipe = () => { for (const k of Object.keys(mem)) delete mem[k]; };
let n = 0, p = 0; const ok = (c: any, m: string, d: any = '') => { n++; if (c) p++; else console.log('FAIL', m, d); };
const [A, B] = [T.makeStudentCode('RR'), T.makeStudentCode('RR')]; const asked: string[] = [];
const sheet = (on: Record<string, any>) => async (u: string) => { asked.push(u); const c = decodeURIComponent(u.split('?mic=')[1]); return new Response(JSON.stringify({ ok: true, code: c, mic: on[c] ? 'on' : 'off', version: 3 })); };
const now = Date.now; let skip = 0; Date.now = () => now() + skip;
wipe(); let M = await fresh(); ok(M.micAllowed() === false && M.micAnswer() === null, 'a new computer: off'); ok((await M.checkMic(true, sheet({}))) === false && !asked.length, 'no code: nothing is asked');
T.setStudentCode(A); M = await fresh(); ok(!M.micAllowed(), 'a code with no answer yet: off');
let rang = 0; M.onMicChange(() => rang++); ok(await M.checkMic(false, sheet({ [A]: 1 })) && M.micAllowed() && rang >= 1, 'the Sheet says on'); ok(asked[0] === `${T.TEACHERS.RR.address}?mic=${A}`, 'only the code is sent', asked);
M = await fresh(); ok(M.micAllowed(), 'remembered when the game opens again');
const dead = async () => { throw new TypeError('offline'); }; ok((await M.checkMic(true, dead)) === false && M.micAllowed(), 'offline: the last answer stays');
for (const [t, r] of Object.entries({ 'the older script': { ok: true, script: 'x', version: 2 }, 'another code': { ok: true, code: B, mic: 'off' }, 'not ok': { ok: false, code: A, mic: 'off' }, 'a strange word': { ok: true, code: A, mic: 'maybe' } })) ok((await M.checkMic(true, async () => new Response(JSON.stringify(r)))) === false && M.micAllowed(), t + ' is no answer');
ok((await M.checkMic(true, async () => new Response('<html>sign in</html>'))) === false && M.micAllowed(), 'a sign-in page is no answer');
ok(await M.checkMic(true, sheet({})) && !M.micAllowed() && !(await fresh()).micAllowed(), 'unticked: off, and off next time');
M.setMicHere(true); ok(M.micAllowed() && M.micAnswer().by === 'teacher', 'a teacher allows it here'); ok(await M.checkMic(true, sheet({})) && !M.micAllowed() && M.micAnswer().by === 'sheet', "the Sheet's next answer wins");
await M.checkMic(true, sheet({ [A]: 1 })); T.setStudentCode(B); void M.checkMic(true, () => new Promise(() => {})); ok(!M.micAllowed(), 'another code on the same computer starts at off, before the Sheet answers');
await M.checkMic(true, sheet({ [A]: 1 })); ok(!M.micAllowed(), 'and stays off when its box is empty'); T.setStudentCode(A); void M.checkMic(true, dead); ok(M.micAllowed(), 'the first code still has its own yes');
let go: any; const slow = M.checkMic(true, () => new Promise((r) => (go = r))); T.setStudentCode(B); go(new Response(JSON.stringify({ ok: true, code: A, mic: 'on' }))); await slow; void M.checkMic(true, dead); ok(!M.micAllowed(), 'a late answer for the first code never opens the mic for the second');
T.setStudentCode(A); M = await fresh(); asked.length = 0; const S1 = sheet({ [A]: 1 }); await M.checkMic(false, S1); await M.checkMic(false, S1); skip += 9 * 60e3; await M.checkMic(false, S1); ok(asked.length === 1, 'asks once in 10 minutes', asked.length); skip += 2 * 60e3; await M.checkMic(false, S1); ok(asked.length === 2, 'and again after');
M = await fresh(); let tries = 0; const no = async () => { tries++; throw new Error('x'); }; await M.checkMic(false, no); await M.checkMic(false, no); ok(tries === 1, 'no answer: waits'); skip += 31e3; await M.checkMic(false, no); ok(tries === 2, 'tries again after 30 seconds');
T.setStudentCode(null); void M.checkMic(true, dead); ok(!M.micAllowed(), 'code removed: off'); M.setMicHere(true); ok(M.micAllowed(), 'no code: a teacher can allow it here'); T.setStudentCode(A); void M.checkMic(true, dead);
mem['rift_runners_mic_v1'] = '{"' + A + '":{"on":"yes"}}'; ok(!(await fresh()).micAllowed(), 'a damaged entry is off'); mem['rift_runners_mic_v1'] = '[[['; ok(!(await fresh()).micAllowed(), 'damaged storage is off');
delete mem['rift_runners_mic_v1']; M = await fresh(); full = true; await M.checkMic(true, S1); ok(M.micAllowed(), 'a device that cannot save still follows the Sheet until the page closes'); full = false;
for (let i = 0; i < 60; i++) { T.setStudentCode(T.makeStudentCode('RR')); M.setMicHere(true); } ok(Object.keys(JSON.parse(mem['rift_runners_mic_v1'])).length <= 40, 'keeps at most 40 codes');
console.log(`${p} of ${n} pass`); process.exit(p === n ? 0 : 1);
