// S-148 unit checks: SRC=/path/to/studio/src tsx s148_unit.mts
const M: any = await import(process.env.SRC + '/lib/crystalLimit.ts');
let ok = 0, bad = 0; const t = (n: string, c: boolean) => { c ? ok++ : bad++; console.log((c ? 'PASS ' : 'FAIL ') + n); };
let called = 0; const yes = () => { called++; return true; }; const no = () => false;
t('999 is open, and the map scan is not run', M.forgeCrystalState(999, yes) === 'open' && called === 0);
t('1000 with things to buy is full', M.forgeCrystalState(1000, yes) === 'full');
t('1050 (lock bonus past the limit) is full', M.forgeCrystalState(1050, yes) === 'full');
t('1000 with nothing to buy is noPay', M.forgeCrystalState(1000, no) === 'noPay');
t('open pays in full', M.forgeWordPay(18, 'open') === 18);
t('full pays in full (a word already being read finishes)', M.forgeWordPay(25, 'full') === 25);
t('noPay pays 0', M.forgeWordPay(18, 'noPay') === 0);
t('limit is 1000', M.CRYSTAL_LIMIT === 1000);
t('message text', M.CRYSTALS_FULL_MESSAGE === 'Crystals full! Build or upgrade to earn more.');
console.log(`${ok} passed, ${bad} failed`);
