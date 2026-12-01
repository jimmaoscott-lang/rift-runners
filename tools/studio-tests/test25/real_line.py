import asyncio, json, sys
from playwright.async_api import async_playwright
async def main():
    plan = open('/tmp/plan.json').read()
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width":1366,"height":768})
        errs=[]; pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto("http://localhost:5199/harness.html")
        await pg.wait_for_function("window.READY===true", timeout=90000)
        out = await pg.evaluate("window.PLAN=" + plan + ";" + open(sys.argv[1]).read())
        print("\n".join(out)); print("errors", errs[:3])
        await b.close()
asyncio.run(main())
