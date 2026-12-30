"""S-573: the first spoken word of a scan part gets one free redo when it does not match; later words do not.
Headless Chrome, fake mic, faked speech worker (always hears another word). Helpers come from s340_342.py.
Usage: PYTHONPATH=pyshim python3 s573_first_word.py WIDTH HEIGHT PORT   Serve dist under /rift-runners-studio/ first."""
import os, sys, asyncio
here = os.path.dirname(os.path.abspath(__file__)); port = sys.argv[3]
src = open(os.path.join(here, 's340_342.py')).read(); src = src[:src.index('FORGE = r')].replace('localhost:8765', f'localhost:{port}'); exec(src)
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(args=['--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream', '--autoplay-policy=no-user-gesture-required'])
    calls = {'check': 0}; pg = await open_scan(b, make_worker({'check': 'miss'}, calls))
    w1 = await scan_word(pg); t, n, _ = await scan_try(pg, lambda t, n: 'did not catch that' in t); w = await scan_word(pg)
    ck('first word, wrong once: the same word stays and the again line shows', 'did not catch that' in t and w == w1, (w1, w))
    async def moved(old):
      await pg.locator(SCR).get_by_role('button', name=re.compile('Read the word out loud')).last.click()
      for _ in range(28):
        await pg.wait_for_timeout(500); x = await scan_word(pg)
        if x and x != old and 'did not catch that' not in await stext(pg): return x
      return old
    w2 = await moved(w1); ck('first word, wrong twice: it counts and the next word comes', w2 != w1, (w1, w2))
    if await scan_choices(pg).count():  # baf is tap only: tap a sound and go on
      await scan_choices(pg).first.click(); await pg.wait_for_timeout(300); await pg.locator(SCR).get_by_role('button', name='Next', exact=True).click(); await pg.wait_for_timeout(1500); w2 = await scan_word(pg)
    w3 = await moved(w2); ck('the next spoken word, wrong once: it counts at once', w3 != w2, (w2, w3))
    ck('three checks for the three presses', calls['check'] == 3, calls); ck('no page errors', not pg._errs, pg._errs)
    await b.close()
  print(f'{sum(R)} of {len(R)}')
asyncio.run(main())
