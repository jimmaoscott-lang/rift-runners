const L: any = await import(`${process.env.ROOT}/src/data/level1.ts`);
for (const id of ['w5-l1','w5-l2','w5-l3','w5-l4','w5-l5']) { const l = L.LEVELS[id]; console.log(id, 'real', l.realWords.length, 'runes', l.runes.length, 'runeRate', l.runeRate, 'health', JSON.stringify(l.balance), 'waveEvery', l.waveEvery); }
