const S = (n, gap, delay) => ({ type: 'miststalker', count: n, gap, ...(delay !== undefined ? { delay } : {}) });
const R = (n, gap, delay) => ({ type: 'avalancheram', count: n, gap, ...(delay !== undefined ? { delay } : {}) });
L.waves = [
 {hp:1.12,groups:[{type:'shieldbearer',count:4,gap:2.7},{type:'galewraith',count:4,gap:2.1,delay:3.5},{type:'rimehound',count:1,gap:1,delay:9}]},
 {hp:1.3,groups:[{type:'galewraith',count:6,gap:1.75},{type:'shrieker',count:3,gap:1.85,delay:3},{type:'shieldbearer',count:4,gap:2.4,delay:6.5},{type:'wyvern',count:1,gap:1,delay:10},{type:'rimehound',count:4,gap:0.8,delay:13},S(1,1,16)]},
 {hp:1.5,groups:[{type:'galewraith',count:7,gap:1.5},{type:'weaver',count:4,gap:3,delay:2.5},{type:'wyvern',count:3,gap:2.2,delay:5.5},R(2,3,8),S(3,1.6,12)]},
 {hp:1.74,groups:[{type:'shieldbearer',count:6,gap:1.95},{type:'shellback',count:2,gap:2.6,delay:2.5},{type:'galewraith',count:8,gap:1.35,delay:4.5},{type:'wyvern',count:4,gap:1.9,delay:7},R(2,2.6,9),S(5,1.2,12)]},
 {hp:2,groups:[{type:'galewraith',count:9,gap:1.2},{type:'shellback',count:3,gap:2.4,delay:2.2},R(3,2.6,5),{type:'weaver',count:4,gap:2.5,delay:7.5},{type:'wyvern',count:5,gap:1.7,delay:9.5},S(6,1,12),{type:'brute',count:3,gap:2.8,delay:14}]},
 {hp:2.28,groups:[{type:'galewraith',count:10,gap:1.1},{type:'shieldbearer',count:7,gap:1.7,delay:2},{type:'shellback',count:4,gap:2.2,delay:4.5},{type:'wyvern',count:6,gap:1.5,delay:7},{type:'shrieker',count:5,gap:1.2,delay:9},R(3,2.2,11.5),S(8,0.9,14.5)]},
 {hp:2.55,groups:[{type:'galewraith',count:10,gap:1},{type:'shellback',count:5,gap:2,delay:2},{type:'shieldbearer',count:7,gap:1.6,delay:4},{type:'weaver',count:5,gap:2.1,delay:6.5},{type:'wyvern',count:7,gap:1.4,delay:8.5},R(3,2.35,11),S(6,1.1,20)]},
];
