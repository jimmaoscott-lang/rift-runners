import asyncio
from playwright.async_api import async_playwright
from w3l2_open import open_level
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await open_level(b,1366,768,3,4,'Expert')
        print(await pg.evaluate("""()=>{const e=window.__eng; const pad={id:'x',kind:'tower',x:800,y:395,s:0,def:null}; const toasts=[]; const o=e.callbacks.onToast; e.callbacks.onToast=(m)=>{toasts.push(m);}; e.pads.push(pad); e.crystals=9999; e.placeDefender(pad,'rail'); return [e.level.id, e.phase, !!pad.def, toasts, e.defenders.length, Object.keys(e.level.defenders||{}).length]}"""))
        await b.close()
asyncio.run(main())
