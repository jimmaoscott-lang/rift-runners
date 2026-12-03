import re,sys
from PIL import Image, ImageDraw
src=open('/home/claude/rift-runners-studio/src/data/level1.ts').read()
i=src.index("export const W3_LEVEL2"); block=src[i:i+8000]
polys=re.findall(r"points: (\[\[.*?\]\]), label: '([^']+)'",block)
path=eval(re.search(r"pathUv: (\[[\s\S]*?\n  \]),",block).group(1))
img=Image.open('/home/claude/rift-runners-studio/src/assets/images/map_w3_l2_stonewatch_pass_1796265861378.jpg').convert('RGBA')
W,H=img.size; ov=Image.new('RGBA',img.size,(0,0,0,0)); d=ImageDraw.Draw(ov)
for pts,lab in polys:
  p=[(x*W,y*H) for x,y in eval(pts)]; d.polygon(p,fill=(255,0,0,70),outline=(255,0,0,255))
  cx=sum(a for a,b in p)/len(p); cy=sum(b for a,b in p)/len(p); d.text((cx,cy),lab,fill=(255,255,255,255))
d.line([(x*W,y*H) for x,y in path],fill=(0,255,255,255),width=5)
for x,y in path: d.ellipse([x*W-5,y*H-5,x*W+5,y*H+5],fill=(255,255,0,255))
d.rectangle([0,H*0.82,W*0.28,H],outline=(255,255,0,255),width=3)
Image.alpha_composite(img,ov).convert('RGB').save('overlay_w3l2.png')
img.convert('RGB').save('raw_w3l2.png'); print(img.size)
