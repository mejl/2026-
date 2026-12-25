# voice.py <out folder> <words.json> : the driver's lines. Free voice "Adam" (am_adam) from Kokoro-82M (Apache 2.0).
# Run from the folder that holds say.py and m/ (model files, not stored here). Writes voice.wav (48 kHz) and voice.js: his loudness on every film frame (mouth) and when the song is sung (he sings along)
import sys,json,subprocess,numpy as np,soundfile as sf
sys.path.insert(0,'.'); import say as K
from scipy.signal import resample_poly,butter,sosfilt
SR=48000; OUT=sys.argv[1]; DUR=43.4; START=109.35; K.V=np.fromfile('m/am_adam.bin',np.float32).reshape(-1,1,256)
# start, speed, longest time it may take, text
L=[(.20,1.0,2.3,'Lord, please send an angel to protect me.'),(2.66,1.0,.62,'Amen!'),(10.35,.95,1.9,'What a quiet road today.'),(17.5,1.0,1.75,'Lord, please protect me again!'),
(24.95,.95,1.3,'I love driving!'),(27.3,1.0,1.05,'One more time, Lord!'),(28.75,1.0,1.6,'Thank you, Lord! What a quiet drive!'),(34.72,1.0,2.15,'And Lord, please protect me on the way home!')]
tr=np.zeros(int(DUR*SR))
for st,sp,mx,txt in L:
    for k in range(3):
        w,_,_=K.say(txt,sp); w=np.asarray(w,float); on=np.abs(w)>.03*np.abs(w).max(); a,b=np.argmax(on),len(w)-np.argmax(on[::-1]); w=w[max(0,a-240):b+1200]
        if len(w)/24000<=mx: break
        sp*=len(w)/24000/mx*1.02
    w=resample_poly(w,2,1); w[:240]*=np.linspace(0,1,240); w[-2000:]*=np.linspace(1,0,2000); w*=.11/np.sqrt((w[np.abs(w)>.02]**2).mean()); i=int(st*SR); tr[i:i+len(w)]+=w; print(f'{st:.2f}-{st+len(w)/SR:.2f} of {mx}, speed {sp:.2f}',txt)
tr=sosfilt(butter(2,70,'high',fs=SR,output='sos'),tr); env=[round(float(min(1,np.sqrt((tr[int(i*SR/30):int((i+1)*SR/30)]**2).mean())/.13)),2) for i in range(int(DUR*30))]
sing=[[round(a-START,2),round(b-START,2)] for a,b,_ in json.load(open(sys.argv[2])) if a>START]
m=np.tanh(tr*1.5)/1.5; sf.write(OUT+'/voice.wav',m/np.abs(m).max()*.85,SR); open(OUT+'/voice.js','w').write('const VOICE='+json.dumps({'A':env},separators=(',',':'))+';\nconst SING='+json.dumps(sing,separators=(',',':'))+';\n')
