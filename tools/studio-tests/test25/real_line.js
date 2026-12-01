(() => { const H=window.H; const P=window.PLAN; const log=[]; let qi=0;
 const buy=()=>{ while(qi<P.plan.length){ const [t,u,v]=P.plan[qi]; const r=H.place(t,u,v); if(r==='poor') return; if(r!=='ok') log.push('skip '+qi+' '+r); qi++; } };
 const s0=H.make(P.lvl, P.diff); log.push('start '+JSON.stringify(s0));
 for (let w=1; w<=12; w++){
   H.grant(P.read[w-1] ?? P.read[P.read.length-1]); if (P.locksWave && w>=P.locksWave) H.setLocks(true); buy();
   const pre=H.state(); H.callWave(); let s;
   for(let i=0;i<4000;i++){ s=H.step(0.25); buy(); if(s.phase!=='wave') break; }
   log.push(`w${w} anchor ${pre.anchor}->${s.anchor} crystals ${s.crystals} phase ${s.phase} towers ${s.defs.length}`);
   if (s.phase==='done' || s.anchor<=0 || s.phase==='milestone' || s.phase==='victory') break;
 }
 return log; })()
