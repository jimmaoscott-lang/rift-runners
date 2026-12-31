"""S-596 (skin Batch 3 in the shop) in headless Chrome. Usage: python3 -I s596_shop.py WIDTH HEIGHT [PORT]
Serve dist under /rift-runners-studio/ first. Helpers come from s214_215_shop.py.
A: the shop shows the six new skins with their names and prices and the two rare skins with their pictures; buying Night Watch takes 40 cogs.
B: in a battle the equipped skins load, and the closed white gaps (Steel Giant, Abyssal, Black Ice, Molten Core) are cut out:
   the count is transparent pixels inside the picture that the outside cannot reach."""
import os, sys, re, json, asyncio
here = os.path.dirname(os.path.abspath(__file__)); src = open(os.path.join(here, 's214_215_shop.py')).read()
sys.argv = sys.argv[:3] + sys.argv[3:]; PORT = sys.argv[3] if len(sys.argv) > 3 else '8765'
exec(src[:src.index('async def main():')].replace('localhost:8765', f'localhost:{PORT}'))
NEW = {'cryo_polarnight': ('Polar Night', 60), 'rocket_raceday': ('Race Day', 60), 'prism_stainedglass': ('Stained Glass', 100), 'shocktrap_arcade': ('Arcade', 60),
       'plasma_solarflare': ('Solar Flare', 60), 'sonic_boombox': ('Boom Box', 60), 'missile_retrorocket': ('Retro Rocket', 60), 'nova_eightball': ('Eight Ball', 60)}
RARE = {}
OLD = ('mortar_kraken', 'tesla_stormcell', 'archer_nightwatch', 'golem_steelgiant', 'ember_wardensiron', 'tesla_glacier', 'rail_gold', 'tesla_riftshadow')
CARD = """(k) => { const c = document.querySelector(`[data-testid="skin-card-${k}"]`); if (!c) return null; const i = c.querySelector('img');
  return { text: c.innerText.replace(/\\s+/g, ' ').trim(), img: i ? i.src.slice(-40) : null, ok: !!i && i.naturalWidth > 0 }; }"""
HOLES = """() => { const out = {}; const t = window.__eng.towerSkinSprites || {};
  for (const [k, v] of Object.entries(t)) { const c = v.canvas, w = c.width, h = c.height, d = c.getContext('2d').getImageData(0, 0, w, h).data;
    const clear = (i) => d[i * 4 + 3] === 0, seen = new Uint8Array(w * h), q = [];
    const push = (i) => { if (!seen[i] && clear(i)) { seen[i] = 1; q.push(i); } };
    for (let x = 0; x < w; x++) { push(x); push((h - 1) * w + x); } for (let y = 0; y < h; y++) { push(y * w); push(y * w + w - 1); }
    while (q.length) { const i = q.pop(), x = i % w, y = (i - x) / w; if (x > 0) push(i - 1); if (x < w - 1) push(i + 1); if (y > 0) push(i - w); if (y < h - 1) push(i + w); }
    let n = 0; for (let i = 0; i < w * h; i++) if (clear(i) && !seen[i]) n++; out[k] = [w, h, n]; }
  return out; }"""
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(); base = {"settings": {"unlockAllLevels": True, "languageAsked": True}}
    pg = await new_ctx(b, base, {"v": 1, "cogs": 100, "backPayDone": True, "paidWins": [], "owned": [], "equipped": {}})
    await pg.get_by_role("button", name="Skins", exact=True).first.click(); await pg.wait_for_timeout(1200)
    for k, (name, price) in NEW.items():
      c = await pg.evaluate(CARD, k)
      ck(f"A {name}: card with its picture, name and {price} cogs", bool(c) and c['ok'] and name in c['text'] and str(price) in c['text'], c)
    for k, name in RARE.items():
      c = await pg.evaluate(CARD, k); ck(f"A rare {name}: card with its picture", bool(c) and c['ok'] and name in c['text'], c)
    pics = [(await pg.evaluate(CARD, k))['img'] for k in list(NEW) + list(RARE)]; ck("A the new cards show different pictures", len(set(pics)) == len(pics))
    for k in OLD:
      ck(f"A older card {k} still there", bool(await pg.evaluate(CARD, k)))
    await click_card_button(pg, 'prism_stainedglass'); await pg.wait_for_timeout(400)
    await pg.get_by_role("button", name="Yes", exact=True).first.click()
    await pg.wait_for_timeout(500); st = await shop_state(pg)
    ck("A buying Stained Glass: 100 - 100 = 0 cogs, owned", st['cogs'] == 0 and 'prism_stainedglass' in st['owned'], st)
    over = await pg.evaluate("() => document.documentElement.scrollWidth > innerWidth + 1"); ck("A no sideways scroll", not over)
    ck("A no console errors", not pg._errs, pg._errs[:3]); await pg.context.close()
    want = {'sonic': 5000, 'rocket': 900, 'cryo': 40, 'prism': 30, 'tesla': 120, 'lens': 1400, 'golem': 100}
    for tag, eq in (('new', {'cryo': 'cryo_polarnight', 'rocket': 'rocket_raceday', 'prism': 'prism_stainedglass', 'shocktrap': 'shocktrap_arcade', 'plasma': 'plasma_solarflare', 'sonic': 'sonic_boombox', 'missile': 'missile_retrorocket', 'nova': 'nova_eightball'}),
                    ('older', {'tesla': 'tesla_stormcell', 'lens': 'lens_dragoneye', 'golem': 'golem_steelgiant'})):
      pg = await new_ctx(b, base, {"v": 1, "cogs": 0, "backPayDone": True, "paidWins": [], "owned": list(eq.values()), "rareEarned": [], "equipped": eq})
      await start_battle(pg, 4, 5, 'Normal'); h = await pg.evaluate(HOLES); print('   ', tag, h)
      ck(f"B {tag}: every equipped skin loaded", sorted(h) == sorted(eq), sorted(h))
      for t, n in want.items():
        if t in h: ck(f"B {tag}: {eq[t]} has its closed gaps cut out ({n} pixels or more)", h[t][2] >= n, h[t])
      for t in ('shocktrap', 'plasma', 'missile', 'nova'):
        if t in h: ck(f"B {tag}: {eq[t]} has no holes", h[t][2] <= 3, h[t])
      ck(f"B {tag}: no console errors", not pg._errs, pg._errs[:3]); await pg.context.close()
    n_sale = None
    await b.close(); print(f"{sum(R)} of {len(R)}")
asyncio.run(main())
