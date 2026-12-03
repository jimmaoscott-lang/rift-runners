import asyncio, sys, json
sys.path.insert(0,'/home/claude/tests')
from w3l2_open import *
from playwright.async_api import async_playwright
FIX=r"""()=>{const f=document.querySelector('footer');const row=f.firstElementChild;const sc=row.firstElementChild;const m=()=>[sc.scrollWidth,sc.clientWidth,Math.round(f.getBoundingClientRect().height)];const before=m();
 row.children[1].style.display='none';const hintGone=m();
 const bar=sc.querySelector('[data-tut=defender-bar]');bar.style.gap='6px';sc.style.gap='6px';
 for(const b of bar.querySelectorAll(':scope>button')){b.style.paddingLeft=b.style.paddingRight='6px';b.style.gap='4px'}
 const tight=m();return {before,hintGone,tight}}"""
async def main():
  async with async_playwright() as pw:
    b=await pw.chromium.launch(executable_path="/usr/bin/google-chrome")
    for es in [None,{"spanishCaptions":True}]:
      for W,H in [(1093,614),(1366,768)]:
        pg=await open_level(b,W,H,extra_settings=es); await pg.wait_for_timeout(5000)
        if W==1366:
          print(es,W,await pg.evaluate("()=>{const s=document.querySelector('footer').firstElementChild.firstElementChild;return [s.scrollWidth,s.clientWidth]}"))
        else:
          print(es,W,await pg.evaluate(FIX)); await pg.screenshot(path=f"shots/barfix_{'es' if es else 'en'}.png")
        await pg.context.close()
asyncio.run(main())
