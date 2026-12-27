# s490_boat_play.py W H [PORT]: the Net Boat in Hydra Pools in headless Chrome, 6 checks. SHOTS = picture folder.
import sys,os,json,asyncio
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,R)
from playwright.async_api import async_playwright
import w3l2_open as W
W.URL=f"http://localhost:{sys.argv[3] if len(sys.argv)>3 else 8765}/rift-runners-studio/"
Wd,Ht=int(sys.argv[1]),int(sys.argv[2]);O=os.environ.get('SHOTS','/tmp')+'/'
src=open(R+'/w7l5/w7l5_play.py').read();ns={};exec(src[src.index('CLEAR = '):src.index('def counts')],ns)
n=[0,0]
def ck(t,ok,x=''):
  n[0]+=1;n[1]+=bool(ok);print('ok  ' if ok else 'FAIL',t,'' if ok else x)
async def main():
 async with async_playwright() as p:
  b=await p.chromium.launch();pg=await W.open_level(b,Wd,Ht,world=8,level=3)
  await pg.wait_for_timeout(700);bt=await W.btns(pg)
  r=await pg.evaluate("""()=>{const e=window.__eng;e.crystals=99999;const f=(u,v,t)=>{const r=e.evaluateFreePlacement(u*1600,v*900,t);return [r.valid,r.reason||'']};
   return {has:e.level.defenders.includes('net'),mid:f(.45,.5,'net'),west:f(.3,.49,'net'),east:f(.6,.49,'net'),land:f(.52,.3,'net'),rim:f(.71,.5,'net'),archer:f(.45,.5,'archer'),archerRim:f(.5,.36,'archer'),north:f(.52,.3,'starfall')}}""")
  ck('offered; boat fits west, middle and east',r['has'] and r['mid'][0] and r['west'][0] and r['east'][0],r)
  ck('boat refused on land and on the rim: Boats go on deep water',all(not r[k][0] and r[k][1]=='Boats go on deep water' for k in('land','rim')),r)
  ck('other towers still refused in the pool and on the rim',not r['archer'][0] and not r['archerRim'][0],r);print('   messages',r['archer'],r['archerRim'])
  await pg.evaluate(ns['CLEAR']);c=[]
  for u,v in((.3,.49),(.6,.49),(.45,.5)):
   c.append(await pg.evaluate("""([u,v])=>{const e=window.__eng;const q=e.evaluateFreePlacement(u*1600,v*900,'net');const pad={id:'t'+Math.random(),kind:'tower',x:u*1600,y:v*900,s:0,def:null};e.pads.push(pad);e.placeDefender(pad,'net');return e.defenders.filter(d=>d.type==='net').length}""",[u,v]))
  ck('at most 2 boats',c==[1,2,2],c)
  s=await pg.evaluate("""()=>{const e=window.__eng;const L=e.paths[0];let best=[1e9,0];for(let s=.1;s<.9;s+=.01){const q=L.pointAt(s);const d=Math.hypot(q.x-480,q.y-441);if(d<best[0])best=[d,s]}return best}""")
  for k,t,d in(('h','rifthydra',0),('s','shadelord',.02),('j','jettrooper',.04)): await pg.evaluate(ns['SPAWN'],[k,t,s[1]+d])
  await pg.wait_for_timeout(900)
  sl=await pg.evaluate("()=>Object.fromEntries(Object.entries(window.__c).map(([k,c])=>[k,[c.slowMult,c.slowTimer]]))")
  ck('nets slow the Hydra, the hidden Shade Lord and a flier',all(v[1]>0 and v[0]<=.51 for v in sl.values()),sl)
  await pg.screenshot(path=f'{O}boat_{Wd}.png')
  er=[x for x in pg._errs if not any(k in x for k in('Failed to load resource','ERR_','fonts.g'))];ck('console clean',not er,er[:3])
  lo=[x for x in bt if 'Loadout' in x];print('   loadout button',lo[:2])
  await b.close();print(f'{n[1]} of {n[0]} at {Wd}x{Ht}')
asyncio.run(main())
