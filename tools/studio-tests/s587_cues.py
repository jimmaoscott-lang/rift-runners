"""S-587 check: in a cutscene the second caption comes up when its own words begin (src/data/cutsceneCues.ts), and the
trimmed clips of S-586 start speaking at once. Plays the victory scenes (and the opening) of the levels given, with the real
sound, and reads the clip's own clock at the moment the second caption shows. Pass: within 0.1 s before and 0.6 s after the
table's time (the browser reports the clock about four times a second).
Usage: W=7 STUDIO=<studio copy> python3 -I s587_cues.py WIDTH HEIGHT PORT [levels]. Serve dist under /rift-runners-studio/."""
import os, sys, json, re, asyncio, subprocess
W = os.environ.get('W', '7'); STUDIO = os.environ['STUDIO']
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 's283_w5_video.py')).read(); exec(src[:src.index('async def main():')])
LV = [int(x) for x in (sys.argv[4] if len(sys.argv) > 4 else '2').split(',')]
dump = "import { CUTSCENE_SCRIPTS } from '%s/src/data/cutsceneScripts.ts'; import { CUTSCENE_CUES } from '%s/src/data/cutsceneCues.ts'; console.log(JSON.stringify([CUTSCENE_SCRIPTS, CUTSCENE_CUES]));" % (STUDIO, STUDIO)
open('/tmp/_s587_dump.mts', 'w').write(dump)
SCR, CUES = json.loads(subprocess.run(['npx', 'tsx', '/tmp/_s587_dump.mts'], cwd=STUDIO, capture_output=True, text=True, check=True).stdout)
HOOK = "()=>{ if(window.__A) return; window.__A=window.Audio; window.__auds=[]; window.Audio=function(...a){const e=new window.__A(...a); window.__auds.push(e); return e;}; window.Audio.prototype=window.__A.prototype; }"
POLL = """([id, cap2])=>{ const e=[...window.__auds].reverse().find(x=>x.src.includes(id)); if(!e) return null;
  return [e.currentTime, e.duration, document.body.innerText.includes(cap2), e.ended]; }"""
async def scenes(pg, lvl, kind, beats):
  for i, b in enumerate(beats):
    cue = CUES.get(b['id']); seen = None; dur = None; first = None
    for _ in range(600):
      r = await pg.evaluate(POLL, [b['id'], b['captions'][1][:40] if len(b['captions']) > 1 else '\u0000'])
      if r:
        dur = r[1]
        if first is None and r[0] > 0: first = r[0]
        if r[2] and seen is None: seen = r[0]
        if r[3] or (seen is not None): break
      await pg.wait_for_timeout(60)
    if cue:
      ck(f"W{W}-L{lvl} {kind} scene {i+1} ({b['id']}): the clip has the table's length", dur is not None and abs(dur - cue[1]) <= 0.75, [dur, cue[1]])
      ck(f"W{W}-L{lvl} {kind} scene {i+1}: second caption at {cue[0]} s of the clip", seen is not None and cue[0] - 0.1 <= seen <= cue[0] + 0.6, seen)
    nx = pg.get_by_role("button", name=re.compile(r"^(Next|Start Level|Start Battle|Continue|Results|Enter|Begin|To battle|See|Finish)", re.I)).filter(visible=True)
    await nx.first.click(timeout=3000); await pg.wait_for_timeout(300)
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
    for lvl in LV:
      sc = SCR[f'w{W}-l{lvl}']
      for kind in ('open', 'vic'):
        if kind == 'vic' and not sc['victory']: continue
        pg = await seeded_ctx(b, []); await pg.evaluate(HOOK)
        if kind == 'open':
          await pg.get_by_role("button", name=f"World {W}:", exact=False).first.click(); await pg.wait_for_timeout(300)
          await pg.evaluate("(n)=>{const b=[...document.querySelectorAll('button')].find(e=>e.offsetParent && (e.innerText.trim().startsWith(n+' ')||e.innerText.trim().startsWith(n+'\\n'))); if(b) b.click();}", str(lvl)); await pg.wait_for_timeout(300)
          await pg.get_by_role("button", name=re.compile(r"Opening|Cutscene|Play Level|Start Level|Story", re.I)).filter(visible=True).first.click()
          await scenes(pg, lvl, kind, sc['opening'])
        else:
          await start_battle(pg, int(W), lvl, "Easy"); await end_battle(pg, True); await report_next(pg)
          await scenes(pg, lvl, kind, sc['victory'])
        ck(f"W{W}-L{lvl} {kind}: no console errors", not pg._errs, pg._errs[:3])
        await pg.context.close()
    await b.close()
  print(f"{sum(R)} of {len(R)}")
asyncio.run(main())
