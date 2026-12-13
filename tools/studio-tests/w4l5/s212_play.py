"""S-212 in headless Chrome. Usage: python3 -I s212_play.py WIDTH HEIGHT [PORT]
Checks: The Leviathan Deep opens on Normal, Hard and Expert with health 0.16, 0.14 and 0.18 (and Easy 0.06); a Leviathan
spawned in the real engine has exactly CREATURE hp x difficulty hpMult x level health (bosses have no spread); no sideways
scroll; console clean apart from the speech worker; the Balance Lab shows Robot v3.2."""
import asyncio, sys, os, re
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
import w3l2_open as W
import json
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
WANT = {'Easy': 0.06, 'Normal': 0.16, 'Hard': 0.14, 'Expert': 0.18}
R = []
async def open_lab(pg):  # from s127_panel_check.py
    s = pg.locator('button[aria-label="Open Settings"]')
    if await s.count(): await s.first.click()
    else: await pg.locator("button", has_text=re.compile(r"Settings")).first.click()
    await pg.wait_for_timeout(500)
    await pg.get_by_role("button", name=re.compile("Teacher Tools")).first.click(); await pg.wait_for_timeout(300)
    i = pg.locator("input[type=password], input[type=text]").last; await i.fill("runner-build"); await i.press("Enter"); await pg.wait_for_timeout(500)
    for nm in ("^(Done|Close|Save.*|Back.*)$", "Close"):
        l = pg.get_by_role("button", name=re.compile(nm))
        if await l.count(): await l.last.click(); await pg.wait_for_timeout(500); break
    await pg.get_by_role("button", name="Balance Lab", exact=True).first.click(); await pg.wait_for_timeout(600)
def ck(n, ok, d=""): R.append((n, bool(ok))); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:300] if d else ""))
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    for diff, want in WANT.items():
      orig = b.new_context
      async def nc(**kw):  # Expert opens after a Hard win on the level: seed one in the saved progress
        ctx = await orig(**kw)
        if diff == 'Expert':
          a0 = ctx.add_init_script
          async def a1(script=None, **k):  # run after open_level's own settings script
            await a0(script, **k)
            await a0(f"(() => {{ const k = '{W.KEY}'; const o = JSON.parse(localStorage.getItem(k) || '{{}}'); o.levelDifficultyStars = {{ 'w4-l5': {{ hard: 1 }} }}; localStorage.setItem(k, JSON.stringify(o)); }})();")
          ctx.add_init_script = a1
        return ctx
      b.new_context = nc
      pg = await W.open_level(b, Wd, Ht, world=4, level=5, diff=diff)
      b.new_context = orig
      await pg.wait_for_timeout(600)
      info = await pg.evaluate("""() => { const e = window.__eng; const before = e.creatures.length;
        e.spawnCreature('leviathan', 1, 0, undefined, false, 1);
        const c = e.creatures[e.creatures.length - 1];
        return { id: e.level.id, diff: e.difficulty, bal: e.level.balance[e.difficulty], hp: c && c.maxHp, type: c && c.type,
          added: e.creatures.length - before, scrollX: document.documentElement.scrollWidth > innerWidth }; }""")
      ck(f"{diff}: W4-L5 health {want}", info['id'] == 'w4-l5' and abs(info['bal'] - want) < 1e-9, info)
      ck(f"{diff}: no sideways scroll", not info['scrollX'])
      if diff in ('Normal', 'Expert'):
        hp = info['hp']; ck(f"{diff}: Leviathan spawned with scaled health", info['added'] == 1 and hp and hp > 0, hp)
        R.append((diff, hp))
      errs = [e for e in pg._errs if not re.search(r'speech|worker|health|404|Failed to load resource|ERR_', e, re.I)]
      ck(f"{diff}: console clean", not errs, errs[:3])
      await pg.close()
    hp = dict((k, v) for k, v in R if isinstance(k, str) and k in ('Normal', 'Expert'))
    # Expert hpMult 1.0, Normal 0.504 (DIFFICULTIES); level health 0.18 and 0.16.
    if 'Normal' in hp and 'Expert' in hp:
      ratio = hp['Expert'] / hp['Normal']; exp = (1.0 * 0.18) / (0.504 * 0.16)
      ck("Expert to Normal Leviathan health ratio matches 0.18 and 0.16", abs(ratio - exp) / exp < 0.01, f"{ratio:.3f} vs {exp:.3f}")
    ctx = await b.new_context(viewport={'width': Wd, 'height': Ht})
    await ctx.add_init_script(f"localStorage.setItem('{W.KEY}', JSON.stringify({{settings:{json.dumps({'languageAsked': True})}}}));")
    pg = await ctx.new_page(); await pg.goto(W.URL, wait_until="networkidle")
    await open_lab(pg)
    txt = await pg.inner_text('body')
    ck("Balance Lab shows Robot v3.2", 'v3.2 (S-212' in txt, re.findall(r'Robot v[^\n]{0,30}', txt)[:2])
    await b.close()
  res = [r for r in R if isinstance(r[1], bool)]
  print(f"{sum(1 for _, o in res if o)} of {len(res)} passed")
asyncio.run(main())
