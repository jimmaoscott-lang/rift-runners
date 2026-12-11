# python3 hpshare.py WAVES : creature health per wave and the share that flies
import json,sys
hp={'reefcrab':300,'gullswarm':40,'mirrorcrab':280,'deeplurker':1100,'siren':170,'tiderunner':100,'wyvern':150,'icegargoyle':260,'cragtroll':210,'rimehound':80,'galewraith':165,'shellback':240}
fly={'gullswarm','wyvern','icegargoyle','stormhawk'}
w=json.load(open(sys.argv[1]))['waves']; T=F=0
for i,x in enumerate(w,1):
    t=sum(hp[g['type']]*g['count'] for g in x['groups'])*x['hp']; f=sum(hp[g['type']]*g['count'] for g in x['groups'] if g['type'] in fly)*x['hp']
    T+=t;F+=f; print(f"W{i} health {t:.0f} fliers {100*f/t:.0f}%")
print(f"all fliers {100*F/T:.0f}%")
