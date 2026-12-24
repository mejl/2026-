# voice.py <out folder> : the spoken lines. Free voices from Kokoro-82M (Apache 2.0): "Adam" (am_adam) for the Christian, "Jessica" (af_jessica) for his Jewish friend.
# voice.py <out folder> <clip> : her lines come from a recording instead (sound or video with her lines in this order and a pause between them)
# Run from the folder that holds say.py and m/ (model files, not stored here). Writes voice.wav (48 kHz), voice_him.wav (only the Christian) and voice.js (how loud each one is on every film frame, for the mouths)
import sys,json,subprocess,numpy as np,soundfile as sf
sys.path.insert(0,'.'); import say as K
from scipy.signal import resample_poly,butter,sosfilt
SR=48000; OUT=sys.argv[1]; DUR=42.6; V={n:np.fromfile(f'm/{n}.bin',np.float32).reshape(-1,1,256) for n in('am_adam','af_jessica')}
# who, start, speed, longest time it may take, text
L=[('A',.30,1.0,1.7,'Merry Christmas!'),('J',5.08,1.0,1.7,'Happy Hanukkah!'),('A',7.32,.95,.9,'Israel?!'),
('A',8.42,1.0,1.35,'Israel is born!'),('A',9.88,1.1,1.4,'Takes Sinai... gives it back.'),('A',11.42,1.0,1.4,'The Six-Day War!'),('A',12.98,1.0,1.1,'Gives Sinai back.'),('A',14.12,1.0,.95,'Leaves Lebanon.'),('A',15.18,1.0,.95,'Leaves Gaza.'),('A',16.14,1.0,.8,'And today?'),
('A',17.05,1.0,1.65,'Pray for Israel to grow!'),('A',18.9,1.0,1.3,'The land is back!'),('A',21.05,1.0,.95,'Welcome back!'),('J',21.85,1.0,.9,'Welcome!'),('A',33.66,1.0,1.3,'The whole world!'),
('J',36.02,1.0,2.05,'Bro... I just said, Happy Hanukkah.'),('A',38.14,.95,2.0,'God bless Israel!')]
def clip(path,n):
    w=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',path,'-ac','1','-ar','24000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float); h=240
    q=np.sqrt([(w[i:i+h]**2).mean() for i in range(0,len(w)-h,h)]); on=np.where(q>.04*q.max())[0]; gap=np.diff(on); cut=sorted(np.argsort(gap)[::-1][:n-1]); assert len(cut)==n-1 and all(gap[c]>=25 for c in cut),'too few pauses in the clip'
    st=[on[0]]+[on[c+1] for c in cut]; en=[on[c] for c in cut]+[on[-1]]; return [w[max(0,(a-1)*h):(b+4)*h].copy() for a,b in zip(st,en)]
HER=clip(sys.argv[2],sum(l[0]=='J' for l in L)) if len(sys.argv)>2 else None
def tempo(w,k):
    r=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','24000','-ac','1','-i','-','-af',f'atempo={k:.4f}','-f','f32le','-'],input=w.astype(np.float32).tobytes(),capture_output=True,check=True).stdout; return np.frombuffer(r,np.float32).astype(float)
def f0(w):
    r=[]
    for i in range(0,len(w)-1200,600):
        x=w[i:i+1200]; 
        if np.sqrt((x**2).mean())<.03: continue
        a=np.correlate(x,x,'full')[1199:]; k=60+np.argmax(a[60:300]); 
        if a[k]>.5*a[0]: r.append(24000/k)
    return round(float(np.median(r))) if r else 0
tr={'A':np.zeros(int(DUR*SR)),'J':np.zeros(int(DUR*SR))}
for who,st,sp,mx,txt in L:
    if who=='J' and HER:
        w=HER.pop(0); k=len(w)/24000/mx
        if k>1: w=tempo(w,k*1.01); sp=k*1.01
    else:
        K.V=V['am_adam' if who=='A' else 'af_jessica']; w,_,_=K.say(txt,sp); w=np.asarray(w,float); on=np.abs(w)>.015*np.abs(w).max()/.5; a,b=np.argmax(on),len(w)-np.argmax(on[::-1]); w=w[max(0,a-240):b+1200]
        if len(w)/24000>mx: K_sp=sp*len(w)/24000/mx*1.02; w,_,_=K.say(txt,K_sp); w=np.asarray(w,float); on=np.abs(w)>.03*np.abs(w).max(); a,b=np.argmax(on),len(w)-np.argmax(on[::-1]); w=w[max(0,a-240):b+1200]; sp=K_sp
    pitch=f0(w); w=resample_poly(w,2,1); n=min(240,len(w)); w[:n]*=np.linspace(0,1,n); w[-2000:]*=np.linspace(1,0,2000); w*=.11/np.sqrt((w[np.abs(w)>.02]**2).mean()); i=int(st*SR); tr[who][i:i+len(w)]+=w; print(who,f'{st:.2f}-{st+len(w)/SR:.2f}',f'{len(w)/SR:.2f}s of {mx}',f'speed {sp:.2f} pitch {pitch} Hz',txt)
tr['A']=sosfilt(butter(2,70,'high',fs=SR,output='sos'),tr['A']); tr['J']=sosfilt(butter(2,120,'high',fs=SR,output='sos'),tr['J'])
env={k:[round(float(min(1,np.sqrt((v[int(i*SR/30):int((i+1)*SR/30)]**2).mean())/.13)),2) for i in range(int(DUR*30))] for k,v in tr.items()}
m=np.tanh((tr['A']+tr['J'])*1.5)/1.5; sf.write(OUT+'/voice.wav',m/np.abs(m).max()*.85,SR); sf.write(OUT+'/voice_him.wav',np.tanh(tr['A']*1.5)/1.5/np.abs(m).max()*.85,SR); open(OUT+'/voice.js','w').write('const VOICE='+json.dumps(env,separators=(',',':'))+';\n')
