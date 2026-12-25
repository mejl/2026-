import cv2,numpy as np,sys
R,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); C=[180,270,355,426,510,578,676,720,792,860,920,1008,1093,1165,9999]
S=[];B=[]
for f in range(a,b):
    g=cv2.imread(f'{R}/{f+1:05d}.jpg',0).astype(np.float32); S.append(cv2.Laplacian(g,cv2.CV_32F).std()); B.append(g.mean())
S=np.array(S);B=np.array(B); C=[0,71,111]+C if a==0 else C
for u,v in zip(C,C[1:]):
    s=S[u-a:v-a]; b_=B[u-a:v-a]
    if len(s)<8: continue
    m=(s[:-2]+s[2:])/2; r=s[1:-1]/m; e=r[1::2].mean(); o=r[0::2].mean(); d=np.abs(b_[1:-1]-(b_[:-2]+b_[2:])/2)
    print(f'{u}-{v}  sharpness {s.mean():.1f}  odd/even {o/e:.3f}  worst single picture {r.min():.2f} at {u+1+int(r.argmin())} | {r.max():.2f} at {u+1+int(r.argmax())}  brightness jump {d.max():.2f} at {u+1+int(d.argmax())}')
