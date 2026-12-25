// Picks saved answers for check_page.py. Usage: STUDIO=<Studio folder> <Studio>/node_modules/.bin/tsx check_cases.mts OUT.json
const {rows,verdict}=await import('/home/user/rift-runners/tools/robot-voice-test/2026-12-25-long-vowels/lib.mts');
import * as fs from 'node:fs';const S:any=await import(process.env.STUDIO+'/src/lib/speech.ts');
const R='/home/user/rift-runners/tools/';const all=[...rows(R+'robot-voice-test/2026-12-25-long-e/replies-nasal-e-i.jsonl'),...rows(R+'studio-tests/mic-fixtures/2026-12-25b.json')];
const out:any[]=[];for(const [w,ok,v] of [['send',0,'any'],['pen',0,'check'],['pen',1,'pass'],['fin',0,'miss'],['fin',1,'pass'],['den',0,'miss']] as any){const r=all.filter((x:any)=>x.w===w&&x.ok===ok&&(v==='any'||verdict(S,x)===v)).pop();if(!r){console.log('none',w,ok,v);continue}console.log(w,r.said,r.voice,'expect',verdict(S,r));out.push([w,r.said,r.j.word?{ok:true,...r.j}:r.j]);}
fs.writeFileSync(process.argv[2],JSON.stringify(out));
