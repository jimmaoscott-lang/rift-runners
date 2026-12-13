// S-213 check. Usage from a Studio copy: NEW=<studio copy> node_modules/.bin/tsx s213.test.mts
const store: Record<string, string> = {};
(globalThis as any).localStorage = { getItem: (k: string) => store[k] ?? null, setItem: (k: string, v: string) => { store[k] = String(v); } };
const S: any = await import(`${process.env.NEW}/src/lib/shop.ts`);
const K: any = await import(`${process.env.NEW}/src/data/skins.ts`);
const L: any = await import(`${process.env.NEW}/src/data/level1.ts`);
import { existsSync } from 'node:fs';
let pass = 0, fail = 0;
const ok = (n: string, c: boolean, i = '') => { c ? pass++ : fail++; console.log(`${c ? 'PASS' : 'FAIL'} ${n} ${i}`); };
const end = (st: any, b: any, w: any) => S.recordBattleEnd(st, b, w);

// Catalog
ok('8 skins, 5 sold, 3 rare', K.SKINS.length === 8 && K.SKINS.filter((s: any) => s.price != null).length === 5 && K.SKINS.filter((s: any) => s.feat).length === 3);
ok('prices 60 60 60 60 100', K.SKINS.filter((s: any) => s.price).map((s: any) => s.price).join() === '60,60,60,60,100');
ok('every picture file exists', K.SKINS.filter((s: any) => s.picture).every((s: any) => existsSync(`${process.env.NEW}${s.picture}`)));
ok('every skin tower is a real tower', K.SKINS.every((s: any) => !!L.DEFENDERS[s.tower]));
ok('world 4 feat lists the 5 levels', K.RARE_FEATS.world4_expert.levels.every((id: string) => !!L.LEVELS[id]));

// Earning
let st = S.emptyShop();
let r = end(st, { levelId: 'w1-l2', difficulty: 'normal', win: true, words: 20, firstTry: 16 }, {});
ok('first Normal win at 80% = 20', r.award.total === 20 && S.cogLine(r.award) === '+20 cogs (15 Normal win, 5 read-right bonus)', S.cogLine(r.award));
st = r.state;
r = end(st, { levelId: 'w1-l2', difficulty: 'normal', win: true, words: 20, firstTry: 20 }, {});
ok('repeat win = 3, no bonus', r.award.total === 3 && r.award.repeat && S.cogLine(r.award) === '+3 cogs (repeat win)');
st = r.state;
r = end(st, { levelId: 'w1-l2', difficulty: 'expert', win: true, words: 30, firstTry: 27 }, {});
ok('first Expert win at 90% = 35', r.award.total === 35 && S.cogLine(r.award) === '+35 cogs (25 Expert win, 10 read-right bonus)');
st = r.state;
r = end(st, { levelId: 'w1-l3', difficulty: 'hard', win: true, words: 9, firstTry: 9 }, {});
ok('under 10 words: no bonus', r.award.total === 20 && S.cogLine(r.award) === '+20 cogs (20 Hard win)');
r = end(st, { levelId: 'w1-l3', difficulty: 'easy', win: true, words: 20, firstTry: 14 }, {});
ok('70% right: no bonus, full base', r.award.total === 10);
r = end(st, { levelId: 'w1-l3', difficulty: 'easy', win: true, words: 20, firstTry: 15 }, {});
ok('75% exactly: +5', r.award.total === 15);
r = end(st, { levelId: 'w1-l3', difficulty: 'normal', win: false, words: 40, firstTry: 40 }, {});
ok('loss pays nothing, counts words', r.award === null && r.state.cogs === st.cogs && r.state.wordsRead === st.wordsRead + 40);
r = end(st, { levelId: 'placement', difficulty: 'normal', win: true, words: 25, firstTry: 25 }, {});
ok('Basic Training pays nothing, counts words', r.award === null && r.state.cogs === st.cogs && r.state.wordsRead === st.wordsRead + 25);
ok('cogs total 58 after three paid wins', st.cogs === 58, String(st.cogs));

// Back pay
const oldWins = { 'w1-l1': { easy: 2, normal: 3 }, 'w2-l1': { hard: 1, expert: 0 }, placement: { normal: 3 } };
let bp = S.startShop(S.emptyShop(), oldWins);
ok('back pay = 10 + 15 + 20 = 45', bp.backPay === 45 && bp.state.cogs === 45 && bp.state.backPayDone);
let bp2 = S.startShop(bp.state, oldWins);
ok('back pay runs once', bp2.backPay === 0 && bp2.state.cogs === 45);
r = end(bp.state, { levelId: 'w1-l1', difficulty: 'normal', win: true, words: 20, firstTry: 20 }, oldWins);
ok('back-paid win counts as repeat later', r.award.repeat && r.award.total === 3);

