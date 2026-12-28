"""cuts.py [folder] : how alike are the pictures just before and after every cut? Over .75 = the view hardly changes, looks like a hiccup"""
import sys,os,numpy as np
from PIL import Image
D=sys.argv[1] if len(sys.argv)>1 else 'r'; L=lambda n:np.asarray(Image.open(f'{D}/{n:05d}.jpg').convert('L').resize((96,54),3),float) if os.path.exists(f'{D}/{n:05d}.jpg') else None
prev=None; F=sorted(int(f[:5]) for f in os.listdir(D) if f[:5].isdigit() and f.endswith('.jpg')); step=[]
for n in F:
    a=L(n)
    if prev and prev[0]==n-1:
        d=float(abs(a-prev[1]).mean()); m=np.median(step[-9:]) if step else 5.
        if d>max(9.,2.6*m):
            za=(a-a.mean())/(a.std()+1e-6); zb=(prev[1]-prev[1].mean())/(prev[1].std()+1e-6); k=float((za*zb).mean()); print(n,f'step {d:.1f} (normal {m:.1f}) likeness {k:.2f}','<-- LOOK' if k>.75 else '')
        step.append(d)
    prev=(n,a)
