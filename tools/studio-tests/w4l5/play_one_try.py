"""One scripted playtest try of The Leviathan Deep (W4-L5) at the build's own health. Usage: python3 -I play_one_try.py DIFF ACC TAG MINUTES [PORT]
Reads words by real clicks (ACC = share right first try), places towers by real clicks on both halves (rail, lens, flak, laser, fog, golem,
never upgrades, never uses the Net Boat), uses hero powers. Prints a status line each game minute and the end screen. One try, no retries."""
import asyncio, sys, os, re, time, random, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
src = open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 's130_teacher_note.py')).read()
ns = {}; exec(src[src.index('WORD ='):src.index('CLEAR =')], ns)
WORD, CHOICES = ns['WORD'], ns['CHOICES']
from playwright.async_api import async_playwright
import w3l2_open as W
DIFF = sys.argv[1]; ACC = float(sys.argv[2]); TAG = sys.argv[3]; MAXMIN = float(sys.argv[4])
if len(sys.argv) > 5: W.URL = f"http://localhost:{sys.argv[5]}/rift-runners-studio/"
OUT = os.environ.get('SHOTS', '/tmp/shots'); os.makedirs(OUT, exist_ok=True); random.seed(11)
CRYS = r"""() => { const t = document.body.innerText.trim().split('\n')[0]; return parseInt(t) || 0; }"""
async def click_btn(pg, text, exact=True):
  loc = pg.get_by_role("button", name=text, exact=exact)
  if await loc.count():
    try: await loc.first.click(timeout=1500); return True
    except Exception: return False
  return False
ORDER = [("Rail Turret", 'A'), ("Rail Turret", 'B'), ("Sentinel Lens", 'B'), ("Sentinel Lens", 'A'), ("Flak Cannon", 'B'), ("Flak Cannon", 'A'),
         ("Laser Turret", 'A'), ("Laser Turret", 'B'), ("Poison Fog", 'B'), ("Poison Fog", 'A'), ("Stone Golem", 'A'), ("Stone Golem", 'B')]
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
    pg = await W.open_level(b, 1366, 768, world=4, level=5, diff=DIFF)
    await pg.wait_for_timeout(1500)
    # valid spots near each strong area, in world units, spaced 70 px apart
    spots = await pg.evaluate("""() => { const e = window.__eng; const out = { A: [], B: [] };
      for (const [k, u, v] of [['A', 0.22, 0.47], ['B', 0.78, 0.53]]) { const c = []; for (let dx = -220; dx <= 220; dx += 20) for (let dy = -220; dy <= 220; dy += 20) { const x = u * 1600 + dx, y = v * 900 + dy; if (e.evaluateFreePlacement(x, y, 'archer').valid) c.push([x, y, Math.hypot(dx, dy)]); }
        c.sort((a, b) => a[2] - b[2]); for (const s of c) if (out[k].every(q => Math.hypot(q[0] - s[0], q[1] - s[1]) >= 80)) out[k].push([s[0], s[1]]); }
      return out; }""")
    print("spots", {k: len(v) for k, v in spots.items()}, flush=True)
    box = await pg.evaluate("() => { const r = document.querySelector('canvas').getBoundingClientRect(); return [r.left, r.top, r.width, r.height]; }")
    await click_btn(pg, "1x")
    t0 = time.time(); words = misses = 0; placed = []; oi = 0; used = {'A': 0, 'B': 0}; last = -1; end = None
    async def place(name, side):
      c0 = await pg.evaluate(CRYS)
      if not await click_btn(pg, name, exact=False): return False
      await pg.wait_for_timeout(200)
      for _ in range(len(spots[side])):
        i = used[side] % len(spots[side]); used[side] += 1
        x, y = spots[side][i]; sx, sy = box[0] + x / 1600 * box[2], box[1] + y / 900 * box[3]
        await pg.mouse.move(sx, sy); await pg.wait_for_timeout(50); await pg.mouse.click(sx, sy); await pg.wait_for_timeout(150)
        if await pg.evaluate(CRYS) < c0: return True
      await pg.mouse.click(box[0] + 300, box[1] + 300, button="right"); return False
    while time.time() - t0 < MAXMIN * 60:
      body = await pg.inner_text("body")
      if any(k in body for k in ("Rift Sealed", "VICTORY", "Victory", "Rift Breached", "DEFEAT", "Defeat", "Anchor Fell", "Level Report")): end = body; break
      for t in ("Got it", "Continue", "Close", "OK", "Keep going", "Back to battle", "Resume"):
        if await click_btn(pg, t): await pg.wait_for_timeout(300)
      ch = await pg.evaluate(CHOICES); w = await pg.evaluate(WORD)
      if ch and w and w in ch:
        right = random.random() < ACC; idx = ch.index(w) if right else (ch.index(w) + 1) % len(ch)
        await click_btn(pg, f"Sound {idx + 1}"); await pg.wait_for_timeout(1700)
        fb = pg.locator("button").filter(has_text=re.compile(r"^\s*Forge"))
        if await fb.count() and not await fb.first.is_disabled():
          await fb.first.click(); words += 1; misses += 0 if right else 1
        await pg.wait_for_timeout(700)
      else: await pg.wait_for_timeout(500)
      for hp in ("Rally", "Meteor", "Freeze"):
        l = pg.locator("button").filter(has_text=re.compile(hp + r"\s*GO"))
        if await l.count():
          try:
            await l.first.click(timeout=800); await pg.wait_for_timeout(150)
            if hp == "Meteor": await pg.mouse.click(box[0] + box[2] * 0.85, box[1] + box[3] * 0.55)
          except Exception: pass
      if oi < len(ORDER) and await place(*ORDER[oi]): placed.append(ORDER[oi][0] + ORDER[oi][1]); oi += 1
      elif oi >= len(ORDER) and await pg.evaluate(CRYS) > 200: ORDER.append(random.choice([("Rail Turret", 'A'), ("Rail Turret", 'B'), ("Laser Turret", 'A'), ("Laser Turret", 'B')]))
      m = int((time.time() - t0) // 60)
      if m != last:
        last = m; a = re.search(r"Rift Anchor (\d+)/(\d+)", body)
        print(f"min {m} crys {await pg.evaluate(CRYS)} words {words} misses {misses} towers {len(placed)} anchor {a.group(0) if a else '?'} | {body[:0]}", flush=True)
        await pg.screenshot(path=f"{OUT}/{TAG}_m{m}.png")
    await pg.wait_for_timeout(1500); await pg.screenshot(path=f"{OUT}/{TAG}_end.png")
    body = end or await pg.inner_text("body")
    print(f"RESULT diff={DIFF} acc={ACC} words={words} misses={misses} mins={(time.time()-t0)/60:.1f} placed={placed} ended={'yes' if end else 'time cap'}")
    print("END TEXT:", body[:1500].replace("\n", " | "))
    print("ERRORS:", [x for x in pg._errs if 'speech' not in x.lower() and 'workers.dev' not in x and 'Failed to load' not in x][-5:])
    await b.close()
asyncio.run(main())
