import asyncio, json, sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width":1470,"height":800})
        await pg.goto("http://localhost:5199/harness.html")
        await pg.wait_for_function("window.READY===true", timeout=60000)
        out = await pg.evaluate(open(sys.argv[1]).read())
        await pg.wait_for_timeout(2500)
        await pg.screenshot(path=sys.argv[2])
        print(json.dumps(out))
        await b.close()
asyncio.run(main())
