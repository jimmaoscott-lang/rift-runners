"""S-214 and S-215 in headless Chrome. Usage: python3 -I s214_215_shop.py WIDTH HEIGHT
Serve dist under /rift-runners-studio/ on port 8765 first.
A: the Skins shop screen (button, cogs, sections, buy, use, short, rare progress, speaker, no sideways scroll, survives reload).
B: Glacier equipped shows on a placed Tesla Spire in battle; a forced Normal win shows "+15 cogs (15 Normal win)".
C: a loss shows no cog line; a repeat win shows "+3 cogs (repeat win)".
D: rare banner when the last World 4 level is won on Expert.
E: Teacher setting Skin shop off: no Skins button, no skin in battle, no cog line, cogs still saved."""
import asyncio, sys, os, re, json
from playwright.async_api import async_playwright
URL = "http://localhost:8765/rift-runners-studio/"
KEY = 'rift_runners_gemini_w1l1_v1'
SHOP = 'rift_runners_shop_v1'
OUT = "/home/claude/tests"
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
R = []
def ck(n, ok, d=""):
  R.append(bool(ok)); print(("PASS " if ok else "FAIL ") + f"{Wd}: " + n + ("  " + str(d)[:300] if d else ""))

FIND = r"""() => {
  window.__eng = null;
  const seen = new Set();
  for (const el of document.querySelectorAll('*')) {
    const k = Object.keys(el).find(k => k.startsWith('__reactFiber'));
    if (!k) continue;
    let f = el[k];
    while (f) {
      let h = f.memoizedState, n = 0;
      while (h && n < 300) {
        const v = h.memoizedState; const c = v && v.current;
        if (c && typeof c === 'object' && typeof c.acceptVictoryAndFinish === 'function' && !c.disposed) { window.__eng = c; return true; }
        h = h.next; n++;
      }
      if (seen.has(f)) break; seen.add(f); f = f.return;
    }
  }
  return false;
}"""

async def new_ctx(b, progress, shop):
  ctx = await b.new_context(viewport={"width": Wd, "height": Ht})
  # Seed once per context (not on every reload), so reloads keep what the game saved.
  await ctx.add_init_script(f"""if (!localStorage.getItem('__seeded')) {{
    localStorage.setItem('{KEY}', {json.dumps(json.dumps(progress))});
    localStorage.setItem('{KEY}_runes_speak_v2','1');
    localStorage.setItem('{SHOP}', {json.dumps(json.dumps(shop))});
    if (!localStorage.getItem('rift_runners_report_v1')) localStorage.setItem('rift_runners_report_v1', '{{"asked":true}}');
    localStorage.setItem('__seeded','1'); }}""")
  pg = await ctx.new_page(); pg._errs = []
  pg.on("console", lambda m: pg._errs.append(m.text) if m.type == "error" and not re.search(r"speech|worker|Failed to load resource", m.text, re.I) else None)
  pg.on("pageerror", lambda e: pg._errs.append(str(e)))
  pg.on("response", lambda r: pg._errs.append(f"{r.status} {r.url}") if r.status >= 400 and 'speech' not in r.url and '/tts-cache/' not in r.url else None)
  await pg.goto(URL, wait_until="networkidle")
  await pg.wait_for_timeout(800)
  return pg

async def shop_state(pg):
  return await pg.evaluate(f"() => JSON.parse(localStorage.getItem('{SHOP}') || 'null')")

async def card_button(pg, key):
  return await pg.evaluate("""(k) => { const c = document.querySelector(`[data-testid="skin-card-${k}"]`); if (!c) return null;
    const bs = [...c.querySelectorAll('button')].filter(b => !(b.getAttribute('aria-label')||'').match(/read|hear|listen|speak/i));
    return bs.length ? bs[bs.length-1].innerText.replace(/\\s+/g,' ').trim() : null; }""", key)

async def click_card_button(pg, key):
  await pg.evaluate("""(k) => { const c = document.querySelector(`[data-testid="skin-card-${k}"]`);
    const bs = [...c.querySelectorAll('button')].filter(b => !(b.getAttribute('aria-label')||'').match(/read|hear|listen|speak/i));
    bs[bs.length-1].click(); }""", key)
  await pg.wait_for_timeout(300)

