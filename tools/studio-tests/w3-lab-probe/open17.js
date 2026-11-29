(() => { const H = window.H, out = [];
  const spots = [ [[0.634,0.343],[0.664,0.562]], [[0.594,0.330],[0.644,0.495]], [[0.644,0.495],[0.624,0.638]], [[0.603,0.536],[0.664,0.562]], [[0.528,0.387],[0.567,0.444]], [[0.692,0.309],[0.603,0.536]] ];
  for (const [r,a] of spots) {
    H.make('w3-l2','expert'); H.fluent();
    const p=[H.place('rail',r[0],r[1]), H.upgrade(0), H.upgrade(0), H.upgrade(0,'a'), H.place('archer',a[0],a[1])];
    const pre=H.state().crystals; H.callWave(); let s, buys=[];
    for (let i=0;i<400;i++){ s=H.step(0.25); const st=H.state(); if (st.defs[1] && !/[ab]$/.test(st.defs[1])) { const lv=+st.defs[1].slice(6,7); const res = lv<3 ? H.upgrade(1) : H.upgrade(1,'a'); if(res==='ok') buys.push((i/4).toFixed(1)+'s'); } if (s.phase!=='wave') break; }
    out.push({rail:r, archer:a, places:p.join(','), pre, lost: 20-s.anchor, defs:s.defs.join(' '), buys:buys.join(' ')});
  }
  return out; })()
