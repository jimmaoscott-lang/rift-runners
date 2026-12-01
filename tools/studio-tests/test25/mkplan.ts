// Make one build-only plan, run it in the sim, and write plan + per-wave reading income for the real-engine check.
import { simulateBattle } from './scratch/src/balance/sim';
import { samplePlacementSpots } from './scratch/src/balance/bot';
import { writeFileSync } from 'fs';
const lvl=process.argv[2], diff=process.argv[3], n=Number(process.argv[4]||30), gap=Number(process.argv[5]||45), order=process.argv[6]||'cov';
const spots = samplePlacementSpots(lvl as any, 200).filter(s=>s.kind==='tower');
spots.sort((a,b)=> order==='cov' ? b.coverage-a.coverage : b.pathS-a.pathS);
const used:any[]=[]; for (const s of spots) { if (used.length>=n) break; if (used.every(u=>Math.hypot(u.x-s.x,u.y-s.y)>=gap)) used.push(s); }
const plan = used.map((s,k)=>({type:k%2?'ember':'archer',position:{u:s.u,v:s.v},buyBeforeWave:1,targetMode:'first'}));
const r = simulateBattle({levelId:lvl as any,difficulty:diff,towerPlan:plan as any,readingAccuracy:1,seed:1,useHeroPowers:false,buyDuringWaves:true} as any);
console.log('SIM', r.outcome, r.finalAnchor, '/', r.maxAnchor);
for (const w of r.waves) console.log(`  w${w.wave}${w.isFinalWave?'F':''} lost ${w.anchorLost} read+${w.crystalsFromReading} locks+${w.crystalsFromLocks} kill+${w.crystalsFromKills} spent ${w.crystalsSpent} after ${w.crystalsAfter} built ${w.defendersBuilt}`);
writeFileSync('/tmp/plan.json', JSON.stringify({lvl, diff, plan: plan.map(p=>[p.type,p.position.u,p.position.v]), read: r.waves.map(w=>w.crystalsFromReading+w.crystalsFromLocks), locksWave: r.waves.findIndex(w=>w.locksReady)+1}));
