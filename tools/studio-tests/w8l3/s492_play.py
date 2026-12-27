"""S-492 in headless Chrome (Hydra Pools; Test 222). Usage: python3 s492_play.py MODE PORT, 1366 x 768. MODE: order = the word before and after a battle
order; race = SAY IT pressed as an order comes due (a word may change only before the order opens); wait = an order waits for the word on screen, at
most 12 seconds; late = the sentence clip takes 9 seconds to load (no sound may start after the card is gone). Prints what happened."""
import asyncio,json,os,re,sys,urllib.parse
T=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path[:0]=[T,T+'/w8l3']
MODE,PORT=sys.argv[1:3];sys.argv=['x','1366','768',PORT]
src=open(T+'/w8l3/w8l3_words_play.py').read().rsplit('asyncio.run(main())',1)[0];__file__=T+'/w8l3/w8l3_words_play.py';exec(src)
W.URL="http://localhost:"+PORT+"/rift-runners-studio/"
GAP="(w)=>{const e=window.__eng;e.creatures.length=0;e.spawnQueue=[];e.wave=w;e.phase='between';e.wordsUntilWave=9;e.setPaused(false);e.emitSnapshot();}"
SCR="()=>({word:null,order:[...document.querySelectorAll('[data-testid=battle-order-card]')].length,scout:document.body.innerText.includes('Scout')})"
async def order(b):
  pg=await W.open_level(b,1366,768,world=8,level=3,diff='Normal',extra_settings={'tapOnlyMode':True});await pg.wait_for_timeout(1200)
  for wv in (2,4,5):
    await pg.evaluate("()=>{window.__eng.crystals=100}")
    if await pg.locator('[data-phrase-card]').count(): await tap_right(pg)
    a=await pg.evaluate(WORD); await pg.evaluate(GAP,wv); await pg.wait_for_timeout(700)
    c=pg.locator('[data-testid="battle-order-card"]');n=await c.count()
    if not n: print('no order',wv);continue
    during=await pg.evaluate(WORD)
    for _ in range(12):
      if not await c.count(): break
      bs=c.locator('button:enabled'); k=await bs.count(); names=[(await bs.nth(i).inner_text()).strip() for i in range(k)]
      if _==0: print(names)
      await bs.nth(min(_,k-1)).click(); await pg.wait_for_timeout(500)
    await pg.wait_for_timeout(600); print('wave',wv,'word before',a,'under the card',during,'after',await pg.evaluate(WORD),'crystals',await crystals(pg)); await pg.screenshot(path=f'{OUT}/order_{wv}.png')
  await pg.context.close()
async def late(b):
  st={'slow':False}
  async def route(r):
    u=r.request.url
    if u.endswith('/health'): await r.fulfill(status=200,content_type='application/json',body=json.dumps({'ok':True,'region':'test'}))
    elif '/passage' in u:
      ref=urllib.parse.unquote(u.split('ref=')[1]); st['slow']=True; await r.fulfill(status=200,content_type='application/json',body=json.dumps({'ok':True,'words':[dict(w=w,accuracy=95,error='None',phonemes=[]) for w in re.findall('[a-z]+',ref.lower())]}))
    else: await r.continue_()
  async def snd(r):
    if st['slow']: await asyncio.sleep(9)
    await r.continue_()
  async def bg(ctx):
    await ctx.route(re.compile('.*rift-runners-speech.*'),route); await ctx.route(re.compile(r'.*words2/sprite.*'),snd)
  init="window.__log=[];const o=AudioBufferSourceNode.prototype.start;AudioBufferSourceNode.prototype.start=function(...a){window.__log.push([Math.round(performance.now()),+(this.buffer?this.buffer.duration:0).toFixed(2)]);return o.apply(this,a)}"
  pg=await W.open_level(b,1366,768,world=8,level=3,diff='Normal',extra_settings={'speakFirst':0},before_goto=bg,init_script=init);await pg.wait_for_timeout(1200);await pg.evaluate("()=>{window.__eng.paused=true}")
  await to_phrase(pg);q=await pg.evaluate(CH);await pg.locator('[data-phrase-mic]').click()
  for _ in range(30):
    await pg.wait_for_timeout(200)
    if (await pg.evaluate(CARD) or {}).get('mic')=='reading':break
  await pg.wait_for_timeout(1000);await pg.evaluate("()=>{window.__log=[];window.__t=performance.now()}");await pg.locator('[data-phrase-mic]').click();gone=None
  for i in range(70):
    await pg.wait_for_timeout(200)
    if gone is None and not await pg.locator('[data-phrase-card]').count(): gone=(i+1)*.2
  print('sentence',q['text'],'| card gone after',gone,'s | sounds started [s, length]',await pg.evaluate("()=>window.__log.map(x=>[(x[0]-window.__t)/1000,x[1]])"),'| word now',await pg.evaluate(WORD))
  await pg.context.close()
