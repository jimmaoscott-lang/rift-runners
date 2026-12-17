// Test 129: W5-L5 battle order and Rift Seal words for the listening page. Usage: STUDIO=/path/to/studio tsx order_words.mts OUT.json
import * as fs from 'fs';
const ST = process.env.STUDIO || '/home/claude/jimmaoscott-lang/rift-runners-studio';
const B:any=await import(ST + '/src/data/battleOrders.ts');
const S:any=await import(ST + '/src/data/riftSeal.ts');
const L:any=await import(ST + '/src/data/level1.ts');
const w=new Set<string>(); const add=(t:string)=>(t.toLowerCase().match(/[a-z']+/g)||[]).forEach(x=>w.add(x));
for(const o of B.BATTLE_ORDER_BANKS['w5-l5']){add(o.text);add(o.key);o.others.forEach(add);}
const seal=S.getRiftSeal(L.LEVELS['w5-l5']);
for(const l of Object.values(seal.sentences) as string[][]) l.forEach(add);
for(const l of Object.values(seal.checks) as any[]) for(const q of [l].flat()){add(q.key);q.others.forEach(add);}
fs.writeFileSync(process.argv[2],JSON.stringify({id:'w5-l5',title:'Titan Forge: battle order and Rift Seal words',words:[...w].sort()}));
