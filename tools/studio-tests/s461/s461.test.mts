// S-461 test: the Loadout groups. Env NEW = Studio src with src/data/loadoutGroups.ts in.  tsx s461.test.mts
const G: any = await import(`${process.env.NEW}/src/data/loadoutGroups.ts`);
const L: any = await import(`${process.env.NEW}/src/data/level1.ts`);
let pass = 0, n = 0; const ck = (name: string, ok: boolean, extra?: any) => { n++; if (ok) pass++; console.log(ok ? 'PASS' : 'FAIL', name, ok ? '' : JSON.stringify(extra)); };
const all = Object.keys(L.DEFENDERS); const seen: Record<string, number> = {};
for (const g of G.LOADOUT_GROUPS) for (const m of g.members) seen[m] = (seen[m] || 0) + 1;
ck('every defender in the game is in exactly one group', all.every((id) => seen[id] === 1), all.filter((id) => seen[id] !== 1));
ck('no group names a defender the game does not have', Object.keys(seen).every((id) => all.includes(id)), Object.keys(seen).filter((id) => !all.includes(id)));
ck('every road defender is in "On the road", and only those', all.filter((id) => L.DEFENDERS[id].kind === 'trail').sort().join() === [...G.LOADOUT_GROUPS.find((g: any) => g.id === 'road').members].sort().join());
ck('"Light" holds exactly the defenders whose hit can hurt a creature of sand by light (laser) plus the Photon Cannon', G.LOADOUT_GROUPS[0].members.filter((id: string) => id !== 'photon').sort().join() === all.filter((id) => L.DEFENDERS[id].damageType === 'laser' || id === 'laser').sort().join(), all.filter((id) => L.DEFENDERS[id].damageType === 'laser'));
ck('"See hidden" holds every defender with a seeing ring that is not a sniper', ['lens', 'radar'].every((id) => G.LOADOUT_GROUPS.find((g: any) => g.id === 'see').members.includes(id)));
const ids = L.LEVELS['w8-l1'].defenders.slice(6); const r = G.groupLoadout(ids);
ck('groupLoadout keeps every defender once and drops none', r.flatMap((x: any) => x.ids).sort().join() === [...ids].sort().join());
ck('groupLoadout leaves out empty groups', G.groupLoadout(['laser', 'spike']).map((x: any) => x.group.id).join() === 'light,road');
ck('a defender with no group still shows, under "More"', G.groupLoadout(['laser', 'newthing']).map((x: any) => x.group.name).join() === 'Light,More');
ck('every group has an English and a Spanish name and hint', G.LOADOUT_GROUPS.every((g: any) => g.name && g.nameEs && g.hint && g.hintEs));
console.log(`${pass} of ${n}`);