async def race(b):
  # the mic is open or just pressed when the order comes; the answer takes 1.5 s
  async def route(r):
    u=r.request.url
    if u.endswith('/health'): await r.fulfill(status=200,content_type='application/json',body=json.dumps({'ok':True,'region':'test'}))
    elif '/check' in u: await asyncio.sleep(1.5); await r.fulfill(status=200,content_type='application/json',body=json.dumps(reply('confirm',[(p,92) for p in ('k','\u0259','n','f','\u025d','m')],True)))
    else: await r.continue_()
  async def bg(ctx): await ctx.route(re.compile('.*rift-runners-speech.*'),route)
  for name,gap in (('order same moment as SAY IT',0),('order 40 ms after',40),('order while the mic is open',900),('order while checking',3500)):
    pg=await W.open_level(b,1366,768,world=8,level=3,diff='Normal',before_goto=bg);await pg.wait_for_timeout(1000);await swap(pg,'confirm')
    await pg.evaluate("(a)=>{const [ms,W]=a;const w=eval(W);window.__tl=[];const t0=performance.now();const g=()=>{const e=window.__eng;e.creatures.length=0;e.spawnQueue=[];e.wave=2;e.phase='between';e.wordsUntilWave=9;e.crystals=100;e.setPaused(false);e.emitSnapshot()};[...document.querySelectorAll('button')].find(b=>/SAY IT/.test(b.innerText)).click();ms?setTimeout(g,ms):g();setInterval(()=>{const s=w()+(document.querySelector('[data-testid=battle-order-card]')?' [ORDER]':'')+(document.querySelector('[data-phrase-card]')?' (sentence)':'');const l=window.__tl;if(!l.length||l[l.length-1][1]!==s)l.push([Math.round(performance.now()-t0),s])},60)}",[gap,WORD])
    await pg.wait_for_timeout(8500);print(name,await pg.evaluate("()=>window.__tl"));await pg.context.close()
async def wait(b):
  g="()=>{const e=window.__eng;e.creatures.length=0;e.spawnQueue=[];e.wave=2;e.phase='between';e.wordsUntilWave=9;e.crystals=100;e.setPaused(false);e.emitSnapshot()}"
  O="()=>document.querySelectorAll('[data-testid=battle-order-card]').length"
  pg=await W.open_level(b,1366,768,world=8,level=3,diff='Normal',extra_settings={'tapOnlyMode':True});await pg.wait_for_timeout(1000);await swap(pg,'confirm');await pg.wait_for_timeout(1500);await pg.evaluate(g);await pg.wait_for_timeout(1500);a=await pg.evaluate(O);await right(pg,'confirm');await pg.wait_for_timeout(400);print('covers a word being read',a,'| opens once it is forged',await pg.evaluate(O));await pg.context.close()
  pg=await W.open_level(b,1366,768,world=8,level=3,diff='Normal',extra_settings={'tapOnlyMode':True});await pg.wait_for_timeout(1000);await swap(pg,'confirm');await pg.wait_for_timeout(1500);await pg.evaluate(g);t=0
  while not await pg.evaluate(O) and t<15: await pg.wait_for_timeout(500);t+=.5
  print('nobody reads: order opens after about',t+1.5,'s; word under it',await pg.evaluate(WORD));await pg.context.close()
async def go():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream']);await globals()[MODE](b);await b.close()
asyncio.run(go())
