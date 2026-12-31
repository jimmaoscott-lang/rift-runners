"""S-590 (skin Batch 1 in the shop) in headless Chrome. Usage: python3 -I s590_shop.py WIDTH HEIGHT [PORT]
Serve dist under /rift-runners-studio/ first. Helpers come from s214_215_shop.py.
A: the shop shows the six new skins with their names and prices and the two rare skins with their pictures; buying Night Watch takes 40 cogs.
B: in a battle the equipped skins load, and the closed white gaps (Steel Giant, Abyssal, Black Ice, Molten Core) are cut out:
   the count is transparent pixels inside the picture that the outside cannot reach."""
import os, sys, re, json, asyncio
here = os.path.dirname(os.path.abspath(__file__)); src = open(os.path.join(here, 's214_215_shop.py')).read()
sys.argv = sys.argv[:3] + sys.argv[3:]; PORT = sys.argv[3] if len(sys.argv) > 3 else '8765'
exec(src[:src.index('async def main():')].replace('localhost:8765', f'localhost:{PORT}'))
NEW = {'archer_nightwatch': ('Night Watch', 40), 'frost_blackice': ('Black Ice', 40), 'spike_dragonteeth': ('Dragon Teeth', 40),
       'ember_dragonscale': ('Dragon Scale', 60), 'golem_steelgiant': ('Steel Giant', 60), 'gravity_blackhole': ('Black Hole', 60)}
RARE = {'ember_wardensiron': "Warden's Iron", 'archer_runeforged': 'Runeforged'}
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
    pics = [(await pg.evaluate(CARD, k))['img'] for k in list(NEW) + list(RARE)]; ck("A the eight cards show eight different pictures", len(set(pics)) == 8)
    for k in ('tesla_glacier', 'rail_gold', 'tesla_riftshadow'):
      ck(f"A older card {k} still there", bool(await pg.evaluate(CARD, k)))
    await click_card_button(pg, 'archer_nightwatch'); await pg.wait_for_timeout(400)
    await pg.get_by_role("button", name="Yes", exact=True).first.click()
    await pg.wait_for_timeout(500); st = await shop_state(pg)
    ck("A buying Night Watch: 100 - 40 = 60 cogs, owned", st['cogs'] == 60 and 'archer_nightwatch' in st['owned'], st)
    over = await pg.evaluate("() => document.documentElement.scrollWidth > innerWidth + 1"); ck("A no sideways scroll", not over)
    ck("A no console errors", not pg._errs, pg._errs[:3]); await pg.context.close()
    want = {'golem': 100, 'frost': 20, 'flame': 2000}
    for tag, eq in (('new', {'golem': 'golem_steelgiant', 'frost': 'frost_blackice', 'flame': 'flame_molten', 'archer': 'archer_nightwatch', 'spike': 'spike_dragonteeth', 'ember': 'ember_dragonscale', 'gravity': 'gravity_blackhole'}),
                    ('rare', {'golem': 'golem_abyssal', 'ember': 'ember_wardensiron', 'archer': 'archer_runeforged'})):
      pg = await new_ctx(b, base, {"v": 1, "cogs": 0, "backPayDone": True, "paidWins": [], "owned": list(eq.values()), "rareEarned": [v for v in eq.values() if v in RARE], "equipped": eq})
      await start_battle(pg, 4, 5, 'Normal'); h = await pg.evaluate(HOLES); print('   ', tag, h)
      ck(f"B {tag}: every equipped skin loaded", sorted(h) == sorted(eq), sorted(h))
      for t, n in want.items():
        if t in h: ck(f"B {tag}: {eq[t]} has its closed gaps cut out ({n} pixels or more)", h[t][2] >= n, h[t])
      for t in ('archer', 'spike', 'ember', 'gravity'):
        if t in h: ck(f"B {tag}: {eq[t]} has no holes", h[t][2] <= 3, h[t])
      ck(f"B {tag}: no console errors", not pg._errs, pg._errs[:3]); await pg.context.close()
    await b.close(); print(f"{sum(R)} of {len(R)}")
asyncio.run(main())
