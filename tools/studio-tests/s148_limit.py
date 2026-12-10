"""S-148 check (crystal limit) in headless Chrome. Usage: python3 -I s148_limit.py WIDTH HEIGHT [PORT]
Serve a build under /rift-runners-studio/ first. Works on Claude's scratch build (logic only: Forge disabled) and on
the synced build (also looks for the 'Crystals full!' card). Levels: W2-L5 (pads, starts at 440) and W3-L5 (free placement).
Checks: under 1,000 the Forge works; at 1,000 (and at 1,050) it is closed, paused or not; at 999 it reopens;
a word that finishes while full still pays; with nothing to buy the Forge stays open and a word pays 0;
hasAnythingToBuy is true at the start; a full map scan is fast."""
import asyncio, sys, json, re
sys.path.insert(0, '/home/claude/tests')
from playwright.async_api import async_playwright
import w3l2_open as W
Wd, Ht = int(sys.argv[1]), int(sys.argv[2])
if len(sys.argv) > 3: W.URL = f"http://localhost:{sys.argv[3]}/rift-runners-studio/"
R = []
import os
SYNCED = os.environ.get('SYNCED') == '1'  # set on the AI Studio build to also check the card
def ck(n, ok, d=""): R.append((n, bool(ok), str(d)[:200])); print(("PASS " if ok else "FAIL ") + n + ("  " + str(d)[:200] if d else ""))
FORGE = r"""() => { const p = [...document.querySelectorAll('div')].find(d => d.className && (String(d.className).includes('relative flex h-full shrink-0') || String(d.className).includes('relative flex h-full w-[316px]')));
  if (!p) return null; const b = [...p.querySelectorAll('button')].filter(e => e.offsetParent);
  const rd = b.filter(e => /^(SAY IT|Forge|[1-4]$)/.test((e.innerText || '').trim()));
  return { reading: rd.length, enabled: rd.filter(e => !e.disabled).length, full: /Crystals full!/.test(document.body.innerText), text: p.innerText.slice(0, 60).replace(/\s+/g, ' ') }; }"""
ONPAY = r"""(amt) => { for (const el of document.querySelectorAll('*')) { const k = Object.keys(el).find(k => k.startsWith('__reactFiber')); if (!k) continue;
  let f = el[k]; while (f) { const pr = f.memoizedProps; if (pr && typeof pr.onPay === 'function' && typeof pr.onWordForged === 'function') { pr.onPay(amt); return true; } f = f.return; } } return false; }"""
SET = r"""(n) => { const e = window.__eng; e.crystals = n; e.emitSnapshot(); return e.crystals; }"""
async def settle(pg): await pg.wait_for_timeout(350)
async def run_level(b, world, level):
  tag = f"W{world}-L{level}"
  pg = await W.open_level(b, Wd, Ht, world=world, level=level, diff='Normal')
  await settle(pg)
  e0 = await pg.evaluate("() => ({c: window.__eng.crystals, id: window.__eng.level.id, any: window.__eng.hasAnythingToBuy ? window.__eng.hasAnythingToBuy() : null})")
  f0 = await pg.evaluate(FORGE)
  ck(f"{tag} start: Forge open, something to buy", f0 and f0['enabled'] > 0 and e0['any'] is True and not f0['full'], (e0, f0))
  await pg.evaluate(SET, 1000); await settle(pg); f1 = await pg.evaluate(FORGE)
  ck(f"{tag} at 1000: Forge closed (SAY IT, choices and Forge off)", f1 and f1['enabled'] == 0, f1)
  await pg.evaluate(SET, 1050); await settle(pg); f2 = await pg.evaluate(FORGE)
  ck(f"{tag} at 1050: still closed", f2 and f2['enabled'] == 0, f2)
  await pg.evaluate(SET, 999); await settle(pg); f3 = await pg.evaluate(FORGE)
  ck(f"{tag} at 999: open again", f3 and f3['enabled'] == f0['enabled'], f3)
  paused = await pg.evaluate("() => { const e = window.__eng; if (typeof e.setPaused === 'function') { e.setPaused(true); return 'setPaused'; } if ('paused' in e) { e.paused = true; return 'paused'; } return null; }")
  await pg.evaluate(SET, 1000); await settle(pg); f4 = await pg.evaluate(FORGE)
  ck(f"{tag} paused ({paused}) at 1000: closed", f4 and f4['enabled'] == 0, f4)
  await pg.evaluate(SET, 990); await settle(pg); f5 = await pg.evaluate(FORGE)
  ck(f"{tag} paused at 990: open", f5 and f5['enabled'] == f0['enabled'], f5)
  await pg.evaluate(SET, 1000); await settle(pg)
  await pg.evaluate(ONPAY, 18); await settle(pg); c = await pg.evaluate("() => window.__eng.crystals")
  ck(f"{tag} a word finishing while full still pays in full", c == 1018, c)
  await pg.evaluate("() => { const e = window.__eng; e.__real = e.hasAnythingToBuy; e.hasAnythingToBuy = () => false; }")
  await pg.evaluate(SET, 1200); await settle(pg); f6 = await pg.evaluate(FORGE)
  ck(f"{tag} nothing to buy at 1200: Forge open", f6 and f6['enabled'] == f0['enabled'], f6)
  await pg.evaluate(ONPAY, 18); await settle(pg); c = await pg.evaluate("() => window.__eng.crystals")
  ck(f"{tag} nothing to buy: a word pays 0", c == 1200, c)
  await pg.evaluate("() => { const e = window.__eng; e.hasAnythingToBuy = e.__real; }")
  await pg.evaluate(SET, 500); await settle(pg); await pg.evaluate(ONPAY, 18); await settle(pg); c = await pg.evaluate("() => window.__eng.crystals")
  ck(f"{tag} under the limit a word pays as before", c == 518, c)
  ms = await pg.evaluate("() => { const e = window.__eng; e.buyCheckKey = 'x'; let t = performance.now(); e.hasAnythingToBuy(); const first = performance.now() - t; t = performance.now(); for (let i = 0; i < 200; i++) e.hasAnythingToBuy(); return [Math.round(first * 10) / 10, Math.round((performance.now() - t) * 10) / 10]; }")
  ck(f"{tag} buy check: first call under 50 ms, 200 cached calls under 20 ms", ms[0] < 50 and ms[1] < 20, ms)
  if SYNCED:
    await pg.evaluate(SET, 1000); await settle(pg); f7 = await pg.evaluate(FORGE)
    ck(f"{tag} synced build: 'Crystals full!' card shows", f7['full'], f7)
  errs = [x for x in pg._errs if 'workers.dev' not in x and 'ERR_' not in x and 'Failed to load resource' not in x]
  ck(f"{tag} console clean", not errs, errs[:3])
  await pg.context.close()
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--autoplay-policy=no-user-gesture-required"])
    await run_level(b, 2, 5); await run_level(b, 3, 5)
    await b.close()
  print(f"{sum(1 for r in R if r[1])} passed, {sum(1 for r in R if not r[1])} failed at {Wd}x{Ht}")
asyncio.run(main())
