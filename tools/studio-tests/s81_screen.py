import asyncio, re, time
from playwright.async_api import async_playwright
URL="http://localhost:8765/rift-runners-studio/"
OVER="""()=>[...document.querySelectorAll('div.fixed.inset-0 *')].filter(e=>{const r=e.getBoundingClientRect(); if(!(r.width>0&&r.right>innerWidth+1))return false; let p=e.parentElement; while(p){const o=getComputedStyle(p).overflowX; if((o==='auto'||o==='scroll')&&p.scrollWidth>p.clientWidth)return false; p=p.parentElement} return true}).length"""
SCROLL="""()=>[...document.querySelectorAll('*')].filter(e=>{const o=getComputedStyle(e).overflowX;return (o==='auto'||o==='scroll')&&e.scrollWidth>e.clientWidth+1}).map(e=>[e.className.slice(0,50),e.scrollWidth,e.clientWidth])"""
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg=await (await b.new_context(viewport={"width":1366,"height":768})).new_page(); errs=[]
    pg.on("pageerror",lambda e:errs.append(str(e))); pg.on("console",lambda m:m.type=="error" and errs.append(m.text))
    await pg.goto(URL,wait_until="networkidle")
    s=pg.locator('button[aria-label="Open Settings"]')
    if await s.count(): await s.first.click()
    else: await pg.locator("button",has_text=re.compile(r"Settings")).first.click()
    await pg.wait_for_timeout(500)
    await pg.get_by_role("button",name=re.compile("Teacher Tools")).first.click(); await pg.wait_for_timeout(300)
    i=pg.locator("input[type=password], input[type=text]").last; await i.fill("runner-build"); await i.press("Enter"); await pg.wait_for_timeout(500)
    for nm in ("^(Done|Close|Save.*|Back.*)$","Close"):
      l=pg.get_by_role("button",name=re.compile(nm))
      if await l.count(): await l.last.click(); await pg.wait_for_timeout(500); break
    await pg.get_by_role("button",name="Balance Lab",exact=True).first.click(); await pg.wait_for_timeout(600)
    await pg.locator("select").first.select_option("w3-l3")
    await pg.get_by_label("Extra rows: tap reader (slower)").check()
    await pg.get_by_role("button",name="Run",exact=True).click(); t=time.time()
    while time.time()-t<520:
      await pg.wait_for_timeout(5000)
      if await pg.get_by_role("button",name="Run",exact=True).count(): break
    print("run seconds",int(time.time()-t))
    for w,h in ((1366,768),(1093,614)):
      await pg.set_viewport_size({"width":w,"height":h}); await pg.wait_for_timeout(600)
      body=await pg.inner_text("body")
      print(w,"offscreen",await pg.evaluate(OVER),"scrollers",await pg.evaluate(SCROLL))
      print(" version", "v2.1 (S-81" in body, "anybars",len(re.findall(r"any \d+% \+-\d+",body)),"Checks boxes",body.count("Checks (Robot v2.1)"),"checks open before click", "fresh rolls" in body, "Tap", bool(re.search(r"Tap",body)))
      await pg.screenshot(path=f"/home/claude/tests/shots/s81_{w}.png")
      el=pg.get_by_text("Checks (Robot v2.1)").first
      await el.click(); await pg.wait_for_timeout(400); await el.scroll_into_view_if_needed()
      body=await pg.inner_text("body"); print(" after open: fresh rolls lines",body.count("fresh rolls"),"offscreen",await pg.evaluate(OVER))
      await pg.screenshot(path=f"/home/claude/tests/shots/s81_{w}_open.png")
      await el.click()
    print("errors",errs[:5])
    await b.close()
asyncio.run(main())
