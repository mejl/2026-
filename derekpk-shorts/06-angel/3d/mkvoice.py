# mkvoice.py : puts the spoken lines on the film's clock: voice.wav (sound) and voice.json (how open his mouth is, 30 times a second)
import json,os,numpy as np,soundfile as sf
from scipy.signal import resample_poly
from scipy.ndimage import gaussian_filter1d
V='/tmp/claude-0/s/249187554767/scratchpad/voice/angel/'; S='/tmp/claude-0/s/249187554767/scratchpad/angel3d/song2/'; END=249.57; SR=48000
AT=dict(pray1=.06,pray2=74.15,thanks=218.60,home=224.60)
if __name__=='__main__':
    tr=np.zeros(int(END*SR))
    for n,t in AT.items(): w,sr=sf.read(V+n+'.wav'); w=resample_poly(w,2,1); a=int(t*SR); tr[a:a+len(w)]+=w
    sf.write(S+'voice.wav',tr,SR); n=int(END*30)+1; r=np.array([np.sqrt(np.mean(tr[max(0,int((i/30-.022)*SR)):int((i/30+.022)*SR)]**2)+1e-12) for i in range(n)]); r=gaussian_filter1d(r,.7); r=np.clip((r/np.percentile(r[r>.01],88))**.75,0,1); r[r<.05]=0; json.dump(dict(A=[round(float(x),3) for x in r],at=AT),open(S+'voice.json','w')); print({k:(v,round(float(r[int(v*30):int(v*30)+90].max()),2)) for k,v in AT.items()})
