(() => { const H=window.H; const log=[];
 const A=[['rail',0.371,0.429,'a'],['archer',0.624,0.618,'b'],['rail',0.535,0.372,'a'],['rail',0.313,0.290,'b'],['archer',0.733,0.668,'b'],['rail',0.173,0.403,'a'],['gravity',0.453,0.309,'a'],['rail',0.624,0.385,'a'],['gravity',0.641,0.221,null],['tesla',0.696,0.661,null]];
 H.make('w3-l2','expert'); H.grant(20000);
 A.forEach(([t,u,v,sp],i)=>{ H.place(t,u,v); if(t==='gravity'&&!sp) return; H.upgrade(i); H.upgrade(i); if(sp) H.upgrade(i,sp); });
 log.push(H.state().defs.join(' '));
 for (let w=1; w<=8; w++){ if(w===5) H.setLocks(true); const a0=H.state().anchor; H.callWave(); let s; let t=0; for(let i=0;i<4000;i++){ s=H.step(0.25); t+=0.25; if(w===7 && Math.abs(t-window.PT)<0.01){ H.power("rally"); H.power("meteor"); if(window.FZ) H.power("freeze"); } if(s.phase!=='wave') break; }
   log.push(`w${w} lost ${a0-s.anchor} phase ${s.phase}`); if(s.phase==='done'||s.phase==='milestone') break; }
 return log; })()
