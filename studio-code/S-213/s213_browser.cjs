const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  let pass = 0, fail = 0;
  const ok = (n, c, i = '') => { c ? pass++ : fail++; console.log(`${c ? 'PASS' : 'FAIL'} ${n} ${i}`); };
  for (const [w, h] of [[1366, 768], [1093, 614]]) {
    const p = await b.newPage({ viewport: { width: w, height: h } });
    const errs = [];
    p.on('console', (m) => { if (m.type() === 'error' && !/speech|worker|fonts|favicon|Failed to load resource/i.test(m.text())) errs.push(m.text()); });
    p.on('response', (r) => { if (r.status() >= 400 && !/api\/speech/.test(r.url())) errs.push(`${r.status()} ${r.url()}`); });
    p.on('pageerror', (e) => errs.push(String(e)));
    await p.goto('http://localhost:8765/rift-runners-studio/');
    await p.waitForTimeout(2500);
    let shop = await p.evaluate(() => JSON.parse(localStorage.getItem('rift_runners_shop_v1') || 'null'));
    ok(`${w}: fresh device shop saved, 0 cogs, back pay done`, shop && shop.cogs === 0 && shop.backPayDone);
    // Old save with wins, no shop yet: back pay on next load.
    await p.evaluate(() => {
      const k = 'rift_runners_gemini_w1l1_v1';
      const prog = JSON.parse(localStorage.getItem(k) || '{}');
      prog.levelDifficultyStars = { 'w1-l1': { easy: 2, normal: 3 }, 'w2-l5': { expert: 1 } };
      localStorage.setItem(k, JSON.stringify(prog));
      localStorage.removeItem('rift_runners_shop_v1');
    });
    await p.reload(); await p.waitForTimeout(2500);
    shop = await p.evaluate(() => JSON.parse(localStorage.getItem('rift_runners_shop_v1') || 'null'));
    ok(`${w}: back pay 10+15+25 = 50`, shop && shop.cogs === 50, JSON.stringify(shop && shop.cogs));
    ok(`${w}: Warden's Iron earned from old Furnace Expert win`, shop && shop.rareEarned.includes('ember_wardensiron'));
    const body = await p.innerText('body');
    ok(`${w}: old save without skinShop: title screen loads`, /World 1/.test(body));
    ok(`${w}: no console errors`, errs.length === 0, errs.slice(0, 2).join(' | '));
    await p.close();
  }
  await b.close();
  console.log(`${pass} passed, ${fail} failed`);
})();
