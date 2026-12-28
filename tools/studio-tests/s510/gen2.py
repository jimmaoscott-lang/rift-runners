import json,subprocess,wave,glob,numpy as np
from piper import PiperVoice, SynthesisConfig
v=PiperVoice.load(glob.glob('voice/*.onnx')[0]); M=[]
for i,(ref,said,want) in enumerate([('The last troll fell at the gate.','The fast troll fell at the gate.','last'),('The last troll fell at the gate.','The last troll fell at the.','gate'),('The last troll fell at the gate.','The last troll fell at the goat.','gate'),('Max and Dan dug at the end of the mine.','Tim and Dan dug at the end of the mine.','max'),('The fog was thick on the dock.','The fog was thick on the duck.','dock'),('Zed had to get the drone back.','Had to get the drone back.','zed')]):
  for s in (12,87,203,415):
    with wave.open('t2.wav','wb') as f: v.synthesize_wav(said,f,syn_config=SynthesisConfig(speaker_id=s,length_scale=1.0))
    x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i','t2.wav','-ar','48000','-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32).copy(); x*=0.35/abs(x).max(); r=np.array([np.sqrt((x[k:k+480]**2).mean()) for k in range(0,len(x)-480,480)]); on=np.where(r>.006)[0]; x=x[on[0]*480:(on[-1]+1)*480]; f=f'clips/w{i}_{s}.f32'; x.tofile(f); M.append(dict(ref=ref,said=said,want=want,f=f))
json.dump(M,open('wrong.json','w'))
