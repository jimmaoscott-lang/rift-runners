import sys, os, asyncio
T='/home/user/rift-runners/tools/studio-tests'; src=open(T+'/s214_215_shop.py').read(); exec(src[:src.index('async def main():')])
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(); pg = await new_ctx(b, {"settings": {"unlockAllLevels": True, "languageAsked": True}}, {"v": 1, "cogs": 100, "backPayDone": True, "paidWins": [], "owned": [], "equipped": {}})
    await pg.get_by_role("button", name="Skins", exact=True).first.click(); await pg.wait_for_timeout(1500)
    r = await pg.evaluate("""() => { const cs=[...document.querySelectorAll('[data-testid^="skin-card-"]')]; const sk=cs.filter(c=>!c.dataset.testid.endsWith('-standard'));
      const sc=cs[0] && (function f(e){ while(e){ const s=getComputedStyle(e); if(/(auto|scroll)/.test(s.overflowY) && e.scrollHeight>e.clientHeight) return e; e=e.parentElement } })(cs[0]);
      if (sc) sc.scrollTop = sc.scrollHeight; const last=cs[cs.length-1].getBoundingClientRect();
      return { cards: cs.length, skins: sk.length, broken: cs.filter(c=>{const i=c.querySelector('img'); return !i||!i.naturalWidth}).length, sideways: document.documentElement.scrollWidth>innerWidth+1 || (sc && sc.scrollWidth>sc.clientWidth+1),
        scrolls: !!sc, lastVisible: last.bottom<=innerHeight+1 && last.top>=0, wide: cs.filter(c=>{const r=c.getBoundingClientRect(); return r.right>innerWidth+1||r.left<-1}).length } }""")
    print(Wd, Ht, r, 'errors', pg._errs[:2]); await pg.screenshot(path=f"/tmp/shop_{Wd}x{Ht}.png"); await b.close()
asyncio.run(main())
