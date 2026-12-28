// START: ms after the first mic frame at which the voice starts. TAP: ms after the last voice at which Next is tapped (negative = early).
import * as fs from 'node:fs';
import { load, frames, tick } from '../s463_464/mic_harness.mts';
const [mode, startS, tapS, out] = process.argv.slice(2); const START=+startS, TAP=+tapS;
const E = await load(process.env.ROOT!, true); const S = JSON.parse(fs.readFileSync('sents.json','utf8'));
const hush = () => { const f = new Float32Array(1024); for (let i=0;i<1024;i++) f[i]=(Math.random()-0.5)*0.002; return f; };
let n=0, full=0, first=0, last=0; const lost:any={};
for (const v of ['12','87','203','415','640','300']) for (let i=0;i<S.length;i++) {
  const b=fs.readFileSync(`clips/${v}_${i}.f32`); const raw=new Float32Array(b.buffer,b.byteOffset,b.byteLength/4);
  // one long track: START of hush, voice, hush
  const pre=Math.round(START*48), end=pre+raw.length, tr=new Float32Array(end+48000*2); for(let k=0;k<tr.length;k++) tr[k]=(Math.random()-0.5)*0.002; for(let k=0;k<raw.length;k++) tr[pre+k]+=raw[k]*(+(process.env.AMP||1));
  const cut=Math.floor((end+TAP*48)/1024); const fr=frames(tr).slice(0,cut);
  E.S.speech.stop(); E.S.speech.releaseMicStream(); E.mic.procs=[];
  if (mode==='new') { E.S.speech.prepareMic(); for (let k=0;k<40;k++){E.mic.push(hush()); await tick(1);} }
  const res:any = await new Promise(async (resolve)=>{ const r=E.SR.startSealRead([S[i]],{onDone:resolve}, mode==='new'?{phrase:true}:{}); await tick(3); for(const f of fr){E.mic.push(f); await tick(0);} r.next(); });
  n++; const m=res.ok?res.sentences[0]:[]; const bad=m.map((w:any,k:number)=>w.ok?-1:k).filter((k:number)=>k>=0);
  if(res.ok&&!bad.length) full++; if(!res.ok||bad.includes(0)) first++; if(!res.ok||bad.includes(m.length-1)) last++;
  fs.appendFileSync(out, JSON.stringify({mode,START,TAP,v,s:S[i],why:res.why,bad:bad.map((k:number)=>m[k].w)})+'\n');
}
console.log(`${mode} voice starts ${START} ms after the mic opens, Next ${TAP} ms after the last sound: all right ${full} of ${n}, first word lost ${first}, last word lost ${last}`);
process.exit(0);
