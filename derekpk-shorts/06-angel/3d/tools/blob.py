# blob.py <first> <last> : pictures with a large bright spot that is there for one picture only (a snowflake near the lens)
import sys,os,numpy as np
from PIL import Image
from scipy import ndimage as N
a,b=int(sys.argv[1]),int(sys.argv[2]); W,H=960,540
def L(f):
    p=f'r/{f:05d}.jpg'; return np.asarray(Image.open(p).convert('L').resize((W,H),1),float) if os.path.exists(p) else None
C={}
for f in range(a,b+1):
    for g in (f-1,f,f+1): C.setdefault(g,L(g))
    if C[f] is None: continue
    n=[C[g] for g in (f-1,f+1) if C[g] is not None]
    if not n: continue
    d=C[f]-np.maximum.reduce([N.maximum_filter(x,9) for x in n]); m=N.binary_opening(d>28,iterations=1); l,k=N.label(m)
    r=[(int(s),tuple(int(v*2) for v in N.center_of_mass(m,l,i+1)[::-1])) for i,s in enumerate(N.sum(m,l,range(1,k+1))) if s>=45]
    if r: print(f,'area(1080p),centre:',[(4*s,c) for s,c in sorted(r,reverse=True)[:4]])
    C.pop(f-2,None)
