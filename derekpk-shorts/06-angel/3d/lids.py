# lids.py : closed eyes looked like brown smudges, because the eyelid is only 10 dark dots high in the skin picture. Paints that strip like real skin, with a thin lash line
#   the lines are the real corners of the eyelid in the skin picture (2048 x 2048, right eye; the left one is the mirror image: 2049-x). All Rocketbox people share them
import os,numpy as np
CREASE=[(829,575),(839,561.5),(860,551.5),(881,545.5),(912,549.5),(934,562),(941,571)]; MARGIN=[(836,574),(849,566.5),(863,561),(880,559),(905,559.5),(923,566.5),(934,572)]
def lids(path):
    from PIL import Image,ImageDraw; from scipy.ndimage import distance_transform_edt as edt,gaussian_filter as G
    out=os.environ.get('ASSETS','/tmp/claude-0/s/249187554767/scratchpad/3d')+'/lib/lids6_'+os.path.basename(path)[:-4]+'.png'
    if os.path.exists(out): return out
    a=np.array(Image.open(path).convert('RGB')).astype(np.float32); h,w=a.shape[:2]; k=w/2048; Q=8                                             # drawn 8 times bigger, then made smaller: soft edges
    for side in (0,1):
        X=(lambda x:x) if side==0 else (lambda x:2049-x); cx=X(885); x0,y0=int(cx-80),520; W,H=160,80; P=lambda L:[((X(x)-x0)*Q,(y-y0)*Q) for x,y in L]
        def draw(f): i=Image.new('L',(W*Q,H*Q),0); f(ImageDraw.Draw(i)); return np.array(i)>0
        band=draw(lambda d:d.polygon(P(CREASE)+P(MARGIN)[::-1],fill=255)); line=draw(lambda d:d.line(P(MARGIN),fill=255,width=3)); up=edt(~draw(lambda d:d.line(P(CREASE),fill=255,width=2)))/Q; dl=edt(~line)/Q; db=edt(~band)/Q
        cut=lambda m:np.array(Image.fromarray(m.astype(np.float32)).resize((int(W*k),int(H*k)),Image.BOX))[...,None]
        s=cut(np.clip(1-db/1.6,0,1)); shade=cut(.80+.20*np.clip(up/6,0,1)); lash=cut(np.exp(-(dl/1.0)**2))
        S=lambda xa,xb,ya,yb:np.median(a[int(ya*k):int(yb*k),int(min(X(xa),X(xb))*k):int(max(X(xa),X(xb))*k)].reshape(-1,3),0); skin=(.55*S(860,910,526,540)+.45*S(850,920,655,690))*.93
        ya,xa=int(y0*k),int(x0*k); c=a[ya:ya+s.shape[0],xa:xa+s.shape[1]]; fine=c-G(c,(3*k,3*k,0)); e=c*(1-s)+(skin*shade+fine*.05)*s; a[ya:ya+s.shape[0],xa:xa+s.shape[1]]=e*(1-.80*lash)
    Image.fromarray(a.clip(0,255).astype(np.uint8)).save(out); return out
