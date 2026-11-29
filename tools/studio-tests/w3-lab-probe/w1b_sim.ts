import { simulateBattle } from '../scratch/src/balance/sim';
const builds: Record<string, [string,number,number][]> = {
  rails4snare: [['rail',0.634,0.343],['rail',0.664,0.562],['rail',0.594,0.330],['rail',0.644,0.495],['gravity',0.586,0.489]],
  rails4snareB: [['rail',0.603,0.536],['rail',0.644,0.495],['rail',0.664,0.562],['rail',0.624,0.638],['gravity',0.555,0.595]],
  rails4snareC: [['rail',0.528,0.387],['rail',0.594,0.330],['rail',0.634,0.343],['rail',0.692,0.309],['gravity',0.535,0.235]],
};
for (const [n,b] of Object.entries(builds)) {
  const plan:any[] = b.map(([t,u,v])=>({type:t, position:{u,v}, buyBeforeWave:1}));
  for (const hp of [true,false]) {
    const r = simulateBattle({levelId:'w3-l2' as any, difficulty:'expert', towerPlan:plan, readingAccuracy:1, seed:1, maxWaves:1, useHeroPowers:hp} as any);
    console.log(n, 'powers', hp, 'wave1 lost', r.waves[0].anchorLost, 'built', r.waves[0].defendersBuilt, 'used', r.powersUsed, r.placementWarnings.slice(0,2));
  }
}
