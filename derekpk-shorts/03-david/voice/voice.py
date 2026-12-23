# voice.py - the spoken buildup: free voice "Adam" (am_adam, Kokoro-82M, Apache 2.0). Writes raw.wav (then run mix.sh) and words.js. Run from the folder that holds m/ (model, voice, tokenizer).
import sys,json,numpy as np,soundfile as sf
sys.path.insert(0,'.'); from say import say
SR=24000; OUT=sys.argv[1]
L=[(.36,"For forty days, a giant mocked God.","For forty days a giant mocked God"),(2.93,"And every soldier was afraid.","and every soldier was afraid"),(5.33,"But one shepherd boy stood up.","but one shepherd boy stood up"),(7.73,"No armor. No sword.","no armor no sword"),(9.65,"Just a stone.","just a stone"),(11.52,"The giant laughed.","the giant laughed"),(None,"But David came, in the name, of the Lord.","but David came in|the name of|the LORD")]
tr=np.zeros(int(17*SR)); W=[]
for st,txt,show in L:
    w,ws,ph=say(txt,1.0); sh=[s.replace('|',' ') for s in show.split(' ')] if '|' not in show else [s.replace('|',' ') for s in show.split(' ')]
    if len(sh)!=len(ws): print('MISMATCH',txt,ph,len(sh),len(ws))
    if st is None: off=14.92-ws[-1][0]
    else: off=st-ws[0][0]
    a=int(off*SR); tr[a:a+len(w)]+=w; W+=[[round(off+x,3),round(off+y,3),s] for (x,y),s in zip(ws,sh)]; print('%.2f'%off,[(s,round(off+x,2)) for (x,_),s in zip(ws,sh)])
sf.write(OUT+'/raw.wav',tr/np.abs(tr).max()*.9,SR); open(OUT+'/words.js','w').write('const WORDS='+json.dumps(W)+';\n')