async def start_battle(pg, world, level, diff):
  await pg.get_by_role("button", name=f"World {world}:", exact=False).first.click(); await pg.wait_for_timeout(300)
  await pg.evaluate("(n)=>{const b=[...document.querySelectorAll('button')].find(e=>e.offsetParent && (e.innerText.trim().startsWith(n+' ')||e.innerText.trim().startsWith(n+'\\n'))); if(b) b.click();}", str(level))
  await pg.wait_for_timeout(300)
  await pg.get_by_role("button", name=re.compile("^" + diff + "\\b")).first.click()
  await pg.get_by_role("button", name="Jump Straight to Battle").click()
  for _ in range(40):
    await pg.wait_for_timeout(400)
    for name in ["Yes, skip", "Skip tutorial", "Skip", "Start Battle", "Start", "Begin", "Ready", "Deploy", "Let's Go"]:
      l = pg.get_by_role("button", name=name, exact=True)
      try:
        if await l.count() and await l.first.is_visible(): await l.first.click(); break
      except Exception: pass
    if await pg.evaluate(FIND):
      if await pg.evaluate("()=>window.__eng.level.id"): break
  await pg.wait_for_timeout(1500)  # skin pictures load

async def end_battle(pg, win):
  await pg.evaluate("(w) => { const e = window.__eng; e.creatures.forEach(c => { c.alive = false; }); e.finishBattle(w, false); }", win)
  for _ in range(6):
    await pg.wait_for_timeout(400)
    ok = pg.get_by_role("button", name="OK", exact=True)
    if await ok.count() and await ok.first.is_visible(): await ok.first.click()
  await pg.wait_for_timeout(1500)

async def cog_lines(pg):
  return await pg.evaluate("() => [...document.querySelectorAll('[data-testid=battle-cog-line]')].filter(e=>e.offsetParent).map(e=>e.innerText.trim())")

async def back_to_title(pg, seen=None):
  for _ in range(10):
    if await pg.get_by_role("button", name="Jump Straight to Battle").count():
      if await pg.get_by_role("button", name="Jump Straight to Battle").first.is_visible(): return True
    if seen is not None:
      seen.append(await pg.evaluate("() => [...document.querySelectorAll('[data-testid=battle-cog-line]')].filter(e=>e.offsetParent).map(e=>e.innerText.trim())"))
    for name in ["Next", "Continue", "Back to Title", "Title", "Main Menu", "Back to title", "Done", "Close", "OK", "Return to Title"]:
      l = pg.get_by_role("button", name=name, exact=True)
      try:
        if await l.count() and await l.first.is_visible(): await l.first.click(); break
      except Exception: pass
    await pg.wait_for_timeout(600)
  print("buttons:", await pg.evaluate("() => [...document.querySelectorAll('button')].filter(e=>e.offsetParent).map(e=>(e.innerText.trim()||e.getAttribute('aria-label')||'').replace(/\\s+/g,' '))"))
  return False

