"""S-70: bottom defender bar on W3-L3 at a given size: which cards are fully on screen, text clipped, scroll. Usage: python3 -I s70_bar.py W H [es]"""
import asyncio, sys, json
sys.path.insert(0, '/home/claude/rift-runners/tools/studio-tests')
from w3l2_open import *
from playwright.async_api import async_playwright
W, H = int(sys.argv[1]), int(sys.argv[2]); ES = len(sys.argv) > 3
async def main():
  async with async_playwright() as pw:
    b = await pw.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = await open_level(b, W, H, world=3, level=3, extra_settings={"spanishCaptions": True} if ES else None)
    await pg.wait_for_timeout(800)
    r = await pg.evaluate("""(W)=>{ const out=[]; for (const el of document.querySelectorAll('button')) { if(!el.offsetParent) continue; const r=el.getBoundingClientRect(); if (r.top < innerHeight-110) continue;
      const t=el.innerText.replace(/\\s+/g,' ').trim(); const spans=[...el.querySelectorAll('*')].filter(x=>x.children.length===0 && x.innerText); const clipped=spans.some(x=>x.scrollWidth>x.clientWidth+1);
      out.push([t.slice(0,28), Math.round(r.left), Math.round(r.right), r.left>=0 && r.right<=W, clipped]); }
      let sc=null; for (const el of document.querySelectorAll('*')) { const r=el.getBoundingClientRect(); if (r.top>innerHeight-110 && el.scrollWidth>el.clientWidth+2 && getComputedStyle(el).overflowX!='visible') sc=[el.scrollWidth, el.clientWidth]; }
      return {buttons:out, scroller:sc}; }""", W)
    print(json.dumps(r, indent=0))
    await pg.screenshot(path=f'/home/claude/tests/shots/s70_bar_{W}{"_es" if ES else ""}.png', clip={"x":0,"y":H-80,"width":W,"height":80})
    await b.close()
asyncio.run(main())
