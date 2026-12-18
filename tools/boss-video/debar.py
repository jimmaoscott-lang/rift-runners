import sys,re,subprocess
from PIL import Image
src,ytxt,out=sys.argv[1:4]
ys=[int(x) for x in re.findall(r'cropdetect.y=(\d+)',open(ytxt).read())]
W,H=1280,720
dec=subprocess.Popen(['ffmpeg','-v','error','-i',src,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','24','-i','-','-c:v','libx264','-crf','12','-preset','slow','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
i=0;fixed=0
while True:
    b=dec.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    y=ys[i] if i<len(ys) else 0
    if y>0:
        y+=3
        h=H-2*y; w=round(h*16/9); x=(W-w)//2
        im=Image.frombytes('RGB',(W,H),b).crop((x,y,x+w,y+h)).resize((W,H),Image.LANCZOS)
        b=im.tobytes(); fixed+=1
    enc.stdin.write(b); i+=1
enc.stdin.close(); enc.wait()
print('frames',i,'fixed',fixed)
