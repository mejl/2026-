# voice.py <out folder> : the spoken lines. Free voices from Kokoro-82M (Apache 2.0): "Adam" (am_adam) for the Christian, "Jessica" (af_jessica) for his Jewish friend.
# Run from the folder that holds say.py and m/ (model files, not stored here). Writes voice.wav (48 kHz) and voice.js (how loud each one is on every film frame, for the mouths)
import sys,json,numpy as np,soundfile as sf
sys.path.insert(0,'.'); import say as K
from scipy.signal import resample_poly,butter,sosfilt
SR=48000; OUT=sys.argv[1]; DUR=42.6; V={n:np.fromfile(f'm/{n}.bin',np.float32).reshape(-1,1,256) for n in('am_adam','af_jessica')}
# who, start, speed, longest time it may take, text
L=[('A',.30,1.0,1.7,'Merry Christmas!'),('J',5.08,1.0,1.7,'Happy Hanukkah!'),('A',7.32,.95,.9,'Israel?!'),
('A',8.42,1.0,1.35,'Israel is born!'),('A',9.88,1.1,1.4,'Takes Sinai... gives it back.'),('A',11.42,1.0,1.4,'The Six-Day War!'),('A',12.98,1.0,1.1,'Gives Sinai back.'),('A',14.12,1.0,.95,'Leaves Lebanon.'),('A',15.18,1.0,.95,'Leaves Gaza.'),('A',16.14,1.0,.8,'And today?'),
('A',17.05,1.0,1.65,'Pray for Israel to grow!'),('A',18.9,1.0,1.3,'The land is back!'),('A',21.05,1.0,.95,'Welcome back!'),('J',21.85,1.0,.9,'Welcome!'),('A',33.66,1.0,1.3,'The whole world!'),
('J',36.02,1.0,2.05,'Bro... I just said, Happy Hanukkah.'),('A',38.14,.95,2.0,'God bless Israel!')]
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
    K.V=V['am_adam' if who=='A' else 'af_jessica']; w,_,_=K.say(txt,sp); w=np.asarray(w,float); on=np.abs(w)>.015*np.abs(w).max()/.5; a,b=np.argmax(on),len(w)-np.argmax(on[::-1]); w=w[max(0,a-240):b+1200]
    if len(w)/24000>mx: K_sp=sp*len(w)/24000/mx*1.02; w,_,_=K.say(txt,K_sp); w=np.asarray(w,float); on=np.abs(w)>.03*np.abs(w).max(); a,b=np.argmax(on),len(w)-np.argmax(on[::-1]); w=w[max(0,a-240):b+1200]; sp=K_sp
    pitch=f0(w); w=resample_poly(w,2,1); n=min(240,len(w)); w[:n]*=np.linspace(0,1,n); w[-2000:]*=np.linspace(1,0,2000); w*=.11/np.sqrt((w[np.abs(w)>.02]**2).mean()); i=int(st*SR); tr[who][i:i+len(w)]+=w; print(who,f'{st:.2f}-{st+len(w)/SR:.2f}',f'{len(w)/SR:.2f}s of {mx}',f'speed {sp:.2f} pitch {pitch} Hz',txt)
tr['A']=sosfilt(butter(2,70,'high',fs=SR,output='sos'),tr['A']); tr['J']=sosfilt(butter(2,120,'high',fs=SR,output='sos'),tr['J'])
env={k:[round(float(min(1,np.sqrt((v[int(i*SR/30):int((i+1)*SR/30)]**2).mean())/.13)),2) for i in range(int(DUR*30))] for k,v in tr.items()}
m=np.tanh((tr['A']+tr['J'])*1.5)/1.5; sf.write(OUT+'/voice.wav',m/np.abs(m).max()*.85,SR); open(OUT+'/voice.js','w').write('const VOICE='+json.dumps(env,separators=(',',':'))+';\n')
