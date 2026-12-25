import * as fs from 'node:fs';
(globalThis as any).localStorage={getItem:()=>null,setItem:()=>{},removeItem:()=>{}};(globalThis as any).window=Object.assign(globalThis,{location:{hostname:'x.github.io',pathname:'/'}});
const S:any=await import(process.argv[3]+'/src/lib/speech.ts');
for(const r of fs.readFileSync(process.argv[2],'utf8').trim().split('\n').map(l=>JSON.parse(l)).sort((a,b)=>(a.target+a.said).localeCompare(b.target+b.said))){
 if(!r.json||r.json.ok===false){console.log('ERR',r.said,r.http,r.json?.error);continue;}
 const f=(o:any)=>{const s=S.scoreAzureWord(r.json,r.target,false,{pattern:r.target==='explorer'?'er_est':'dis_mis',profile:null,...o});return `${s.outcome==='match'?(s.diagnostic.doubt?'CHECK':'pass'):s.diagnostic.kind==='ending'?'CHECK':'MISS'}${o.grace?'':' ('+s.note+' '+s.diagnostic.kind+')'}`};
 const w=r.json.words?.[0]||{}; console.log(`${r.target} | ${r.said} | ${r.voice} | heard "${r.json.heard}" | ${f({})} | grace ${f({grace:true})} | `+(w.phonemes||[]).map((q:any)=>`${q.p}${Math.round(q.score)}${q.best?.[0]&&q.best[0].p!==q.p?'>'+q.best[0].p+q.best[0].score:''}`).join(' '));
}
