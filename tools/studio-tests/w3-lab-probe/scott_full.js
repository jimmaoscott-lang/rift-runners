(() => { const H=window.H; const log=[];
 const S={r1:[0.371,0.429],a1:[0.624,0.618],r2:[0.535,0.372],r3:[0.313,0.290],a2:[0.733,0.668],r4:[0.173,0.403],g1:[0.453,0.309],r5:[0.624,0.385],g2:[0.641,0.221],t1:[0.696,0.661]};
 const T={r1:'rail',a1:'archer',r2:'rail',r3:'rail',a2:'archer',r4:'rail',g1:'gravity',r5:'rail',g2:'gravity',t1:'tesla'};
 // his purchase order, read from the 14 screenshots
 const Q=[['b','r1'],['u','r1'],['u','r1'],['s','r1','a'],['b','a1'],['u','a1'],['u','a1'],['b','r2'],['u','r2'],['s','a1','b'],['u','r2'],['s','r2','a'],
  ['b','r3'],['u','r3'],['u','r3'],['s','r3','b'],['b','a2'],['u','a2'],['u','a2'],['s','a2','b'],['b','r4'],['u','r4'],['u','r4'],['b','g1'],['s','r4','a'],
  ['b','r5'],['u','r5'],['u','g1'],['u','g1'],['s','g1','a'],['u','r5'],['s','r5','a'],['b','g2'],['b','t1'],['u','t1'],['u','t1']];
 const idx={}; let qi=0;
 const buy=()=>{ while(qi<Q.length){ const [k,id,sp]=Q[qi]; let r;
   if(k==='b'){ r=H.place(T[id],S[id][0],S[id][1]); if(r==='ok') idx[id]=H.state().defs.length-1; }
   else r=H.upgrade(idx[id], k==='s'?sp:undefined);
   if(r!=='ok') { if (r!=='poor') log.push('skip '+id+' '+r); else return; } qi++; } };
 H.make('w3-l2', window.DIFF||'expert');
 for (let w=1; w<=12; w++){
   const c=H.fluent(); buy();
   if (w===4||w===5||w===6) { H.grant(100); }
   if (w===6) H.setLocks(true);
   const pre=H.state(); H.callWave(); let s; let t=0; let usedPowers=false;
   for(let i=0;i<2400;i++){ s=H.step(0.25); t+=0.25; buy();
     if (window.POWERS && !usedPowers && t>8 && H.state().wave>=7) { H.power('rally'); H.power('meteor'); H.power('freeze'); usedPowers=true; }
     if(s.phase!=='wave') break; }
   log.push(`w${w} fluent+${c} anchor ${pre.anchor}->${s.anchor} crystals ${s.crystals} phase ${s.phase} bought ${qi}/${Q.length} ${s.defs.join(' ')}`);
   if (s.phase==='done' || s.anchor<=0 || s.phase==='milestone') break;
 }
 return log; })()
