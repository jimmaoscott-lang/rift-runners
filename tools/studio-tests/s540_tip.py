"""The crystal gauge tip. python3 -I tip.py PORT W H TAG. Injects a stand-in clip for the three new ui keys (they are not recorded yet)."""
import asyncio,json,re,sys
from playwright.async_api import async_playwright
PORT,Wd,Ht,TAG=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
src=open(__import__('os').path.join(__import__('os').environ.get('TESTS','.'),'s139_140_killcap.py')).read()
sys.argv=['x',str(Wd),str(Ht),TAG,PORT]
src=src.replace('''await pg.get_by_role("button", name=f"World {world}:"''','''await pg.get_by_role("button", name="I don't have a code").first.click(); await pg.wait_for_timeout(400); await pg.get_by_role("button", name=f"World {world}:"''',1)
ns={}; exec(src[:src.index('PARTS = os.environ')],ns)
INIT=r"""window.__v=[]; const o=AudioBufferSourceNode.prototype.start; AudioBufferSourceNode.prototype.start=function(w,off,dur){ if(dur&&off!==undefined&&dur>0.3){const e={k:'clip',s:performance.now(),d:dur*1000}; e.e=e.s+e.d; window.__v.push(e); this.addEventListener('ended',()=>{e.e=Math.min(e.e,performance.now())}); const st=this.stop.bind(this); this.stop=(...a)=>{e.e=Math.min(e.e,performance.now());return st(...a)}} return o.apply(this,arguments)};
if(window.speechSynthesis){speechSynthesis.speak=u=>{window.__v.push({k:'robot',s:performance.now(),e:performance.now()+4000,t:u.text}); setTimeout(()=>u.onend&&u.onend(),4000)}; }"""
FULL="()=>{const e=window.__eng; if(e.phase!='wave') e.callWave(); e.waveKillCrystals=100000; e.waveKillCrystals=e.level.worldId=='w8'?80:40; e.emitSnapshot&&e.emitSnapshot()}"
TIPON="()=>!!document.querySelector('[data-testid=kill-cap-tip]')"
def over(v): return [(a['k'],b['k'],b.get('t','')[:40],round(min(a['e'],b['e'])-b['s'])) for i,a in enumerate(v) for b in v[i+1:] if b['s']<a['e']-30]
async def scene(b,name):
    ctx=await ns['new_ctx'](b); await ctx.add_init_script(INIT)
    async def man(r):
        x=await r.fetch(); j=await x.json(); d=j['en']['rule.softc.v1']; j['en'].update({'tip.killCap.v1':[d[0],5.0],'hud.killFull.v1':[d[0],1.2],'hud.killCrystals.v1':[d[0],0.8]}); await r.fulfill(json=j)
    await ctx.route('**/audio/ui/manifest.json*',man)
    pg=await ns['open_level'](ctx,2,2); await pg.wait_for_timeout(1200); o={}
    if name=='gauge':
        await pg.locator('[data-testid=kill-crystal-gauge]').click(); await pg.wait_for_timeout(1500); await pg.evaluate("()=>{window.__eng.callWave&&0}")
        o['v']=[(x['k'],round(x.get('d',0)),x.get('t')) for x in await pg.evaluate('window.__v')]; o['label']=await pg.locator('[data-testid=kill-crystal-gauge]').inner_text()
    else:
        if name=='voice':  # a recorded line is playing when the gauge fills
            await pg.evaluate("()=>{const b=[...document.querySelectorAll('button')].find(b=>/^Rune Forge$/i.test(b.innerText.trim())); window.__fb=!!b}")
            btn=pg.locator('aside button').first; o['btn']=(await btn.inner_text())[:30]
            await btn.click(); await pg.wait_for_timeout(120)
        if name=='pause': await pg.evaluate("()=>window.__eng.setPaused(true)")
        t_full=await pg.evaluate('performance.now()'); await pg.evaluate(FULL)
        if name=='pause':
            await pg.evaluate("()=>window.__eng.setPaused(true)"); await pg.wait_for_timeout(2500); o['open while paused']=await pg.evaluate(TIPON); await pg.evaluate("()=>window.__eng.setPaused(false)")
        t=0
        while t<16000 and not await pg.evaluate(TIPON): await pg.wait_for_timeout(100); t+=100
        o['opened after ms']=t if t<16000 else None; await pg.wait_for_timeout(700); o['text']=await pg.evaluate("()=>[...document.querySelectorAll('[data-testid=kill-cap-tip] p')].map(p=>p.innerText)")
        o['held']=await pg.evaluate('window.__eng.externalHold'); await pg.screenshot(path=f'tip_{TAG}_{name}.png')
        v=await pg.evaluate('window.__v'); o['voices']=[(x['k'],round(x['s']-t_full),round(x['e']-t_full),(x.get('t') or '')[:30]) for x in v]; o['overlap']=over(v)
        await pg.locator('[data-testid=kill-cap-tip-ok]').click(); await pg.wait_for_timeout(1500); o['after OK: open, held, saved']=[await pg.evaluate(TIPON),await pg.evaluate('window.__eng.externalHold'),await pg.evaluate(ns['SAVED'])]
    o['errs']=pg._errs[:3]; await ctx.close(); print(TAG,name,json.dumps(o))
async def m():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']); r=await asyncio.gather(*[scene(b,n) for n in __import__('os').environ.get('SC','voice,plain,pause,gauge').split(',')],return_exceptions=True); print([repr(x)[:300] for x in r if x]); await b.close()
asyncio.run(m())
