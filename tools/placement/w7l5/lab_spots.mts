import {apply} from '/home/user/rift-runners/tools/power-plan/step9w7l5/setup.mts'; const root=process.env.ROOT; await apply(root);
const {__Sim}:any=await import(`${root}/src/balance/sim.ts`); const s:any=new __Sim({levelId:'w7-l5',difficulty:'easy',towerPlan:[],readingAccuracy:1});
let o='';for(let y=20;y<900;y+=20)for(let x=20;x<1600;x+=20){const e=s.evaluateFreePlacement(x,y,'archer');o+=e.valid&&e.kind==='tower'?1:0;} console.log(o);
