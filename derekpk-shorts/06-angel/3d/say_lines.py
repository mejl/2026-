# the driver's spoken lines (free voice "Adam", Kokoro)
import json,numpy as np,soundfile as sf
from say import say
L=[('pray1',"Lord, please protect me today. Amen.",1.08),('pray2',"What a quiet road. Lord, please protect me again. Amen.",1.0),('thanks',"What a quiet drive. Thank You, Lord.",.92),('home',"Oh! And Lord? Please protect me on the way home, too.",.95)]
R={}
for n,x,s in L:
    w,ws,ph=say(x,s); e=np.abs(w)>.02; a,b=np.argmax(e),len(w)-np.argmax(e[::-1]); w=w[max(0,a-480):b+1200]; off=max(0,a-480)/24000; w=w/np.abs(w).max()*.92; sf.write(f'angel/{n}.wav',w,24000); R[n]=dict(len=round(len(w)/24000,3),words=[[round(p-off,2),round(q-off,2)] for p,q in ws]); print(n,R[n]['len'],R[n]['words'],ph)
json.dump(R,open('angel/lines.json','w'))
