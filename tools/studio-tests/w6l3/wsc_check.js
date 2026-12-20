const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const RR = '/home/user/rift-runners', ST = '/home/user/jimmaoscott-lang/rift-runners-studio/public/assets/audio/words/';
(async () => {
  const b = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] });
  for (const [w, h] of [[1366, 768], [1093, 614]]) {
    const pg = await b.newPage({ viewport: { width: w, height: h } });
    const errs = []; pg.on('pageerror', e => errs.push(String(e))); pg.on('console', m => m.type() === 'error' && errs.push(m.text()));
    await pg.route('https://jimmaoscott-lang.github.io/rift-runners-studio/assets/audio/words/*', r => {
      const f = path.basename(new URL(r.request().url()).pathname); r.fulfill({ body: fs.readFileSync(ST + f), contentType: f.endsWith('.json') ? 'application/json' : 'audio/mpeg' });
    });
    await pg.goto('file://' + RR + '/word-sound-check.html');
    await pg.waitForFunction(() => /Ready/.test(document.getElementById('status').textContent), null, { timeout: 120000 });
    await pg.check('#chgOnly');
    const chg = await pg.$$eval('.clip.changed', es => [...new Set(es.map(e => e.dataset.w))].sort());
    const rows = await pg.$$eval('.clip', es => es.length);
    const empty = await pg.$$eval('.clip', es => es.map(e => e.dataset.w)).then(a => a.includes('emply') && !a.includes('embty'));
    const sections = await pg.$$eval('h2', es => es.map(e => e.textContent).slice(0, 3));
    console.log(`${w}x${h} changed ${chg.length}: ${chg.join(' ')}\n clips shown ${rows}; emply shown, embty gone: ${empty}\n top sections: ${sections.join(' | ')}\n console errors: ${errs.length} ${errs.join(';')}`);
    await pg.screenshot({ path: `/tmp/claude-0/s/485909760852/scratchpad/wsc_${w}.png` });
    await pg.close();
  }
  await b.close();
})();
