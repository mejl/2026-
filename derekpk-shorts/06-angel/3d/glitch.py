# glitch.py <folder> <from> <to>: finds single pictures that jump in brightness or colour compared with both neighbours (a thing went through the camera)
import sys,os,glob,numpy as np; from PIL import Image
R,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); F=sorted(int(os.path.basename(p)[:5]) for p in glob.glob(R+'/[0-9]*.jpg') if 'tmp' not in p); F=[f for f in F if a<=f<b]
S={f:np.array(Image.open(f'{R}/{f:05d}.jpg').convert('RGB').resize((32,18),Image.BILINEAR)).astype(float) for f in F}; out=[]
for p,f,n in zip(F,F[1:],F[2:]):
    if f-p>12 or n-f>12: continue
    d1=abs(S[f]-S[p]).mean(); d2=abs(S[f]-S[n]).mean(); d3=abs(S[p]-S[n]).mean(); m=abs(S[f].mean()-(S[p].mean()+S[n].mean())/2)
    if min(d1,d2)>1.7*max(d3,5) and min(d1,d2)>13: out.append((round(min(d1,d2),1),f,round(d3,1),round(m,1)))
for o in sorted(out,key=lambda q:q[1]): print('picture',o[1],f'= {o[1]/30:.2f} s','jump',o[0],'neighbours differ',o[2],'brightness',o[3])
print(len(F),'pictures checked,',len(out),'suspicious')
