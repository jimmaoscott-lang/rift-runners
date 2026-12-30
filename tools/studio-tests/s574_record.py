"""S-574 in the real game: quit a battle after one missed word, play the level again, read the same word right, answer a Battle Order,
stand two towers, let creatures past, finish; then read the record the game posts to the (faked) Sheet.
Usage: python3 -I s574_record.py WIDTH HEIGHT PORT   Serve dist under /rift-runners-studio/ first. Helpers: s283_w5_video.py, s540_steady.py, s90_92_report.py."""
import os, sys, re, json, asyncio
here = os.path.dirname(os.path.abspath(__file__)); rd = lambda f: open(os.path.join(here, f)).read()
src = rd('s283_w5_video.py'); exec(src[:src.index('async def main():')])
st = rd('s540_steady.py'); exec(st[st.index('CUR="""'):st.index('async def m():')])
s9 = rd('s90_92_report.py'); exec(s9[s9.index('SPOTS = r"""'):s9.index('STATE = r"""')]); exec(s9[s9.index('async def place('):s9.index('CLEAR = r"""')])
async def forge(pg, right):
  w = await pg.evaluate(CUR)
  for want in ([True] if right else [False, True]):
    i = await pg.evaluate(CHO, w); k = i if want else (i + 1) % 3
    for _ in range(12):  # after a miss the choices rest for a moment
      if await pg.evaluate("(k)=>{const b=document.querySelector(`aside button[aria-label=\"Sound ${k+1}\"]`); return !!b && !b.disabled}", k): break
      await pg.wait_for_timeout(300)
    await pg.locator(f'aside button[aria-label="Sound {k+1}"]').first.click(timeout=4000); await pg.wait_for_timeout(300)
    await pg.locator('aside button').filter(has_text=re.compile('^Forge')).last.click(timeout=4000); await pg.wait_for_timeout(1000)
    if want is False:
      g = pg.get_by_role('button', name=re.compile('^(Got it|Close|Try again|Back to)', re.I)).filter(visible=True)
      if await g.count(): await g.first.click(); await pg.wait_for_timeout(500)
  return w
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']); posts = []; pg = await seeded_ctx(b, posts)
    await pg.evaluate(f"()=>{{const k='{KEY}'; const p=JSON.parse(localStorage.getItem(k)); p.settings.tapOnlyMode=true; p.seenKillCapTip=true; localStorage.setItem(k,JSON.stringify(p))}}"); await pg.reload(wait_until='networkidle'); await pg.wait_for_timeout(800)
    await start_battle(pg, 5, 1, 'Easy'); w = await forge(pg, False); s = await store(pg, REP)
    ck('first word: the battle is open and the miss is noted', s['open'] == {'level': 'w5-l1', 'diff': 'easy'} and w in s['stillMissed'], (w, s['open'], s['stillMissed']))
    await pg.reload(wait_until='networkidle'); await pg.wait_for_timeout(800); await pg.evaluate('()=>{window.__eng=null}')
    await start_battle(pg, 5, 1, 'Easy'); s = await store(pg, REP); ck('closed in the middle: one left battle is noted', s['left'] == [{'level': 'w5-l1', 'diff': 'easy', 'n': 1}], s['left'])
    cur = await pg.evaluate(CUR); await pg.evaluate("([k,w])=>{const s=JSON.parse(localStorage.getItem(k)); s.stillMissed={[w]:5}; localStorage.setItem(k, JSON.stringify(s))}", [REP, cur])
    await forge(pg, True); await pg.evaluate("()=>{window.__eng.crystals=3000}"); got = await place(pg, 'archer', 2, []); await pg.evaluate('()=>{window.__eng.crystals=100; window.__eng.emitSnapshot()}'); await pg.wait_for_timeout(1500)
    for _ in range(2):  # two waves, run and cleared by the engine: the card comes before Wave 3 
      await pg.evaluate("()=>window.__eng.startNextWave()"); await pg.wait_for_timeout(600)
      await pg.evaluate("()=>{const e=window.__eng; e.spawnQueue=[]; e.creatures.length=0}"); await pg.wait_for_timeout(500)
    card = pg.locator('[data-testid="battle-order-card"]'); r = pg.locator('[data-testid="battle-order-ready"]')
    for _ in range(40):  # the card can take 7 seconds on this machine
      if await card.count(): break
      await pg.wait_for_timeout(300)
    seen = await card.count() > 0
    if seen:
      if await r.count(): await r.first.click(); await pg.wait_for_timeout(400)
      c = pg.locator('[data-testid^="battle-order-choice-"]')
      for i in range(await c.count()):
        if await pg.locator('[data-testid="battle-order-pay"], [data-testid="battle-order-got-it"]').count(): break
        await c.nth(i).click(); await pg.wait_for_timeout(300)
    await pg.evaluate("()=>{window.__eng.leakedByCreature={imp:1,brute:3}}"); await end_battle(pg, False); await pg.wait_for_timeout(2500)
    recs = [x for _, bd in posts for x in bd['records'] if x['kind'] == 'level']; x = recs[-1] if recs else {}
    ck('one record reaches the Sheet', len(recs) == 1, len(recs)); ck('left', x.get('left') == [{'level': 'w5-l1', 'diff': 'easy', 'n': 1}], x.get('left')); ck('fixed', x.get('fixed') == [cur], (x.get('fixed'), cur))
    ck('what got past', x.get('past') == [['brute', 3], ['imp', 1]], x.get('past')); ck('towers', x.get('towers') == [['archer', got]] and got == 2, (x.get('towers'), got))
    ck('Battle Order counted once', seen and (x.get('orders') or {}).get('n') == 1, (seen, x.get('orders'))); ck('no console errors', not pg._errs, pg._errs[:2]); await b.close()
  print(f'{sum(R)} of {len(R)}')
asyncio.run(main())
