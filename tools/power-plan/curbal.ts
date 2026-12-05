import { LEVELS } from './scratch/src/data/level1';
for (const id of ['w2-l2','w2-l3','w2-l4','w2-l5','w3-l1','w3-l2','w3-l3']) console.log(id, JSON.stringify((LEVELS as any)[id].balance));
