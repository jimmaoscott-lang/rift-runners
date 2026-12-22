"""S-366: no punctuation mark sits on a line by itself on the Battle Orders, scout reports and Rift Seals.
Setup (scratch copy of the Studio, never the Studio itself): copy marks.tsx to SCRATCH/src/, copy the three cards from the
Studio commit before S-366 to SCRATCH/src/components_old/, write SCRATCH/marks.html (one line in README.md), run vite there.
Usage: python3 -I marks.py PORT PANEL_W PANEL_H VIEW_W VIEW_H [old] [LEVELS]   ('old' shows the tool finds the fault)"""
import asyncio, sys
from playwright.async_api import async_playwright
port, pw, ph, vw, vh = sys.argv[1], *map(int, sys.argv[2:6]); old = 'old' in sys.argv
LV = [a for a in sys.argv[6:] if a != 'old'] or ['w6-l1,w6-l2,w6-l3,w6-l4,w6-l5']
async def main():
  marks = 0; bad = []; shape = 0; errs = []
  async with async_playwright() as p:
    b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': vw, 'height': vh}); pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.goto(f'http://localhost:{port}/marks.html', wait_until='networkidle'); await pg.evaluate('() => document.fonts.ready')
    async def look(tag):
      nonlocal marks
      r = await pg.evaluate('() => lone()'); marks += r['marks']; bad.extend((tag, x) for x in r['lone'])
    for lv in LV[0].split(','):
      it = await pg.evaluate('l => items(l)', lv)
      for size in ('normal', 'large', 'xlarge'):
        for kind in ('order', 'scout'):
          if not it[kind + 's']: continue
          await pg.evaluate('a => draw(...a)', [lv, kind, size, pw, ph, old]); await pg.wait_for_timeout(150)
          await pg.evaluate('() => document.fonts.ready')
          await look(f'{lv} {kind} {size} read')
          for s in await pg.evaluate('() => shape()'):
            shape += 1
            if not s['ok'] or s['buttons'] != s['words']: errs.append(f'{lv} {kind} text or word buttons changed {s}')
          pre = 'battle-order' if kind == 'order' else 'scout-report'
          await pg.evaluate('s => click(s)', f'[data-testid="{pre}-ready"]'); await pg.wait_for_timeout(120); await look(f'{lv} {kind} {size} ready')
          if kind == 'scout': await pg.evaluate('s => click(s)', '[data-testid="scout-report-keep"]'); await pg.wait_for_timeout(120); await look(f'{lv} {kind} {size} question')
          n = await pg.evaluate('a => keys(...a)', [kind, lv]); await pg.wait_for_timeout(120); await look(f'{lv} {kind} {size} answered')
          if n != it[kind + 's']: errs.append(f'{lv} {kind} answered {n} of {it[kind + "s"]}')
      if it['seal']:
        for ln in ('short', 'normal', 'long'):
          await pg.evaluate('a => draw(...a)', [lv, 'seal', 'normal', pw, ph, old, ln]); await pg.wait_for_timeout(250); await look(f'{lv} seal {ln} read')
          await pg.evaluate('s => click(s)', '[data-testid="rift-seal-done"]'); await pg.wait_for_timeout(250); await look(f'{lv} seal {ln} check')
          await pg.evaluate("""() => document.querySelector('[data-testid^="rift-seal-choice-"]')?.click()"""); await pg.wait_for_timeout(250); await look(f'{lv} seal {ln} filled')
    await b.close()
  print(f"{'OLD ' if old else ''}{vw}x{vh}: {marks} marks looked at, {len(bad)} alone on a line; {shape} card texts checked word by word; {len(errs)} errors")
  for x in bad[:6]: print('  LONE', x)
  for e in errs[:6]: print('  ERR', e[:300])
  sys.exit(1 if bad or errs else 0)
asyncio.run(main())
