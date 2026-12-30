// S-587 unit check. Copy this file into the Studio's tests-scratch folder two levels below its root, or fix the two import paths, then: npx tsx s587.test.mts
import { CUTSCENE_CUES, captionIndexAt } from '../../src/data/cutsceneCues.ts';
import { CUTSCENE_SCRIPTS } from '../../src/data/cutsceneScripts.ts';
let ok = 0, n = 0; const ck = (name: string, pass: boolean, d?: unknown) => { n++; if (pass) ok++; console.log((pass ? 'PASS ' : 'FAIL ') + name, pass ? '' : d ?? ''); };
const beats = Object.values(CUTSCENE_SCRIPTS).flatMap((s) => [...s.opening, ...s.victory, ...s.defeat]);
const two = beats.filter((b) => b.captions.length === 2);
ck('every scene with two captions has a time', two.every((b) => CUTSCENE_CUES[b.id]), two.filter((b) => !CUTSCENE_CUES[b.id]).map((b) => b.id));
ck('no time for a scene that is not in the scripts', Object.keys(CUTSCENE_CUES).every((id) => beats.some((b) => b.id === id)));
ck('every time is after the first second and at least one second before the end', Object.values(CUTSCENE_CUES).every(([c, d]) => c >= 1 && c <= d - 1), Object.entries(CUTSCENE_CUES).filter(([, [c, d]]) => !(c >= 1 && c <= d - 1)));
const [c, d] = CUTSCENE_CUES['w7-l02-vic-v2-1'];
ck('before the time: first caption', captionIndexAt('w7-l02-vic-v2-1', 2, 49, c - 0.01, d) === 0);
ck('at the time: second caption', captionIndexAt('w7-l02-vic-v2-1', 2, 51, c, d) === 1);
ck('a clip of another length uses the old even split', captionIndexAt('w7-l02-vic-v2-1', 2, 40, c + 1, d + 4) === 0 && captionIndexAt('w7-l02-vic-v2-1', 2, 60, 1, d + 4) === 1);
ck('an unknown scene uses the old even split', captionIndexAt('nope', 2, 49, 9, 10) === 0 && captionIndexAt('nope', 2, 50, 1, 10) === 1);
ck('one caption stays on the first', captionIndexAt('w7-l02-vic-v2-1', 1, 99, 99, d) === 0);
ck('three captions use the even split', captionIndexAt('nope', 3, 70, 7, 10) === 2 && captionIndexAt('nope', 3, 100, 10, 10) === 2);
console.log(`${ok} of ${n}`);
