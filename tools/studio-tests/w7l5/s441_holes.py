# white pixels left inside each cut-out sprite, asked of the game itself: python3 holes.py PORT
import asyncio,sys
import os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.async_api import async_playwright
import w3l2_open as W
async def one(b,port):
  W.URL=f"http://localhost:{port}/rift-runners-studio/"; pg=await W.open_level(b,1366,768,world=7,level=5,diff='Normal'); await pg.wait_for_timeout(1500)
  print(port, await pg.evaluate("() => Object.fromEntries(Object.entries(window.__eng.sprites.sprites).filter(([k])=>['phasesniper','vaultdrake','vaultkeeper'].includes(k)).map(([k,s])=>{const c=s.canvas,d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let w=0,a=0;for(let i=0;i<d.length;i+=4){if(d[i+3]>200){a++;if(Math.min(d[i],d[i+1],d[i+2])>=225&&Math.max(d[i],d[i+1],d[i+2])-Math.min(d[i],d[i+1],d[i+2])<=22)w++;}}return[k,{white:w,solid:a}];}))"))
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    for port in (8765,8766): await one(b,port)
    await b.close()
asyncio.run(main())
