# python3 hpshare.py WAVES : creature health per wave, the share that flies and the Eel Strike share (boss at draft 1,600)
import json,sys
hp={'reefcrab':300,'gullswarm':40,'mirrorcrab':280,'deeplurker':1100,'siren':170,'tiderunner':100,'barnaclebrute':360,'jellydrifter':140,'piratewraith':190,'eelstrike':150,'leviathan':1600}
fly={'gullswarm','jellydrifter','piratewraith'}
w=json.load(open(sys.argv[1]))['waves']; T=F=E=0
for i,x in enumerate(w,1):
    t=sum(hp[g['type']]*g['count'] for g in x['groups'])*x['hp']; f=sum(hp[g['type']]*g['count'] for g in x['groups'] if g['type'] in fly)*x['hp']
    e=sum(hp[g['type']]*g['count'] for g in x['groups'] if g['type']=='eelstrike')*x['hp']
    T+=t;F+=f;E+=e; print(f"W{i} hp x{x['hp']} health {t:.0f} fliers {100*f/t:.0f}% eels {100*e/t:.0f}% :: "+', '.join(f"{g['count']} {g['type']}{'(B)' if g['path']==1 else ''}{' final' if g.get('finalOnly') else ''}" for g in x['groups']))
print(f"all fliers {100*F/T:.0f}%  eels {100*E/T:.0f}%")