async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch()
    base = {"settings": {"unlockAllLevels": True, "languageAsked": True}}
    # ---------- A: shop screen ----------
    pg = await new_ctx(b, base, {"v": 1, "cogs": 130, "backPayDone": True, "paidWins": [], "owned": [], "equipped": {}})
    btn = pg.get_by_role("button", name="Skins", exact=True)
    ck("A title screen has a Skins button", await btn.count() and await btn.first.is_visible())
    await btn.first.click(); await pg.wait_for_timeout(800)
    bal = await pg.evaluate("() => document.querySelector('[data-testid=shop-cogs-balance]')?.innerText")
    ck("A shop shows 130 cogs", bal and '130' in bal, bal)
    keys = await pg.evaluate("() => [...document.querySelectorAll('[data-testid^=skin-card-]')].map(e=>e.dataset.testid.slice(10))")
    ck("A cards: Standard plus Glacier, Rift Shadow, Royal Gold, no Warden's Iron (no art)",
       'tesla_glacier' in keys and 'tesla_riftshadow' in keys and 'rail_gold' in keys and 'ember_wardensiron' not in keys and any('standard' in k or k.endswith('tesla') for k in keys), keys)
    body = await pg.inner_text("body")
    ck("A section heading Tesla Spire", 'Tesla Spire' in body)
    ck("A 'More skins open as you meet new towers.'", 'More skins open as you meet new towers.' in body)
    ck("A Glacier says Buy", await card_button(pg, 'tesla_glacier') == 'Buy', await card_button(pg, 'tesla_glacier'))
    ck("A Royal Gold (100) says Buy with 130 cogs", await card_button(pg, 'rail_gold') == 'Buy', await card_button(pg, 'rail_gold'))
    rs = await pg.evaluate("() => document.querySelector('[data-testid=skin-card-tesla_riftshadow]').innerText.replace(/\\s+/g,' ')")
    ck("A Rift Shadow: Rare and World 4 on Expert: 0 of 5", 'Rare' in rs and 'World 4 on Expert: 0 of 5' in rs, rs)
    imgs = await pg.evaluate("() => [...document.querySelectorAll('[role=dialog] img')].map(i=>[i.getAttribute('src'), i.complete && i.naturalWidth>0])")
    ck("A every card picture loads", imgs and all(x[1] for x in imgs), [x for x in imgs if not x[1]][:3])
    sw = await pg.evaluate("() => ({d: document.documentElement.scrollWidth, w: window.innerWidth})")
    ck("A no sideways scroll", sw['d'] <= sw['w'], sw)
    await pg.screenshot(path=f"{OUT}/s214_shop_{Wd}.png")
    await click_card_button(pg, 'tesla_glacier')
    dlg = await pg.inner_text("body")
    ck("A Buy asks 'Buy Glacier for 60 cogs?'", 'Buy Glacier for 60 cogs?' in dlg)
    await pg.screenshot(path=f"{OUT}/s214_buy_{Wd}.png")
    await pg.get_by_role("button", name="Yes", exact=True).first.click(); await pg.wait_for_timeout(500)
    bal = await pg.evaluate("() => document.querySelector('[data-testid=shop-cogs-balance]')?.innerText")
    ck("A Yes takes 60 cogs (70 left)", bal and '70' in bal, bal)
    ck("A Glacier now says Use", await card_button(pg, 'tesla_glacier') == 'Use', await card_button(pg, 'tesla_glacier'))
    ck("A after buying, Royal Gold says Need 30 more cogs", (await card_button(pg, 'rail_gold') or '').startswith('Need 30 more cogs'), await card_button(pg, 'rail_gold'))
    await click_card_button(pg, 'tesla_glacier')
    ck("A Use turns to In use", await card_button(pg, 'tesla_glacier') == 'In use', await card_button(pg, 'tesla_glacier'))
    spk = await pg.evaluate("() => { const c = document.querySelector('[data-testid=skin-card-tesla_glacier]'); const s = [...c.querySelectorAll('button')].find(b => (b.getAttribute('aria-label')||'').match(/read|hear|listen|speak/i)); if (!s) return false; s.click(); return s.getAttribute('aria-label'); }")
    await pg.wait_for_timeout(500)
    ck("A card has a speaker button (clicked, no error)", bool(spk), spk)
    await pg.reload(wait_until="networkidle"); await pg.wait_for_timeout(800)
    st = await shop_state(pg)
    ck("A after reload: 70 cogs, Glacier owned and in use", st['cogs'] == 70 and 'tesla_glacier' in st['owned'] and st['equipped'].get('tesla') == 'tesla_glacier', st)
    await pg.get_by_role("button", name="Skins", exact=True).first.click(); await pg.wait_for_timeout(600)
    ck("A after reload the card still says In use", await card_button(pg, 'tesla_glacier') == 'In use')
    await pg.keyboard.press("Escape"); await pg.wait_for_timeout(400)
    ck("A Escape closes the shop", await pg.get_by_role("button", name="Jump Straight to Battle").first.is_visible())
    # ---------- B: Glacier in battle, first Normal win ----------
    await start_battle(pg, 4, 5, 'Normal')
    sk = await pg.evaluate("() => { const e = window.__eng; const t = e.towerSkinSprites || {}; return Object.fromEntries(Object.entries(t).map(([k,v]) => [k, (v && (v.img?.src || v.src || v.canvas?.width || true))])); }")
    ck("B battle loaded the Glacier picture for Tesla only", list(sk.keys()) == ['tesla'], sk)
    placed = await pg.evaluate("""() => { const e = window.__eng; e.crystals = 99999; const a = e.level.anchorPos || {x: 600, y: 350};
      const pad = { id: 'test-tesla', kind: 'ground', x: 640, y: 300, s: 0, def: null }; e.pads.push(pad);
      e.placeDefender(pad, 'tesla'); return !!e.defenders.find(d => d.type === 'tesla'); }""")
    ck("B a Tesla Spire placed", placed)
    await pg.wait_for_timeout(600)
    await pg.screenshot(path=f"{OUT}/s215_tesla_{Wd}.png")
    await end_battle(pg, True)
    lines = await cog_lines(pg)
    ck("B first Normal win: '+15 cogs (15 Normal win)'", lines == ['+15 cogs (15 Normal win)'], lines)
    await pg.screenshot(path=f"{OUT}/s215_report_{Wd}.png")
    st = await shop_state(pg)
    ck("B cogs saved (70 + 15 = 85)", st['cogs'] == 85, st['cogs'])
    # ---------- C: loss, then repeat win ----------
    # After a boss win the World 4 Seal plays; reload goes back to the title and keeps the saves.
    await pg.reload(wait_until="networkidle"); await pg.wait_for_timeout(800)
    await start_battle(pg, 4, 5, 'Normal')
    await end_battle(pg, False)
    lines = await cog_lines(pg)
    ck("C a loss shows no cog line", lines == [], lines)
    st = await shop_state(pg); ck("C a loss pays nothing (85)", st['cogs'] == 85, st['cogs'])
    await pg.reload(wait_until="networkidle"); await pg.wait_for_timeout(800)
    await start_battle(pg, 4, 5, 'Normal')
    await end_battle(pg, True)
    lines = await cog_lines(pg)
    ck("C repeat win: '+3 cogs (repeat win)'", lines == ['+3 cogs (repeat win)'], lines)
    st = await shop_state(pg); ck("C cogs 88", st['cogs'] == 88, st['cogs'])
    ck("A-C no console errors", not pg._errs, pg._errs[:3])
    await pg.context.close()
    # ---------- D: rare banner ----------
    stars = {f"w4-l{i}": {"expert": 1} for i in range(1, 5)}
    stars["w4-l5"] = {"hard": 1}  # Expert opens after a Hard win
    paid = [f"w4-l{i}:expert" for i in range(1, 5)] + ["w4-l5:hard"]
    pg = await new_ctx(b, {**base, "levelDifficultyStars": stars}, {"v": 1, "cogs": 0, "backPayDone": True, "paidWins": paid, "owned": [], "equipped": {}})
    await start_battle(pg, 4, 5, 'Expert')
    await end_battle(pg, True)
    ban = await pg.evaluate("() => [...document.querySelectorAll('[data-testid^=rare-banner-]')].filter(e=>e.offsetParent).map(e=>e.innerText.trim())")
    ck("D rare banner: 'Rare skin earned: Rift Shadow. Use it in the Skins shop.'", ban == ['Rare skin earned: Rift Shadow. Use it in the Skins shop.'], ban)
    lines = await cog_lines(pg)
    ck("D first Expert win line", lines == ['+25 cogs (25 Expert win)'], lines)
    st = await shop_state(pg); ck("D Rift Shadow owned", 'tesla_riftshadow' in st['owned'], st)
    await pg.screenshot(path=f"{OUT}/s215_rare_{Wd}.png")
    ck("D no console errors", not pg._errs, pg._errs[:3])
    await pg.context.close()
    # ---------- E: setting off ----------
    off = {"settings": {"unlockAllLevels": True, "languageAsked": True, "skinShop": False}}
    pg = await new_ctx(b, off, {"v": 1, "cogs": 70, "backPayDone": True, "paidWins": [], "owned": ["tesla_glacier"], "equipped": {"tesla": "tesla_glacier"}})
    ck("E no Skins button", await pg.get_by_role("button", name="Skins", exact=True).count() == 0)
    await start_battle(pg, 4, 5, 'Normal')
    sk = await pg.evaluate("() => Object.keys(window.__eng.towerSkinSprites || {})")
    ck("E no skin in battle", sk == [], sk)
    await end_battle(pg, True)
    ck("E no cog line", await cog_lines(pg) == [])
    st = await shop_state(pg); ck("E cogs still saved (70 + 15 = 85)", st['cogs'] == 85, st['cogs'])
    ck("E no console errors", not pg._errs, pg._errs[:3])
    await b.close()
  print(f"{sum(R)} of {len(R)} passed")
asyncio.run(main())
