"""S-260 (six weapon cards fit) and S-252 (scout card Got it stays on screen), headless. Usage: python3 -I s252_260_check.py PORT
Bar: Obsidian Hall at 1920, 1536, 1440, 1366 and 1093 wide, long saved kill totals, Spanish names off and on: the bar's
scrollWidth equals its clientWidth and all six cards are inside the bar. Scout card: miss the question at 1366 x 768 and
1093 x 614 with Spanish on; the Got it button must be inside the visible card and the window."""
import asyncio, sys, os, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from playwright.async_api import async_playwright
import w3l2_open as W
W.URL = f"http://localhost:{sys.argv[1]}/rift-runners-studio/"
STUDIO = os.environ.get('STUDIO', '/home/user/jimmaoscott-lang/rift-runners-studio')
OUT = os.environ.get('SHOTS', '/home/claude/tests/shots'); os.makedirs(OUT, exist_ok=True)
R = []
def ck(n, ok, d=""): R.append((n, bool(ok))); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:300] if d else ""))
TOT = "(() => { const k = '%s'; const d = JSON.parse(localStorage.getItem(k) || '{}'); const big = {}; for (const t of ['archer','spike','golem','frost','ember','tesla','rail','gravity','acid','foam','lens','flak','flame','harpoon','laser','mortar','fog','cryo','rocket','prism']) big[t] = 123456; d.progress = Object.assign({}, d.progress, { weaponTotals: { killsByWeapon: big, supportByWeapon: big } }); d.weaponTotals = { killsByWeapon: big, supportByWeapon: big }; localStorage.setItem(k, JSON.stringify(d)); })();" % W.KEY
BAR = """() => { const bar = document.querySelector('[data-tut="defender-bar"]'); const br = bar.getBoundingClientRect();
  const cards = [...bar.children].map(c => c.getBoundingClientRect()); return { n: cards.length, sw: bar.scrollWidth, cw: bar.clientWidth,
  inside: cards.every(c => c.left >= br.left - 1 && c.right <= br.right + 1 && c.width > 60), minW: Math.round(Math.min(...cards.map(c => c.width))),
  text: bar.innerText.replace(/\\s+/g, ' ').slice(0, 160), page: document.documentElement.scrollWidth > innerWidth }; }"""
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    for es in (False, True):
      for wd, ht in ((1920, 1080), (1536, 864), (1440, 900), (1366, 768), (1093, 614)):
        pg = await W.open_level(b, wd, ht, world=5, level=3, diff='Normal', extra_settings=({'spanishCaptions': True} if es else None), init_script=TOT)
        await pg.wait_for_timeout(700)
        r = await pg.evaluate(BAR)
        ck(f"bar fits at {wd} wide, Spanish {'on' if es else 'off'}: six cards, no sideways scroll", r['n'] == 6 and r['sw'] <= r['cw'] + 1 and r['inside'] and not r['page'], r)
        if wd in (1536, 1093): await pg.screenshot(path=f"{OUT}/s260_bar_{wd}_{'es' if es else 'en'}.png")
        await pg.context.close()
    src = open(os.path.join(STUDIO, 'src/data/scoutReports.ts'), encoding='utf-8').read()
    for wd, ht in ((1366, 768), (1093, 614)):
      pg = await W.open_level(b, wd, ht, world=5, level=3, diff='Normal', extra_settings={'spanishCaptions': True})
      await pg.wait_for_timeout(700)
      await pg.evaluate("() => { const e = window.__eng; e.defenders = []; e.creatures = []; e.spawnQueue = []; e.wave = 2; e.phase = 'between'; e.crystals = 640; }")
      await pg.wait_for_timeout(900)
      card = pg.locator('[data-testid="scout-report-card"]')
      ck(f"{wd}: a scout report card opens before Wave 3", await card.count() == 1)
      await pg.click('[data-testid="scout-report-ready"]'); await pg.wait_for_timeout(300)
      ans = re.search(r"w5t03.*?answer: '(\w+)'", src, re.S).group(1)
      wrong = await pg.evaluate("(a) => { const b = [...document.querySelectorAll('[data-testid^=\"scout-report-choice-\"]')].find(x => !x.dataset.testid.endsWith('-' + a)); b.click(); return b.dataset.testid; }", ans)
      await pg.wait_for_timeout(1200)
      g = await pg.evaluate("""() => { const b = document.querySelector('[data-testid="scout-report-got-it"]'); if (!b) return null; const r = b.getBoundingClientRect(); const c = document.querySelector('[data-testid="scout-report-card"]').getBoundingClientRect();
        const top = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2); return { top: Math.round(r.top), bottom: Math.round(r.bottom), cardBottom: Math.round(c.bottom), winH: innerHeight, hit: !!top && (top === b || b.contains(top)) }; }""")
      await pg.screenshot(path=f"{OUT}/s252_gotit_{wd}.png")
      ck(f"{wd}: after a miss ({wrong}) Got it is inside the card and the window and can be tapped", g and g['bottom'] <= g['winH'] and g['bottom'] <= g['cardBottom'] + 1 and g['hit'], g)
      if g:
        await pg.click('[data-testid="scout-report-got-it"]'); await pg.wait_for_timeout(600)
        ck(f"{wd}: Got it closes the card", await card.count() == 0)
      errs = [x for x in pg._errs if 'speech' not in x.lower() and 'worker' not in x.lower() and 'Failed to load resource' not in x]
      ck(f"{wd}: console clean", not errs, errs[:3])
      await pg.context.close()
    await b.close()
  bad = [n for n, ok in R if not ok]; print(f"{len(R) - len(bad)} of {len(R)} passed"); sys.exit(1 if bad else 0)
asyncio.run(main())
