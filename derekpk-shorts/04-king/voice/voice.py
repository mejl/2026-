# voice.py - the spoken opening line: free voice "Adam" (am_adam, Kokoro-82M, Apache 2.0). Run from the folder that holds say.py and m/ (model files, not stored here): python voice.py <out folder>
import sys,json,numpy as np,soundfile as sf
sys.path.insert(0,'.'); from say import say
SR=24000; OUT=sys.argv[1]
L=[(.30,.95,"He ruled the whole world.","He ruled the whole world"),(1.98,.95,"Then God made him eat grass, like an animal.","then God made him eat grass like an animal"),(4.72,.92,"For seven years.","for seven years")]
tr=np.zeros(int(7*SR)); W=[]
for st,sp,txt,show in L:
    w,ws,_=say(txt,sp); sh=show.split(' '); assert len(sh)==len(ws),(txt,len(sh),len(ws)); off=st-ws[0][0]; a=int(max(0,off)*SR); w=w[int(max(0,-off)*SR):]; tr[a:a+len(w)]+=w[:len(tr)-a]; W+=[[round(off+x,3),round(off+y,3),s] for (x,y),s in zip(ws,sh)]
sf.write(OUT+'/raw.wav',tr/np.abs(tr).max()*.9,SR); open(OUT+'/words.js','w').write('const WORDS='+json.dumps(W)+';\n'); print(W)
