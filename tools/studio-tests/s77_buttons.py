"""S-77: Teacher Mode one-word playtest buttons. Usage: python3 -I s77_buttons.py W H LEVEL(1|3) WORLD DIFF"""
import asyncio, json, re, sys
sys.path.insert(0, '/home/claude/rift-runners/tools/studio-tests')
from w3l2_open import *
from playwright.async_api import async_playwright
W,H,level,world,diff=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
PANEL=r"""()=>{ for(const el of document.querySelectorAll('*')){ const k=Object.keys(el).find(k=>k.startsWith('__reactFiber')); if(!k) continue; let f=el[k];
 while(f){ if(f.memoizedProps && f.memoizedProps.onMegaForge && f.memoizedProps.onRuleHold){ if(f.alternate){ const root=(()=>{let r=f;while(r.return)r=r.return;return r.stateNode})(); let cur=root.current; const st=[cur]; while(st.length){const n=st.pop(); if(n===f||n===f.alternate){f=n;break} if(n.child)st.push(n.child); if(n.sibling)st.push(n.sibling);} }
   let h=f.memoizedState; let stats=null, queue=null; const states=[]; while(h){const v=h.memoizedState; if(v&&typeof v==='object'&&'current' in v){const c=v.current; if(c&&typeof c==='object'&&'forged' in c&&'practice' in c) stats=c; if(Array.isArray(c)&&(c.length===0||c[0]&&c[0].w)) (queue=queue||[]).push(c.map(x=>x.w));} states.push(v); h=h.next;}
   return {stats:stats&&JSON.parse(JSON.stringify(stats)), queues:queue}; } f=f.return; } } return null; }"""
ENG="()=>{const e=window.__eng; const k='"+KEY+"'; const s=JSON.parse(localStorage.getItem(k)||'{}'); return {crystals:e.crystals, until:e.wordsUntilWave, banked:e.wordsBankedInWave, phase:e.phase, wave:e.wave, lv:(s.levelPatterns||{})[e.level.id]||null}}"
def locks(lv): return {k:(sum(v['reads'][-12:]),len(v['reads']),v['locked']) for k,v in (lv or {}).items()}
async def main():
  async with async_playwright() as pw:
    b=await pw.chromium.launch(executable_path="/usr/bin/google-chrome")
    hook="window.__mic=0; if(navigator.mediaDevices){const g=navigator.mediaDevices.getUserMedia; navigator.mediaDevices.getUserMedia=function(){window.__mic++; return g.apply(this,arguments)}}"
    orig=b.new_context
    async def nc(**kw):
      c=await orig(**kw); await c.add_init_script(hook); return c
    b.new_context=nc
    pg=await open_level(b,W,H,world=world,level=level,diff=diff)
    await pg.wait_for_timeout(800)
    async def playrow(): return [t for t in await btns(pg) if re.match(r"(1st try|2nd try|2 misses|Wave 3s|Fluent \+|Steady|Guided)",t)]
    print('picked',pg._picked,await pg.evaluate("()=>window.__eng.level.id"))
    print('student row:',await playrow())
    await pg.locator("button",has_text=re.compile(r"^\s*Settings\s*$")).first.click() if await pg.locator("button",has_text=re.compile(r"^\s*Settings\s*$")).count() else await pg.get_by_role("button",name=re.compile("Settings")).first.click()
    await pg.wait_for_timeout(500)
    await pg.get_by_role("button",name=re.compile("Teacher Tools")).first.click(); await pg.wait_for_timeout(300)
    inp=pg.locator("input[type=password], input[type=text]").last; await inp.fill("rift2026"); await inp.press("Enter"); await pg.wait_for_timeout(400)
    await pg.get_by_role("button",name="Done",exact=True).first.click(); await pg.wait_for_timeout(600)
    print('teacher row:',await playrow())
    await pg.screenshot(path=f'/home/claude/tests/shots/s77_{world}{level}_{diff}_{W}.png')
    box=await pg.evaluate("()=>[...document.querySelectorAll('button')].filter(e=>/^(1st try|2nd try|2 misses)/.test(e.innerText)).map(e=>{const r=e.getBoundingClientRect(); const t=document.elementFromPoint(r.x+r.width/2,r.y+r.height/2); return {x:Math.round(r.x),bottom:Math.round(r.bottom),h:Math.round(r.height),clickable:e.contains(t)}})")
    print('boxes',box,'viewport h',H)
    async def press(label):
      before=await pg.evaluate(ENG); pb=await pg.evaluate(PANEL)
      btn=pg.locator("button",has_text=re.compile("^"+label)).first
      txt=(await btn.inner_text()).replace('\n',' ')
      await btn.click(); await pg.wait_for_timeout(450)
      a=await pg.evaluate(ENG); pa=await pg.evaluate(PANEL)
      body=await pg.inner_text('body')
      dlg=await pg.evaluate("()=>[...document.querySelectorAll('[role=dialog],[aria-modal=true]')].filter(e=>e.offsetParent!==null||getComputedStyle(e).position==='fixed').map(e=>(e.getAttribute('aria-label')||e.innerText.slice(0,40)))")
      s=pa['stats'] or {}
      print(f"{txt:16} paid {a['crystals']-before['crystals']:>4} until {before['until']}->{a['until']} banked {a['banked']} {a['phase']} forged {s.get('forged')} first {s.get('firstTry')} miss {s.get('misses')} practice {len(s.get('practice',[]))} queue {[len(q) for q in (pa['queues'] or [])]} locks {locks(a['lv'])} dlg {dlg}")
    for i in range(8): await press('1st try')
    for i in range(3): await press('1st try')
    await press('2nd try'); await press('1st try'); await press('2 misses')
    for i in range(7): await press('1st try')
    for i in range(3): await press('2 misses')
    pa=await pg.evaluate(PANEL); print('final stats',pa)
    print('mic calls',await pg.evaluate("()=>window.__mic"))
    await pg.screenshot(path=f'/home/claude/tests/shots/s77after_{world}{level}_{diff}_{W}.png')
    print('errors',[x for x in pg._errs if 'Failed to load' not in x and 'fonts.g' not in x][:5])
    await b.close()
asyncio.run(main())
