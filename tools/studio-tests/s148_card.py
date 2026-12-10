"""S-148 card look check on the synced build. Usage: python3 -I s148_card.py W H. Card inside the Forge panel, text size, Spanish line, screenshot."""
import asyncio, sys
sys.path.insert(0, '/home/claude/tests')
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
J = r"""() => { const c = document.querySelector('[data-testid="crystals-full-card"]'); if (!c) return null; const r = c.getBoundingClientRect();
 const p = c.querySelector('p'); const pr = p.getBoundingClientRect(); const cs = getComputedStyle(p); const ps=[...c.querySelectorAll('p')];
 return {card:[r.left,r.top,r.right,r.bottom].map(Math.round), text:[pr.left,pr.top,pr.right,pr.bottom].map(Math.round), font:cs.fontFamily.slice(0,30), size:cs.fontSize, scroll:c.scrollHeight>c.clientHeight+1, lines:ps.map(e=>e.innerText), vw:innerWidth, vh:innerHeight}; }"""
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    for es in (False, True):
      pg = await W.open_level(b, Wd, Ht, world=3, level=5, diff='Normal', extra_settings={'spanishCaptions': True} if es else None)
      await pg.evaluate("() => { const e = window.__eng; e.crystals = 1000; e.emitSnapshot(); }"); await pg.wait_for_timeout(500)
      print('es' if es else 'en', await pg.evaluate(J))
      await pg.screenshot(path=f'shots/s148_card_{Wd}_{"es" if es else "en"}.png')
      await pg.evaluate("() => { const e = window.__eng; e.hasAnythingToBuy = () => false; e.crystals = 1200; e.emitSnapshot(); }"); await pg.wait_for_timeout(500)
      print(' noPay', await pg.evaluate("""() => { const c = document.querySelector('[data-testid="crystals-no-pay-bar"]'); if(!c) return null; const r=c.getBoundingClientRect(); const btn=[...document.querySelectorAll('button')].filter(e=>e.offsetParent && /^(SAY IT|Forge)/.test(e.innerText.trim())).map(e=>Math.round(e.getBoundingClientRect().bottom)); return {bar:[r.top,r.bottom].map(Math.round), text:c.innerText, btnBottoms:btn, vh:innerHeight}; }"""))
      await pg.screenshot(path=f'shots/s148_nopay_{Wd}_{"es" if es else "en"}.png')
    await b.close()
asyncio.run(main())
