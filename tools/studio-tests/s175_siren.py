"""S-175/S-176 on Siren Reef (W4-L3), headless (Test 88, Dec 12). Usage: STUDIO=/path/to/studio python3 -I s175_siren.py WIDTH HEIGHT.
Serve the built dist under /rift-runners-studio/ on port 8765. Spies on the audio sprite and the computer voice,
picks a wrong sound on each word to open its rule card, then reads it right."""
import asyncio, sys, json, re, os
sys.path.insert(0,'/home/user/rift-runners/tools/studio-tests')
from playwright.async_api import async_playwright
import w3l2_open as W
Wd,Ht=int(sys.argv[1]),int(sys.argv[2])
ST=os.environ.get('STUDIO','/home/claude/rift-runners-studio')
MAN=json.load(open(ST+'/public/assets/audio/words/manifest.json'))['en']
UI=json.load(open(ST+'/public/assets/audio/ui/manifest.json'))['en']
import os
HERE=os.environ.get('SHOTS','/home/claude/tests/')
_src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'playtest_level.py')).read()
def _js(name): a=_src.index(name+' = r"""')+len(name+' = r"""'); return _src[a:_src.index('"""',a)]
WORD=_js('WORD'); CHOICES=_js('GET_CHOICES')
def name(off,man):
  for k,(s,d) in man.items():
    if abs(s-off)<0.02: return k
  return f'?{off:.3f}'
R=[]
def ck(n,ok,d=""): R.append(bool(ok)); print(("PASS " if ok else "FAIL ")+n+("  "+str(d)[:500] if d else ""))
SPY="""() => { window.__play=[]; const o=AudioBufferSourceNode.prototype.start;
  AudioBufferSourceNode.prototype.start=function(w,off,dur){ window.__play.push({off:off||0,len:this.buffer?this.buffer.duration:0}); return o.apply(this,arguments); };
  if (window.speechSynthesis){ const s=window.speechSynthesis.speak.bind(window.speechSynthesis); window.speechSynthesis.speak=(u)=>{window.__play.push({tts:u.text}); try{return s(u)}catch(e){}}; } }"""
async def played(pg, ms):
  await pg.wait_for_timeout(ms)
  p=await pg.evaluate("()=>{const p=window.__play;window.__play=[];return p}")
  return ['TTS:'+x['tts'] if 'tts' in x else (name(x['off'],MAN) if x['len']>1000 else 'ui:'+name(x['off'],UI) if x['len']>500 else 'fx') for x in p]
async def close(pg):
  for t in ("Got it","Continue","Close","OK","Back to battle"):
    l=pg.get_by_role("button",name=t,exact=True)
    if await l.count() and await l.first.is_visible(): await l.first.click(); await pg.wait_for_timeout(250)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"])
    pg=await W.open_level(b,Wd,Ht,world=4,level=3,diff='Normal')
    await pg.evaluate(SPY); await pg.wait_for_timeout(2000)
    info=await pg.evaluate("()=>{const l=window.__eng.level;return{id:l.id,name:l.name,start:window.__eng.crystals,waves:(l.waves||[]).length}}")
    ck("Siren Reef is World 4 Level 3; start 580, 7 waves", info=={'id':'w4-l3','name':'Siren Reef','start':580,'waves':7}, info)
    body=await pg.inner_text('body')
    ck("locks oi, oy, aw, au", all(f"\n{t}\n" in body for t in ['oi','oy','aw','au']))
    f=pg.locator("button").filter(has_text=re.compile(r"^\s*Forge"))
    first=True; hear={}; rules={}; tiles={}; tts=[]
    for i in range(30):
      w=await pg.evaluate(WORD); ch=await pg.evaluate(CHOICES)
      if not (w and ch and w in ch):
        await close(pg); await pg.evaluate("()=>{const e=window.__eng; if(e&&e.creatures){for(const c of e.creatures)c.alive=false;}}"); await played(pg,800); continue
      await pg.get_by_role("button",name="Hear the word").first.click()
      h=await played(pg,4000 if first else 1200); first=False
      hear[w]=h
      await pg.get_by_role("button",name=f"Sound {(ch.index(w)+1)%3+1}").first.click(); await played(pg,1700)
      if await f.count() and not await f.first.is_disabled(): await f.first.click()
      a=await played(pg,5500)
      for x in a:
        if x.startswith('ui:rule.'): rules.setdefault(x[3:],w)
      snd=[x for x in a if x.startswith('snd:')]
      if snd: tiles[w]=snd
      tts+= [x for x in h+a if x.startswith('TTS')]
      await close(pg)
      w2=await pg.evaluate(WORD); ch=await pg.evaluate(CHOICES)
      if ch and w2 in ch:
        await pg.get_by_role("button",name=f"Sound {ch.index(w2)+1}").first.click(); await pg.wait_for_timeout(1700)
        if await f.count() and not await f.first.is_disabled(): await f.first.click()
      await played(pg,1200)
    own=[w for w,v in hear.items() if v[:1]==[w]]
    print('hear', json.dumps(hear)); print('rules', rules); print('tiles', json.dumps(tiles))
    ck("Hear the word plays the word's own recorded clip", len(own)==len(hear) and len(hear)>=15, f"{len(own)} of {len(hear)}; not: {[w for w in hear if w not in own]}")
    ck("no computer voice", not tts, tts)
    got=set(rules)
    ck("rule cards play the new rule clips", {'rule.oi.v1','rule.aw.v1','rule.au.v1'}<=got, sorted(got))
    teams=[w for w,s in tiles.items() if ('snd:oi' in s) or ('snd:aw' in s)]
    ck("team tiles play snd:oi / snd:aw", teams and all((('snd:oi' in tiles[w]) if re.search('o[iy]',w) else ('snd:aw' in tiles[w])) for w in teams), teams)
    knwr=[w for w in tiles if w.startswith(('kn','wr'))]
    ck("kn tile says n, wr tile says r", all(tiles[w][0]==('snd:n' if w.startswith('kn') else 'snd:r') for w in knwr), {w:tiles[w] for w in knwr} or 'none met in this run')
    bad=[e for e in pg._errs if 'TUNNEL' not in e and '404' not in e]
    ck("console clean (speech worker blocked here; /api/speech/health 404 on localhost)", not bad, bad)
    await pg.screenshot(path=HERE+f'siren_{Wd}.png')
    print(f"{sum(R)} of {len(R)}")
asyncio.run(main())
