import asyncio, json, sys
from playwright.async_api import async_playwright
SCRIPT = sys.argv[1]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width":1366,"height":768})
        errs=[]; pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto("http://localhost:5199/harness.html")
        await pg.wait_for_function("window.READY===true", timeout=60000)
        out = await pg.evaluate(open(SCRIPT).read())
        print(json.dumps(out, indent=0)[:6000]); print("errors", errs[:3])
        await b.close()
asyncio.run(main())
