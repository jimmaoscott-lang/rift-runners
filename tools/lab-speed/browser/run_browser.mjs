// Serves OUTDIR on a local port, opens it in headless Chromium (Playwright) and calls window.runTest.
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path';
import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');
const [dir, configJson, workers, repeats] = process.argv.slice(2);
const server = http.createServer((req, res) => {
  const f = path.join(dir, req.url === '/' ? 'index.html' : req.url.split('?')[0]);
  if (!fs.existsSync(f)) { res.writeHead(404); res.end(); return; }
  res.writeHead(200, { 'content-type': f.endsWith('.js') ? 'text/javascript' : 'text/html' }); res.end(fs.readFileSync(f));
}).listen(0);
const port = server.address().port;
const browser = await chromium.launch();
const page = await browser.newPage();
page.on('console', (m) => console.error('console:', m.text()));
page.on('pageerror', (e) => console.error('pageerror:', e.message));
await page.goto(`http://127.0.0.1:${port}/`);
for (let i = 0; i < Number(repeats || 1); i++) {
  const r = await page.evaluate(([c, w]) => window.runTest(JSON.parse(c), Number(w)), [configJson, workers]);
  console.log(JSON.stringify({ workers: Number(workers), ...r }));
}
await browser.close(); server.close();
