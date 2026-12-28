import json,subprocess,wave,glob,numpy as np
from piper import PiperVoice, SynthesisConfig
v=PiperVoice.load(glob.glob('voice/*.onnx')[0])
S=['The last troll fell at the gate.','Max and Dan dug at the end of the mine.','The fog was thick on the dock.','Zed had to get the drone back.']
json.dump(S,open('sents.json','w'))
for i,t in enumerate(S):
  for s in (12,87,203,415,640,300):
    with wave.open('t.wav','wb') as f: v.synthesize_wav(t,f,syn_config=SynthesisConfig(speaker_id=s,length_scale=1.0))
    raw=subprocess.run(['ffmpeg','-loglevel','error','-i','t.wav','-ar','48000','-ac','1','-f','f32le','-'],capture_output=True).stdout
    x=np.frombuffer(raw,np.float32).copy(); x*=0.35/np.abs(x).max()
    n=480; r=np.array([np.sqrt((x[k:k+n]**2).mean()) for k in range(0,len(x)-n,n)]); on=np.where(r>0.006)[0]
    x=x[on[0]*n:(on[-1]+1)*n]; x.tofile(f'clips/{s}_{i}.f32'); print(i,s,round(len(x)/48000,2),end=' | ')
