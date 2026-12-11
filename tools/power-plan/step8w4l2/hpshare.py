# python3 hpshare.py WAVES : creature health per wave and the share that flies (planned + built creature health, WYRM_HP env)
import json,sys,os,subprocess
hp={'shieldbearer':175,'cragtroll':210,'galewraith':165,'rimehound':80,'wyvern':150,'cinderimp':46,'frostwitch':180,'stormhawk':55,'avalancheram':230,'icegargoyle':260,'shellback':240,'miststalker':120,'frostwyrm':1400,'reefcrab':300,'gullswarm':40,'mirrorcrab':280,'deeplurker':1100,'cragtroll':210}
fly={'gullswarm','wyvern','stormhawk','icegargoyle','frostwyrm','shrieker'}
hp['shrieker']=112
w=json.load(open(sys.argv[1]))['waves']; T=F=0
for i,x in enumerate(w,1):
    t=sum(hp[g['type']]*g['count'] for g in x['groups'])*x['hp']; f=sum(hp[g['type']]*g['count'] for g in x['groups'] if g['type'] in fly)*x['hp']
    T+=t;F+=f; print(f"W{i} health {t:.0f} fliers {100*f/t:.0f}%")
print(f"all fliers {100*F/T:.0f}%")