// Rare feats
const w4 = { 'w4-l1': { expert: 1 }, 'w4-l2': { expert: 1 }, 'w4-l3': { expert: 1 }, 'w4-l4': { expert: 1 } };
const shadow = K.SKINS_BY_ID.tesla_riftshadow;
ok('progress text 4 of 5', S.featProgress(shadow, S.emptyShop(), w4).text === 'World 4 on Expert: 4 of 5');
r = end(S.emptyShop(), { levelId: 'w4-l5', difficulty: 'expert', win: true, words: 50, firstTry: 48 }, { ...w4, 'w4-l5': { expert: 1 } });
ok('5th World 4 Expert win earns Rift Shadow', r.earned.includes('tesla_riftshadow') && r.state.owned.includes('tesla_riftshadow'));
ok('banner text', S.rareBannerText('tesla_riftshadow') === 'Rare skin earned: Rift Shadow. Use it in the Skins shop.');
let many = { ...S.emptyShop(), wordsRead: 990 };
r = end(many, { levelId: 'w1-l2', difficulty: 'normal', win: false, words: 12, firstTry: 3 }, {});
ok('1,000 words earns Runeforged (no art: no banner)', r.earned.includes('archer_runeforged') && S.shownRareBanners(r.earned).length === 0);
ok('words progress text', S.featProgress(K.SKINS_BY_ID.archer_runeforged, many, {}).text === 'Words read: 990 of 1,000');
bp = S.startShop(S.emptyShop(), { 'w2-l5': { expert: 1 } });
ok('old Furnace Expert win earns Warden\'s Iron at start', bp.earned.includes('ember_wardensiron'));

// Buying and using
let s = { ...S.emptyShop(), cogs: 48 };
const glacier = K.SKINS_BY_ID.tesla_glacier;
ok('short by 12', S.cardButtonText(S.cardButton(s, 'tesla', glacier)) === 'Need 12 more cogs');
ok('buy blocked when short', S.buySkin(s, 'tesla_glacier') === null);
s = { ...s, cogs: 70 };
ok('buy question', S.buyQuestion(glacier) === 'Buy Glacier for 60 cogs?');
s = S.buySkin(s, 'tesla_glacier');
ok('buy takes 60', s.cogs === 10 && s.owned.includes('tesla_glacier'));
ok('cannot buy twice', S.buySkin({ ...s, cogs: 999 }, 'tesla_glacier') === null);
ok('rare cannot be bought', S.buySkin({ ...s, cogs: 999 }, 'tesla_riftshadow') === null);
ok('owned card says Use', S.cardButtonText(S.cardButton(s, 'tesla', glacier)) === 'Use');
ok('Standard in use before equip', S.cardButton(s, 'tesla', null).kind === 'in_use');
s = S.equipSkin(s, 'tesla', 'tesla_glacier');
ok('equip shows In use, Standard says Use', S.cardButton(s, 'tesla', glacier).kind === 'in_use' && S.cardButton(s, 'tesla', null).kind === 'use');
ok('battle picture is the skin', S.towerSkinPicture(s, 'tesla', { shopOn: true, teacherTryAny: false }) === glacier.picture);
ok('shop off: Standard picture', S.towerSkinPicture(s, 'tesla', { shopOn: false, teacherTryAny: false }) === null);
ok('wrong tower refused', S.equipSkin(s, 'rail', 'tesla_glacier') === null);
ok('unowned refused', S.equipSkin(s, 'rail', 'rail_gold') === null);
let t = S.equipSkin(s, 'rail', 'rail_gold', true);
ok('Try any skin equips unowned', t && S.towerSkinPicture(t, 'rail', { shopOn: true, teacherTryAny: true }) === K.SKINS_BY_ID.rail_gold.picture);
ok('tried skin hides when Try any is off', S.towerSkinPicture(t, 'rail', { shopOn: true, teacherTryAny: false }) === null && S.cardButton(t, 'rail', null).kind === 'in_use');
ok('rare without art cannot be used', S.equipSkin({ ...s, owned: ['ember_wardensiron'] }, 'ember', 'ember_wardensiron') === null);
s = S.equipSkin(s, 'tesla', null);
ok('back to Standard', !s.equipped.tesla);

// Shop sections
ok('World 1 only: no tower sections (Golem has Abyssal)', S.shopTowers(['w1-l1']).join() === 'golem', S.shopTowers(['w1-l1']).join());
const all = S.shopTowers(L.LEVEL_ORDER);
ok('all levels: golem tesla rail flame', ['golem', 'tesla', 'rail', 'flame'].every((x) => all.includes(x)) && all.length === 4, all.join());
ok('hidden art-less skins', S.skinsForTower('archer').length === 0 && S.skinsForTower('rail').length === 2);
ok('speech: sold', S.cardSpeech(glacier, s, {}) === 'Glacier. 60 cogs.');
ok('speech: rare', S.cardSpeech(shadow, s, w4) === 'Rift Shadow. Rare. Win every World 4 level on Expert, boss included. World 4 on Expert: 4 of 5.', S.cardSpeech(shadow, s, w4));

// Saving
S.saveShop(s);
ok('save and load round trip', JSON.stringify(S.loadShop()) === JSON.stringify(s));
store[S.SHOP_STORAGE_KEY] = '{broken';
ok('damaged save loads empty', S.loadShop().cogs === 0);
const junk = S.parseShop({ cogs: -5, owned: ['tesla_glacier', 'nope'], equipped: { rail: 'tesla_glacier', tesla: 'tesla_glacier' }, wordsRead: 'x', rareEarned: ['archer_runeforged'] });
ok('bad fields dropped', junk.cogs === 0 && junk.owned.join() === 'tesla_glacier,archer_runeforged' && !junk.equipped.rail && junk.equipped.tesla === 'tesla_glacier' && junk.wordsRead === 0);
ok('separate key from progress', S.SHOP_STORAGE_KEY === 'rift_runners_shop_v1');

console.log(`\n${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
