import { simulateBattle } from '../scratch/src/balance/sim';
const spots = [ [[0.634,0.343],[0.664,0.562]], [[0.594,0.330],[0.644,0.495]], [[0.644,0.495],[0.624,0.638]], [[0.603,0.536],[0.664,0.562]], [[0.528,0.387],[0.567,0.444]], [[0.692,0.309],[0.603,0.536]] ];
for (const [r,a] of spots) {
  const plan:any[] = [
    {type:'rail', position:{u:r[0],v:r[1]}, buyBeforeWave:1, upgrades:[{level:2,buyBeforeWave:1},{level:3,buyBeforeWave:1},{spec:'a',buyBeforeWave:1}], targetMode:'strong'},
    {type:'archer', position:{u:a[0],v:a[1]}, buyBeforeWave:1, upgrades:[{level:2,buyBeforeWave:2},{level:3,buyBeforeWave:2},{spec:'a',buyBeforeWave:2}]},
  ];
  const res = [] as string[];
  for (const mb of ['', '1']) { process.env.MIDBUY_KILLS = mb; const x = simulateBattle({levelId:'w3-l2' as any, difficulty:'expert', towerPlan:plan, readingAccuracy:1, seed:1, maxWaves:1} as any); res.push(`${mb?'buys in wave':'between waves only'}: lost ${x.waves[0].anchorLost}`); }
  console.log(JSON.stringify(r), JSON.stringify(a), res.join(' | '));
}
