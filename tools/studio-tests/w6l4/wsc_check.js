// W6-L4 (Dec 21): the listening page with both sound files (words and words2) served from a local Studio clone.
// Usage: STUDIO=/path/to/rift-runners-studio SHOTS=/dir node wsc_check.js
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const RR = '/home/user/rift-runners', ST = (process.env.STUDIO || '/home/user/rift-runners-studio') + '/public/assets/audio/';
(async () => {
  const b = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] });
  for (const [w, h] of [[1366, 768], [1093, 614]]) {
    const pg = await b.newPage({ viewport: { width: w, height: h } });
    const errs = []; pg.on('pageerror', e => errs.push(String(e))); pg.on('console', m => m.type() === 'error' && errs.push(m.text()));
    await pg.route('https://jimmaoscott-lang.github.io/rift-runners-studio/assets/audio/*/*', r => {
      const u = new URL(r.request().url()).pathname.split('/'), f = u.pop(), d = u.pop(); r.fulfill({ body: fs.readFileSync(ST + d + '/' + f), contentType: f.endsWith('.json') ? 'application/json' : 'audio/mpeg' });
    });
    await pg.goto('file://' + RR + '/word-sound-check.html');
    await pg.waitForFunction(() => /Ready/.test(document.getElementById('status').textContent), null, { timeout: 120000 });
    await pg.check('#chgOnly');
    const chg = await pg.$$eval('.clip.changed', es => [...new Set(es.map(e => e.dataset.w))].sort());
    const rows = await pg.$$eval('.clip', es => es.length);
    const empty = await pg.$$eval('.clip', es => es.map(e => e.dataset.w)).then(a => a.includes('hornet') && a.includes('silo'));
    const sections = await pg.$$eval('h2', es => es.map(e => e.textContent).slice(0, 3));
    console.log(`${w}x${h} changed ${chg.length}: ${chg.join(' ')}\n clips shown ${rows}; hornet and silo shown: ${empty}\n top sections: ${sections.join(' | ')}\n console errors: ${errs.length} ${errs.join(';')}`);
    await pg.screenshot({ path: `${process.env.SHOTS || '/tmp'}/wsc_${w}.png` });
    await pg.close();
  }
  await b.close();
})();
