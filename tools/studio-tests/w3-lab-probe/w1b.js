(() => { const H = window.H, out = {};
  const builds = {
    rails4snare: [['rail',0.634,0.343],['rail',0.664,0.562],['rail',0.594,0.330],['rail',0.644,0.495],['gravity',0.586,0.489]],
    rails4snareB: [['rail',0.603,0.536],['rail',0.644,0.495],['rail',0.664,0.562],['rail',0.624,0.638],['gravity',0.555,0.595]],
    rails4snareC: [['rail',0.528,0.387],['rail',0.594,0.330],['rail',0.634,0.343],['rail',0.692,0.309],['gravity',0.535,0.235]],
  };
  for (const [name, b] of Object.entries(builds)) {
    H.make('w3-l2','expert'); H.fluent(); const r=[];
    for (const [t,u,v] of b) r.push(H.place(t,u,v));
    const pre = H.state().crystals;
    H.callWave(); let s, buys=[];
    for (let i=0;i<300;i++){ s=H.step(0.5); 
      // spend kill crystals mid-wave: upgrade cheapest rail to lv2
      for (let k=0;k<4;k++) if (H.state().crystals>=90 && H.upgrade(k)==='ok') buys.push(i/2);
      if (s.phase!=='wave') break; }
    out[name] = {places:r, preCrystals:pre, end:s, midWaveBuysAt:buys};
  }
  return out; })()
